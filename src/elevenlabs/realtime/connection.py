import asyncio
import base64
import binascii
import contextvars
import inspect
import json
import subprocess
import time
import typing
from enum import Enum

from . import resume as _resume
from .resume import SessionResume
from websockets.exceptions import ConnectionClosed, InvalidStatus
from websockets.protocol import State

if typing.TYPE_CHECKING:
    from websockets.asyncio.client import ClientConnection


# Set inside CLOSE handlers (and the tasks they start) to the connection
# that emitted the event, so that close() called from there does not wait on itself.
_closing_connection: "contextvars.ContextVar[typing.Optional[RealtimeConnection]]" = contextvars.ContextVar(
    "elevenlabs_realtime_closing_connection", default=None
)


class RealtimeEvents(str, Enum):
    """Events emitted by the RealtimeConnection"""
    OPEN = "open"
    CLOSE = "close"
    SESSION_STARTED = "session_started"
    PARTIAL_TRANSCRIPT = "partial_transcript"
    FINAL_TRANSCRIPT = "final_transcript"
    FINAL_TRANSCRIPT_WITH_TIMESTAMPS = "final_transcript_with_timestamps"
    COMMITTED_TRANSCRIPT = "committed_transcript"
    DIARIZED_TRANSCRIPT = "diarized_transcript"
    SPEAKERS_MERGED = "speakers_merged"
    SPEAKER_NAMES = "speaker_names"
    COMMITTED_TRANSCRIPT_WITH_TIMESTAMPS = "committed_transcript_with_timestamps"
    COMMITTED_TRANSCRIPT_ENTITIES = "committed_transcript_entities"
    REDACTED_TRANSCRIPT = "redacted_transcript"
    EDITED_TRANSCRIPT = "edited_transcript"
    ERROR = "error"
    AUTH_ERROR = "auth_error"
    QUOTA_EXCEEDED = "quota_exceeded"
    COMMIT_THROTTLED = "commit_throttled"
    TRANSCRIBER_ERROR = "transcriber_error"
    UNACCEPTED_TERMS = "unaccepted_terms"
    # Deprecated: the server sends "unaccepted_terms". Kept so existing
    # subscribers keep firing; prefer UNACCEPTED_TERMS.
    UNACCEPTED_TERMS_ERROR = "unaccepted_terms_error"
    RATE_LIMITED = "rate_limited"
    INPUT_ERROR = "input_error"
    INVALID_REQUEST = "invalid_request"
    QUEUE_OVERFLOW = "queue_overflow"
    RESOURCE_EXHAUSTED = "resource_exhausted"
    SESSION_TIME_LIMIT_EXCEEDED = "session_time_limit_exceeded"
    CHUNK_SIZE_EXCEEDED = "chunk_size_exceeded"
    INSUFFICIENT_AUDIO_ACTIVITY = "insufficient_audio_activity"
    RECONNECTING = "reconnecting"
    SESSION_RESUMED = "session_resumed"
    SESSION_STATE_RESET = "session_state_reset"


_ERROR_EVENTS = frozenset({
    RealtimeEvents.AUTH_ERROR,
    RealtimeEvents.QUOTA_EXCEEDED,
    RealtimeEvents.COMMIT_THROTTLED,
    RealtimeEvents.TRANSCRIBER_ERROR,
    RealtimeEvents.UNACCEPTED_TERMS,
    RealtimeEvents.UNACCEPTED_TERMS_ERROR,
    RealtimeEvents.RATE_LIMITED,
    RealtimeEvents.INPUT_ERROR,
    RealtimeEvents.INVALID_REQUEST,
    RealtimeEvents.QUEUE_OVERFLOW,
    RealtimeEvents.RESOURCE_EXHAUSTED,
    RealtimeEvents.SESSION_TIME_LIMIT_EXCEEDED,
    RealtimeEvents.CHUNK_SIZE_EXCEEDED,
    RealtimeEvents.INSUFFICIENT_AUDIO_ACTIVITY,
})


_COMMIT_DETAILS = frozenset(
    {
        RealtimeEvents.COMMITTED_TRANSCRIPT_WITH_TIMESTAMPS,
        RealtimeEvents.COMMITTED_TRANSCRIPT_ENTITIES,
        RealtimeEvents.EDITED_TRANSCRIPT,
        RealtimeEvents.REDACTED_TRANSCRIPT,
    }
)


