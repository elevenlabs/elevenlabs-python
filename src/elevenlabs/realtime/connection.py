import asyncio
import contextvars
import inspect
import json
import subprocess
import typing
from enum import Enum

if typing.TYPE_CHECKING:
    from websockets.asyncio.client import ClientConnection


# Set inside async CLOSE handlers (and the tasks they start) to the connection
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

    def __init__(self, websocket: "ClientConnection", current_sample_rate: int, ffmpeg_process: typing.Optional[subprocess.Popen] = None):
        self.websocket = websocket
        self.current_sample_rate = current_sample_rate
        self.ffmpeg_process = ffmpeg_process
        self._event_handlers: typing.Dict[str, typing.List[typing.Callable]] = {}
        self._message_task: typing.Optional[asyncio.Task] = None
        # asyncio only keeps weak references to tasks, so hold them until done.
        self._handler_tasks: typing.Set["asyncio.Future[typing.Any]"] = set()
        # The subset started by CLOSE handlers, which close() waits for.
        self._close_tasks: typing.Set["asyncio.Future[typing.Any]"] = set()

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
        try:
            async for message in self.websocket:
                try:
                    data = json.loads(message)
                    message_type = data.get("message_type")

                    # Try to match message_type to a known event
                    try:
                        event = RealtimeEvents(message_type)
                        self._emit(event, data)

                        # The server sends "unaccepted_terms"; also emit under the
                        # older event name so existing subscribers keep firing.
                        if event is RealtimeEvents.UNACCEPTED_TERMS:
                            self._emit(RealtimeEvents.UNACCEPTED_TERMS_ERROR, data)

                        # Also emit generic ERROR event for specific error types
                        error_events = {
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
                        }
                        if event in error_events:
                            self._emit(RealtimeEvents.ERROR, data)
                    except ValueError:
                        # Unknown message type, ignore
                        pass
                except json.JSONDecodeError as e:
                    self._emit(RealtimeEvents.ERROR, {"error": f"Failed to parse message: {e}"})
        except Exception as e:
            self._emit(RealtimeEvents.ERROR, {"error": str(e)})
        finally:
            self._emit_close()

    def _emit_close(self) -> None:
        """Emit the CLOSE event with the WebSocket close code and reason.

        Handlers that declare at least one parameter receive
        ``{"code": ..., "reason": ...}`` (None when the socket never
        completed a close handshake). Zero-argument handlers registered
        before close metadata existed keep being called with no arguments.
        """
        # websockets 13.x and 14.x asyncio Connection has no close_code/close_reason;
        # those live on its sans-I/O protocol (15+ also exposes them on the
        # connection by delegating to the protocol).
        protocol = getattr(self.websocket, "protocol", None)
        source = protocol if hasattr(protocol, "close_code") else self.websocket
        close_info = {
            "code": getattr(source, "close_code", None),
            "reason": getattr(source, "close_reason", None),
        }
        for handler in self._event_handlers.get(RealtimeEvents.CLOSE, []):
            try:
                try:
                    takes_args = len(inspect.signature(handler).parameters) > 0
                except (TypeError, ValueError):
                    takes_args = True
                if takes_args:
                    result = handler(close_info)
                else:
                    result = handler()
                token = _closing_connection.set(self)
                try:
                    task = self._schedule_if_awaitable(result, RealtimeEvents.CLOSE)
                finally:
                    _closing_connection.reset(token)
                if task is not None:
                    self._close_tasks.add(task)
                    task.add_done_callback(self._close_tasks.discard)
            except Exception as e:
                print(f"Error in event handler for {RealtimeEvents.CLOSE}: {e}")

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
        if not self.websocket:
            raise RuntimeError("WebSocket is not connected")

        message = {
            "message_type": "input_audio_chunk",
            "audio_base_64": data.get("audio_base_64", ""),
            "commit": False,
            "sample_rate": self.current_sample_rate,
            "previous_text": data.get("previous_text"),
        }

        await self.websocket.send(json.dumps(message))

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
        if not self.websocket:
            raise RuntimeError("WebSocket is not connected")

        message = {
            "message_type": "input_audio_chunk",
            "audio_base_64": "",
            "commit": True,
            "sample_rate": self.current_sample_rate,
        }

        await self.websocket.send(json.dumps(message))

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
        await self._cleanup()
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