class RealtimeConnection:
    """
    A WebSocket connection for real-time speech-to-text transcription.

    This class handles bidirectional WebSocket communication with the ElevenLabs
    speech-to-text API, managing audio streaming and receiving transcription results.

    Example:
        ```python
        connection = await client.speech_to_text.realtime.connect({
            "audio_format": AudioFormat.PCM_16000,
            "sample_rate": 16000
        })

        connection.on(RealtimeEvents.PARTIAL_TRANSCRIPT, lambda data: print(data))
        connection.on(RealtimeEvents.COMMITTED_TRANSCRIPT, lambda data: print(data))

        # Send audio
        connection.send({"audioBase64": audio_chunk})

        # When done
        connection.commit()
        await connection.close()
        ```
    """

    def __init__(
        self,
        websocket: "ClientConnection",
        current_sample_rate: int,
        ffmpeg_process: typing.Optional[subprocess.Popen] = None,
        session_resume: typing.Optional[SessionResume] = None,
    ):
        self.websocket = websocket
        self.current_sample_rate = current_sample_rate
        self.ffmpeg_process = ffmpeg_process
        self._event_handlers: typing.Dict[str, typing.List[typing.Callable]] = {}
        self._message_task: typing.Optional[asyncio.Task] = None
        # asyncio only keeps weak references to tasks, so hold them until done.
        self._handler_tasks: typing.Set["asyncio.Future[typing.Any]"] = set()
        # The subset started by CLOSE handlers, which close() waits for.
        self._close_tasks: typing.Set["asyncio.Future[typing.Any]"] = set()
        self._resume = session_resume
        self._replay_task: typing.Optional[asyncio.Task] = None
        self._live_event: typing.Optional[asyncio.Event] = None
        self._closing = False
        self._server_error = False
        self._resume_refusal: typing.Optional[str] = None

    def on(self, event: str, callback: typing.Callable) -> None:
        """
        Register an event handler for a specific event type.

        Args:
            event: The event type to listen for (from RealtimeEvents enum)
            callback: The function to call when the event occurs

        Example:
            ```python
            def handle_transcript(data):
                print(f"Transcript: {data['transcript']}")

            connection.on(RealtimeEvents.PARTIAL_TRANSCRIPT, handle_transcript)
            ```
        """
        if event not in self._event_handlers:
            self._event_handlers[event] = []
        self._event_handlers[event].append(callback)

    def _emit(self, event: str, *args) -> None:
        """Emit an event to all registered handlers"""
        if event in self._event_handlers:
            for handler in self._event_handlers[event]:
                try:
                    self._schedule_if_awaitable(handler(*args), event)
                except Exception as e:
                    print(f"Error in event handler for {event}: {e}")

    def _schedule_if_awaitable(
        self, result: typing.Any, event: str
    ) -> typing.Optional["asyncio.Future[typing.Any]"]:
        """Run the result of an ``async def`` handler on the running loop.

        Calling a coroutine function only creates a coroutine object; without
        scheduling it the handler body never executes.
        """
        if not inspect.isawaitable(result):
            return None
        task = asyncio.ensure_future(result)
        self._handler_tasks.add(task)

        def _report(t: "asyncio.Future[typing.Any]") -> None:
            self._handler_tasks.discard(t)
            if not t.cancelled() and t.exception() is not None:
                print(f"Error in event handler for {event}: {t.exception()}")

        task.add_done_callback(_report)
        return task

    async def _start_message_handler(self) -> None:
        """Start handling incoming WebSocket messages"""
        failure: typing.Optional[Exception] = None
        try:
            while True:
                failure = await self._receive(self.websocket)
                resume = self._resume
                if resume is None or not resume.resumable or self._closing or self._server_error:
                    break
                close_info = self._close_info(self.websocket)
                # The server names a reason whenever it ends a session on purpose; a
                # connection that just dropped has none.
                if close_info["code"] not in _resume.RESUMABLE_CLOSE_CODES or close_info["reason"]:
                    break
                failure = None
                if not await self._resume_after_drop(resume, close_info):
                    if not self._closing and resume.attempts:
                        detail = f": {self._resume_refusal}" if self._resume_refusal else ""
                        failure = RuntimeError(f"Could not resume the session after the connection dropped{detail}")
                    break
        finally:
            self._closing = True
            self._live.set()
            if self._resume is not None:
                self._resume.stop()
            await self._cancel_replay()
            if failure is not None:
                self._emit(RealtimeEvents.ERROR, {"error": str(failure)})
            self._emit_close()

    @property
    def _live(self) -> asyncio.Event:
        # Created on first use: before 3.10 an Event binds to the loop current at creation,
        # and a connection can be constructed outside a running loop.
        if self._live_event is None:
            self._live_event = asyncio.Event()
            self._live_event.set()
        return self._live_event

    async def _wait_until_live(self) -> bool:
        while not self._live.is_set():
            await self._live.wait()
        return self._resume is None or not self._closing

    async def _receive(self, websocket: "ClientConnection") -> typing.Optional[Exception]:
        try:
            async for message in websocket:
                self._handle_message(message)
        except Exception as e:
            return e
        return None

    def _handle_message(self, message: typing.Union[str, bytes], *, handshake_refused: bool = False) -> None:
        try:
            data = json.loads(message)
        except json.JSONDecodeError as e:
            self._emit(RealtimeEvents.ERROR, {"error": f"Failed to parse message: {e}"})
            return
        message_type = data.get("message_type")
        is_error = "error" in data
        try:
            event = RealtimeEvents(message_type)
        except ValueError:
            self._server_error = is_error
            return
        self._server_error = event is not RealtimeEvents.INPUT_ERROR and (
            is_error or event in _ERROR_EVENTS or event is RealtimeEvents.ERROR
        )

        resume = self._resume
        if resume is not None and resume.enabled:
            if event is RealtimeEvents.SESSION_STARTED:
                resume.started(data)
                if resume.live:
                    self._live.set()
            elif event is RealtimeEvents.COMMITTED_TRANSCRIPT:
                if not resume.is_new_commit(data):
                    return
                resume.progressed()
                if resume.live:
                    resume.audio.forget_sent_before(time.monotonic() - _resume.COMMIT_LAG_SECONDS)
            elif event is RealtimeEvents.DIARIZED_TRANSCRIPT:
                if not resume.first_delivery(data.get("segment_index"), event):
                    return
            elif event in _COMMIT_DETAILS and not resume.should_deliver_detail(data):
                return

        if handshake_refused and event is RealtimeEvents.ERROR:
            return
        self._emit(event, data)

        # The server sends "unaccepted_terms"; also emit under the
        # older event name so existing subscribers keep firing.
        if event is RealtimeEvents.UNACCEPTED_TERMS:
            self._emit(RealtimeEvents.UNACCEPTED_TERMS_ERROR, data)

        if event in _ERROR_EVENTS and not handshake_refused:
            self._emit(RealtimeEvents.ERROR, data)

    async def _resume_after_drop(self, resume: SessionResume, close_info: typing.Dict[str, typing.Any]) -> bool:
        """
        Reconnects a session the server can resume after its socket dropped. False when
        the close is final: asked for, after a server error, or once resuming gives up.
        """
        if resume.live:
            resume.drop_position = resume.audio.end
        self._live.clear()
        resume.live = False
        await self._cancel_replay()
        loop = asyncio.get_running_loop()
        now = loop.time()
        if resume.resumed_at is not None and now - resume.resumed_at >= _resume.STABLE_SECONDS:
            resume.progressed()
        if resume.streak_started is None:
            resume.streak_started = now
        deadline = resume.streak_started + _resume.RESUME_WINDOW_SECONDS
        while resume.attempts < _resume.MAX_RECONNECT_ATTEMPTS and not self._closing:
            delay = _resume.reconnect_delay(resume.attempts + 1)
            if loop.time() + delay >= deadline:
                break
            resume.attempts += 1
            self._emit(
                RealtimeEvents.RECONNECTING,
                {
                    "session_id": resume.session_id,
                    "attempt": resume.attempts,
                    "delay_seconds": round(delay, 3),
                    **close_info,
                },
            )
            await asyncio.sleep(delay)
            if self._closing:
                break
            outcome = await self._attempt_resume(resume)
            if outcome is None:
                continue
            if outcome and self._closing:
                await self._cancel_replay()
                await self._discard(self.websocket)
            elif outcome:
                resume.resumed_at = loop.time()
                return True
            break
        return False

    async def _attempt_resume(self, resume: SessionResume) -> typing.Optional[bool]:
        """True once the session continues on a new socket, False if it cannot, None to retry."""
        try:
            websocket = await resume.connect()
        except InvalidStatus as e:
            status = e.response.status_code
            return False if 400 <= status < 500 and status not in (408, 429) else None
        except Exception:
            return None
        try:
            raw = await asyncio.wait_for(websocket.recv(), _resume.HANDSHAKE_TIMEOUT_SECONDS)
            data = json.loads(raw)
            if not isinstance(data, dict):
                raise ValueError("unexpected handshake message")
        except asyncio.CancelledError:
            await self._discard(websocket)
            raise
        except Exception:
            await self._discard(websocket)
            return None

        message_type = data.get("message_type")
        if message_type == RealtimeEvents.SESSION_RESUMED.value:
            return await self._continue_session(resume, websocket, data)
        if message_type in (
            RealtimeEvents.SESSION_STATE_RESET.value,
            RealtimeEvents.SESSION_STARTED.value,
        ):
            self.websocket = websocket
            previous_session_id = resume.session_id
            if previous_session_id is not None:
                resume.new_session(time.monotonic())
                if message_type == RealtimeEvents.SESSION_STARTED.value:
                    self._emit_reset(previous_session_id, "not_resumed")
            self._handle_message(raw)
            self._replay_task = asyncio.create_task(
                self._replay(resume, websocket, resume.audio.cursor_at(0))
            )
            return True
        await self._discard(websocket)
        if message_type in _resume.TRANSIENT_REFUSALS:
            return None
        self._resume_refusal = str(data.get("error") or message_type)
        self._handle_message(raw, handshake_refused=True)
        return False

    async def _continue_session(
        self, resume: SessionResume, websocket: "ClientConnection", data: typing.Dict[str, typing.Any]
    ) -> typing.Optional[bool]:
        try:
            position = resume.position(float(data["audio_position_seconds"]))
        except (KeyError, TypeError, ValueError):
            position = -1
        if not resume.audio.holds(position):
            await self._discard(websocket)
            self._deliver_missed_commit(resume, data)
            previous_session_id = resume.session_id
            resume.new_session(time.monotonic())
            self._emit_reset(previous_session_id, "audio_unavailable")
            return await self._attempt_resume(resume)
        self.websocket = websocket
        self._server_error = False
        resume.token = data.get("resume_token") or resume.token
        resume.audio.forget_before(position)
        resume.drop_position = position
        cursor = resume.audio.cursor_at(position)
        self._emit(RealtimeEvents.SESSION_RESUMED, data)
        self._deliver_missed_commit(resume, data)
        self._replay_task = asyncio.create_task(self._replay(resume, websocket, cursor))
        return True

    def _deliver_missed_commit(self, resume: SessionResume, data: typing.Dict[str, typing.Any]) -> None:
        last = data.get("last_committed_transcript")
        if isinstance(last, dict) and resume.is_new_commit(last, sent_again=False):
            self._emit(
                RealtimeEvents.COMMITTED_TRANSCRIPT,
                {"message_type": RealtimeEvents.COMMITTED_TRANSCRIPT.value, **last},
            )

    def _emit_reset(self, previous_session_id: typing.Optional[str], reason: str) -> None:
        self._emit(
            RealtimeEvents.SESSION_STATE_RESET,
            {
                "message_type": RealtimeEvents.SESSION_STATE_RESET.value,
                "previous_session_id": previous_session_id,
                "reason": reason,
            },
        )

    async def _replay(
        self, resume: SessionResume, websocket: "ClientConnection", cursor: _resume.ReplayCursor
    ) -> None:
        """Resends the audio and commits after the resume position, then goes live."""
        bytes_per_second = resume.audio.sample_rate * resume.audio.bytes_per_sample
        resume.uncommitted_bytes = 0
        resume.awaiting_first_commit = True
        try:
            context = resume.audio.previous_text_without_audio
            if context is not None:
                await websocket.send(json.dumps(self._audio_message("", context)))
            while True:
                piece = resume.audio.take(cursor, _resume.REPLAY_PIECE_BYTES, time.monotonic())
                if piece is None:
                    resume.go_live()
                    if resume.session_id or not resume.enabled:
                        self._live.set()
                    return
                if piece is _resume.OVERFLOW:
                    resume.stop()
                    self._emit(
                        RealtimeEvents.ERROR,
                        {"error": "More audio was sent while reconnecting than can be kept to resume the session"},
                    )
                    await self._discard(websocket)
                    return
                if piece is _resume.COMMIT:
                    if resume.has_enough_audio_to_commit():
                        await websocket.send(json.dumps(self._commit_message()))
                        resume.uncommitted_bytes = 0
                        resume.awaiting_first_commit = False
                    continue
                audio = typing.cast(bytes, piece)
                b64 = base64.b64encode(audio).decode("ascii")
                message = self._audio_message(b64, None if context is not None else cursor.previous_text)
                await websocket.send(json.dumps(message))
                resume.drop_position += len(audio)
                resume.uncommitted_bytes += len(audio)
                await asyncio.sleep(len(audio) / bytes_per_second / _resume.REPLAY_SPEED)
        except ConnectionClosed:
            pass

    async def _cancel_replay(self) -> None:
        task, self._replay_task = self._replay_task, None
        if task and not task.done():
            task.cancel()
            await asyncio.wait({task})

    @staticmethod
    async def _discard(websocket: "ClientConnection") -> None:
        try:
            await websocket.close()
        except Exception:
            pass

    @staticmethod
    def _close_info(websocket: "ClientConnection") -> typing.Dict[str, typing.Any]:
        # websockets 13.x and 14.x asyncio Connection has no close_code/close_reason;
        # those live on its sans-I/O protocol (15+ also exposes them on the
        # connection by delegating to the protocol).
        protocol = getattr(websocket, "protocol", None)
        source = protocol if hasattr(protocol, "close_code") else websocket
        return {
            "code": getattr(source, "close_code", None),
            "reason": getattr(source, "close_reason", None),
        }

    def _emit_close(self) -> None:
        """Emit the CLOSE event with the WebSocket close code and reason.

        Handlers that declare at least one parameter receive
        ``{"code": ..., "reason": ...}`` (None when the socket never
        completed a close handshake). Zero-argument handlers registered
        before close metadata existed keep being called with no arguments.
        """
        close_info = self._close_info(self.websocket)
        for handler in self._event_handlers.get(RealtimeEvents.CLOSE, []):
            # Set before calling the handler, so that tasks it creates itself inherit it.
            token = _closing_connection.set(self)
            try:
                try:
                    takes_args = len(inspect.signature(handler).parameters) > 0
                except (TypeError, ValueError):
                    takes_args = True
                if takes_args:
                    result = handler(close_info)
                else:
                    result = handler()
                task = self._schedule_if_awaitable(result, RealtimeEvents.CLOSE)
                if task is not None:
                    self._close_tasks.add(task)
                    task.add_done_callback(self._close_tasks.discard)
            except Exception as e:
                print(f"Error in event handler for {RealtimeEvents.CLOSE}: {e}")
            finally:
                _closing_connection.reset(token)

    async def send(self, data: typing.Dict[str, typing.Any]) -> None:
        """
        Send an audio chunk to the server for transcription.

        Args:
            data: Dictionary containing the following keys:
                - audio_base_64 (str): Base64-encoded audio data to transcribe
                - previous_text (str, optional): Previous transcript text to provide context
                  for more accurate transcription

        Raises:
            RuntimeError: If the WebSocket connection is not open

        Example:
            ```python
            # Send audio chunk
            connection.send({
                "audio_base_64": base64_encoded_audio
            })

            # Send audio chunk with context - can only be sent with the first chunk of audio
            connection.send({
                "audio_base_64": base64_encoded_audio,
                "previous_text": "Previously transcribed text for context"
            })
            ```
        """
        self._check_sendable()

        audio_base_64 = data.get("audio_base_64", "")
        previous_text = data.get("previous_text")
        message = self._audio_message(audio_base_64, previous_text)
        resume = self._resume
        if resume is None or not resume.enabled:
            await self.websocket.send(json.dumps(message))
            return
        try:
            audio = base64.b64decode(audio_base_64)
            resume.audio.add_audio(audio, time.monotonic(), previous_text)
            audio_size = len(audio)
        except (binascii.Error, TypeError, ValueError):
            audio_size = 0
        await self._send_live(resume, message, audio_size)

    async def commit(self) -> None:
        """
        Commits the segment, triggering a COMMITTED_TRANSCRIPT event and clearing the buffer.
        It's recommend to commit often when using CommitStrategy.MANUAL to keep latency low.

        Raises:
            RuntimeError: If the WebSocket connection is not open

        Remarks:
            Only needed when using CommitStrategy.MANUAL.
            When using CommitStrategy.VAD, commits are handled automatically by the server.

        Example:
            ```python
            # Send all audio chunks
            for chunk in audio_chunks:
                connection.send({"audioBase64": chunk})

            # Commit the audio segment
            await connection.commit()
            ```
        """
        self._check_sendable()

        message = self._commit_message()
        resume = self._resume
        if resume is None or not resume.enabled:
            await self.websocket.send(json.dumps(message))
            return
        resume.audio.add_commit()
        await self._send_live(resume, message)

    def _check_sendable(self) -> None:
        resume = self._resume
        if not self.websocket:
            raise RuntimeError("WebSocket is not connected")
        if resume is None or resume.live:
            return
        if self._closing or (resume._stop_when_live and getattr(self.websocket, "state", State.OPEN) != State.OPEN):
            raise RuntimeError("WebSocket is not connected")

    async def _send_live(
        self, resume: SessionResume, message: typing.Dict[str, typing.Any], audio_size: int = 0
    ) -> None:
        """Sends now, or leaves the message buffered for the replay after a reconnect."""
        if not resume.live:
            return
        guard_commit = resume.awaiting_first_commit and resume.enabled
        if guard_commit and message["commit"] and not resume.has_enough_audio_to_commit():
            return
        websocket = self.websocket
        try:
            await websocket.send(json.dumps(message))
        except ConnectionClosed:
            if not resume.resumable or self._closing:
                raise
            return
        if guard_commit and websocket is self.websocket:
            if message["commit"]:
                resume.awaiting_first_commit = False
            else:
                resume.uncommitted_bytes += audio_size

    def _audio_message(
        self, audio_base_64: str, previous_text: typing.Optional[str] = None
    ) -> typing.Dict[str, typing.Any]:
        return {
            "message_type": "input_audio_chunk",
            "audio_base_64": audio_base_64,
            "commit": False,
            "sample_rate": self.current_sample_rate,
            "previous_text": previous_text,
        }

    def _commit_message(self) -> typing.Dict[str, typing.Any]:
        return {
            "message_type": "input_audio_chunk",
            "audio_base_64": "",
            "commit": True,
            "sample_rate": self.current_sample_rate,
        }

    async def close(self) -> None:
        """
        Closes the WebSocket connection and cleans up resources.
        This will terminate any ongoing transcription and stop ffmpeg processes if running.
        Waits for ``async def`` CLOSE handlers to finish, except when called from one of them.

        Remarks:
            After calling close(), this connection cannot be reused.
            Create a new connection if you need to start transcribing again.

        Example:
            ```python
            connection.on(RealtimeEvents.COMMITTED_TRANSCRIPT, async lambda data: (
                print("Committed:", data["transcript"]),
                await connection.close()
            ))
            ```
        """
        self._closing = True
        self._live.set()
        await self._cleanup()
        await self._cancel_replay()
        if self.websocket:
            await self.websocket.close(1000, "User ended conversation")
        if self._message_task and not self._message_task.done():
            self._message_task.cancel()
            try:
                await self._message_task
            except asyncio.CancelledError:
                pass
        if self._close_tasks and _closing_connection.get() is not self:
            # asyncio.wait neither raises handler errors nor cancels the handlers.
            await asyncio.wait(set(self._close_tasks))

    async def _cleanup(self) -> None:
        """Clean up resources like ffmpeg processes"""
        if self.ffmpeg_process:
            self.ffmpeg_process.kill()
            try:
                self.ffmpeg_process.wait(timeout=1)
            except subprocess.TimeoutExpired:
                self.ffmpeg_process.kill()
            self.ffmpeg_process = None

