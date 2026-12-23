import json
import logging
import typing
from json.decoder import JSONDecodeError

import websockets
import websockets.sync.connection as websockets_sync_connection

try:
    from websockets.legacy.client import WebSocketClientProtocol  # type: ignore
except ImportError:
    from websockets import WebSocketClientProtocol  # type: ignore

from pydantic import TypeAdapter
from ..net.transport.events import EventEmitterMixin, EventType
from ..net.transport.websocket_state import WebSocketState, resolve_websocket_state
from ..types import (
    CommittedTranscript,
    CommittedTranscriptEntities,
    CommittedTranscriptWithTimestamps,
    DiarizedTranscript,
    EagerEndOfTurn,
    KeytermsUpdateRejected,
    KeytermsUpdated,
    PartialTranscript,
    ReceiveTranscription,
    RedactedTranscript,
    ScribeAuthError,
    ScribeChunkSizeExceededError,
    ScribeError,
    ScribeInputError,
    ScribeInsufficientAudioActivityError,
    ScribeInvalidRequestError,
    ScribeQueueOverflowError,
    ScribeQuotaExceededError,
    ScribeRateLimitedError,
    ScribeResourceExhaustedError,
    ScribeSessionTimeLimitExceededError,
    ScribeThrottledError,
    ScribeTranscriberError,
    ScribeUnacceptedTermsError,
    ScribeWarning,
    SendAudioChunk,
    SessionResumed,
    SessionStarted,
    SessionStateReset,
    SpeakerNames,
    SpeakersMerged,
    TurnResumed,
)

_logger = logging.getLogger(__name__)

V1SpeechToTextRealtimeSocketClientResponse = typing.Union[
    bytes,
    str,
    None,
    SessionStarted,
    SessionResumed,
    SessionStateReset,
    PartialTranscript,
    EagerEndOfTurn,
    TurnResumed,
    CommittedTranscript,
    DiarizedTranscript,
    SpeakersMerged,
    SpeakerNames,
    CommittedTranscriptWithTimestamps,
    CommittedTranscriptEntities,
    RedactedTranscript,
    ScribeWarning,
    KeytermsUpdated,
    KeytermsUpdateRejected,
    ScribeError,
    ScribeAuthError,
    ScribeQuotaExceededError,
    ScribeThrottledError,
    ScribeUnacceptedTermsError,
    ScribeRateLimitedError,
    ScribeQueueOverflowError,
    ScribeResourceExhaustedError,
    ScribeSessionTimeLimitExceededError,
    ScribeInputError,
    ScribeInvalidRequestError,
    ScribeChunkSizeExceededError,
    ScribeInsufficientAudioActivityError,
    ScribeTranscriberError,
    ReceiveTranscription,
]
_UNDISCRIMINATED_ADAPTER: TypeAdapter[typing.Any] = TypeAdapter(ReceiveTranscription)


class V1SpeechToTextRealtimeSocketClient(EventEmitterMixin):
    def __init__(self, *, websocket: websockets_sync_connection.Connection):
        super().__init__()
        self._websocket = websocket

    @property
    def state(self) -> WebSocketState:
        """
        The current connection state, as reported by the underlying websocket.
        """
        return resolve_websocket_state(self._websocket)

    def __iter__(self):
        for message in self._websocket:
            parsed = self._parse(message)
            if parsed is not None:
                yield parsed

    def start_listening(self):
        """
        Start listening for messages on the websocket connection.

        Emits EventType.OPEN, then EventType.MESSAGE per message, EventType.ERROR on
        failure, and EventType.CLOSE when the connection ends.
        """
        self._emit(EventType.OPEN, None)
        try:
            for raw_message in self._websocket:
                parsed = self._parse(raw_message)
                if parsed is not None:
                    self._emit(EventType.MESSAGE, parsed)
        except (websockets.WebSocketException, JSONDecodeError) as exc:
            self._emit(EventType.ERROR, exc)
        finally:
            self._emit(EventType.CLOSE, None)

    def recv(self) -> "V1SpeechToTextRealtimeSocketClientResponse":
        """
        Receive a single message from the websocket connection.
        """
        return self._parse(self._websocket.recv())

    def send_publish(self, message: SendAudioChunk) -> None:
        """
        Send a SendAudioChunk message to the websocket connection.
        """
        self.send_model(message)

    def send(self, data: typing.Any) -> None:
        """
        Send a raw message to the websocket connection.
        """
        if isinstance(data, dict):
            data = json.dumps(data)
        self._websocket.send(data)

    def send_model(self, data: typing.Any) -> None:
        """
        Send a model to the websocket connection.
        """
        self.send(data.model_dump(by_alias=True, exclude_none=True))

    def _parse(
        self, message: typing.Any
    ) -> "V1SpeechToTextRealtimeSocketClientResponse":
        if isinstance(message, bytes):
            return message
        try:
            json_data = json.loads(message)
        except JSONDecodeError:
            return message
        if (
            isinstance(json_data, dict)
            and json_data.get("message_type") == "session_started"
        ):
            try:
                return SessionStarted._unmap(json_data)
            except Exception:
                _logger.warning(
                    "Discarding a malformed SessionStarted WebSocket message."
                )
                return None
        if (
            isinstance(json_data, dict)
            and json_data.get("message_type") == "session_resumed"
        ):
            try:
                return SessionResumed._unmap(json_data)
            except Exception:
                _logger.warning(
                    "Discarding a malformed SessionResumed WebSocket message."
                )
                return None
        if (
            isinstance(json_data, dict)
            and json_data.get("message_type") == "session_state_reset"
        ):
            try:
                return SessionStateReset._unmap(json_data)
            except Exception:
                _logger.warning(
                    "Discarding a malformed SessionStateReset WebSocket message."
                )
                return None
        if (
            isinstance(json_data, dict)
            and json_data.get("message_type") == "partial_transcript"
        ):
            try:
                return PartialTranscript._unmap(json_data)
            except Exception:
                _logger.warning(
                    "Discarding a malformed PartialTranscript WebSocket message."
                )
                return None
        if (
            isinstance(json_data, dict)
            and json_data.get("message_type") == "eager_end_of_turn"
        ):
            try:
                return EagerEndOfTurn._unmap(json_data)
            except Exception:
                _logger.warning(
                    "Discarding a malformed EagerEndOfTurn WebSocket message."
                )
                return None
        if (
            isinstance(json_data, dict)
            and json_data.get("message_type") == "turn_resumed"
        ):
            try:
                return TurnResumed._unmap(json_data)
            except Exception:
                _logger.warning("Discarding a malformed TurnResumed WebSocket message.")
                return None
        if (
            isinstance(json_data, dict)
            and json_data.get("message_type") == "committed_transcript"
        ):
            try:
                return CommittedTranscript._unmap(json_data)
            except Exception:
                _logger.warning(
                    "Discarding a malformed CommittedTranscript WebSocket message."
                )
                return None
        if (
            isinstance(json_data, dict)
            and json_data.get("message_type") == "diarized_transcript"
        ):
            try:
                return DiarizedTranscript._unmap(json_data)
            except Exception:
                _logger.warning(
                    "Discarding a malformed DiarizedTranscript WebSocket message."
                )
                return None
        if (
            isinstance(json_data, dict)
            and json_data.get("message_type") == "speakers_merged"
        ):
            try:
                return SpeakersMerged._unmap(json_data)
            except Exception:
                _logger.warning(
                    "Discarding a malformed SpeakersMerged WebSocket message."
                )
                return None
        if (
            isinstance(json_data, dict)
            and json_data.get("message_type") == "speaker_names"
        ):
            try:
                return SpeakerNames._unmap(json_data)
            except Exception:
                _logger.warning(
                    "Discarding a malformed SpeakerNames WebSocket message."
                )
                return None
        if (
            isinstance(json_data, dict)
            and json_data.get("message_type") == "committed_transcript_with_timestamps"
        ):
            try:
                return CommittedTranscriptWithTimestamps._unmap(json_data)
            except Exception:
                _logger.warning(
                    "Discarding a malformed CommittedTranscriptWithTimestamps WebSocket message."
                )
                return None
        if (
            isinstance(json_data, dict)
            and json_data.get("message_type") == "committed_transcript_entities"
        ):
            try:
                return CommittedTranscriptEntities._unmap(json_data)
            except Exception:
                _logger.warning(
                    "Discarding a malformed CommittedTranscriptEntities WebSocket message."
                )
                return None
        if (
            isinstance(json_data, dict)
            and json_data.get("message_type") == "redacted_transcript"
        ):
            try:
                return RedactedTranscript._unmap(json_data)
            except Exception:
                _logger.warning(
                    "Discarding a malformed RedactedTranscript WebSocket message."
                )
                return None
        if isinstance(json_data, dict) and json_data.get("message_type") == "warning":
            try:
                return ScribeWarning._unmap(json_data)
            except Exception:
                _logger.warning(
                    "Discarding a malformed ScribeWarning WebSocket message."
                )
                return None
        if (
            isinstance(json_data, dict)
            and json_data.get("message_type") == "keyterms_updated"
        ):
            try:
                return KeytermsUpdated._unmap(json_data)
            except Exception:
                _logger.warning(
                    "Discarding a malformed KeytermsUpdated WebSocket message."
                )
                return None
        if (
            isinstance(json_data, dict)
            and json_data.get("message_type") == "keyterms_update_rejected"
        ):
            try:
                return KeytermsUpdateRejected._unmap(json_data)
            except Exception:
                _logger.warning(
                    "Discarding a malformed KeytermsUpdateRejected WebSocket message."
                )
                return None
        if isinstance(json_data, dict) and json_data.get("message_type") == "error":
            try:
                return ScribeError._unmap(json_data)
            except Exception:
                _logger.warning("Discarding a malformed ScribeError WebSocket message.")
                return None
        if (
            isinstance(json_data, dict)
            and json_data.get("message_type") == "auth_error"
        ):
            try:
                return ScribeAuthError._unmap(json_data)
            except Exception:
                _logger.warning(
                    "Discarding a malformed ScribeAuthError WebSocket message."
                )
                return None
        if (
            isinstance(json_data, dict)
            and json_data.get("message_type") == "quota_exceeded"
        ):
            try:
                return ScribeQuotaExceededError._unmap(json_data)
            except Exception:
                _logger.warning(
                    "Discarding a malformed ScribeQuotaExceededError WebSocket message."
                )
                return None
        if (
            isinstance(json_data, dict)
            and json_data.get("message_type") == "commit_throttled"
        ):
            try:
                return ScribeThrottledError._unmap(json_data)
            except Exception:
                _logger.warning(
                    "Discarding a malformed ScribeThrottledError WebSocket message."
                )
                return None
        if (
            isinstance(json_data, dict)
            and json_data.get("message_type") == "unaccepted_terms"
        ):
            try:
                return ScribeUnacceptedTermsError._unmap(json_data)
            except Exception:
                _logger.warning(
                    "Discarding a malformed ScribeUnacceptedTermsError WebSocket message."
                )
                return None
        if (
            isinstance(json_data, dict)
            and json_data.get("message_type") == "rate_limited"
        ):
            try:
                return ScribeRateLimitedError._unmap(json_data)
            except Exception:
                _logger.warning(
                    "Discarding a malformed ScribeRateLimitedError WebSocket message."
                )
                return None
        if (
            isinstance(json_data, dict)
            and json_data.get("message_type") == "queue_overflow"
        ):
            try:
                return ScribeQueueOverflowError._unmap(json_data)
            except Exception:
                _logger.warning(
                    "Discarding a malformed ScribeQueueOverflowError WebSocket message."
                )
                return None
        if (
            isinstance(json_data, dict)
            and json_data.get("message_type") == "resource_exhausted"
        ):
            try:
                return ScribeResourceExhaustedError._unmap(json_data)
            except Exception:
                _logger.warning(
                    "Discarding a malformed ScribeResourceExhaustedError WebSocket message."
                )
                return None
        if (
            isinstance(json_data, dict)
            and json_data.get("message_type") == "session_time_limit_exceeded"
        ):
            try:
                return ScribeSessionTimeLimitExceededError._unmap(json_data)
            except Exception:
                _logger.warning(
                    "Discarding a malformed ScribeSessionTimeLimitExceededError WebSocket message."
                )
                return None
        if (
            isinstance(json_data, dict)
            and json_data.get("message_type") == "input_error"
        ):
            try:
                return ScribeInputError._unmap(json_data)
            except Exception:
                _logger.warning(
                    "Discarding a malformed ScribeInputError WebSocket message."
                )
                return None
        if (
            isinstance(json_data, dict)
            and json_data.get("message_type") == "invalid_request"
        ):
            try:
                return ScribeInvalidRequestError._unmap(json_data)
            except Exception:
                _logger.warning(
                    "Discarding a malformed ScribeInvalidRequestError WebSocket message."
                )
                return None
        if (
            isinstance(json_data, dict)
            and json_data.get("message_type") == "chunk_size_exceeded"
        ):
            try:
                return ScribeChunkSizeExceededError._unmap(json_data)
            except Exception:
                _logger.warning(
                    "Discarding a malformed ScribeChunkSizeExceededError WebSocket message."
                )
                return None
        if (
            isinstance(json_data, dict)
            and json_data.get("message_type") == "insufficient_audio_activity"
        ):
            try:
                return ScribeInsufficientAudioActivityError._unmap(json_data)
            except Exception:
                _logger.warning(
                    "Discarding a malformed ScribeInsufficientAudioActivityError WebSocket message."
                )
                return None
        if (
            isinstance(json_data, dict)
            and json_data.get("message_type") == "transcriber_error"
        ):
            try:
                return ScribeTranscriberError._unmap(json_data)
            except Exception:
                _logger.warning(
                    "Discarding a malformed ScribeTranscriberError WebSocket message."
                )
                return None
        try:
            return _UNDISCRIMINATED_ADAPTER.validate_python(json_data)
        except Exception:
            _logger.warning(
                "Skipping unknown WebSocket message; update your SDK version to support new message types."
            )
            return None


class AsyncV1SpeechToTextRealtimeSocketClient(EventEmitterMixin):
    def __init__(self, *, websocket: WebSocketClientProtocol):
        super().__init__()
        self._websocket = websocket

    @property
    def state(self) -> WebSocketState:
        """
        The current connection state, as reported by the underlying websocket.
        """
        return resolve_websocket_state(self._websocket)

    async def __aiter__(self):
        async for message in self._websocket:
            parsed = self._parse(message)
            if parsed is not None:
                yield parsed

    async def start_listening(self):
        """
        Start listening for messages on the websocket connection.

        Emits EventType.OPEN, then EventType.MESSAGE per message, EventType.ERROR on
        failure, and EventType.CLOSE when the connection ends.
        """
        await self._emit_async(EventType.OPEN, None)
        try:
            async for raw_message in self._websocket:
                parsed = self._parse(raw_message)
                if parsed is not None:
                    await self._emit_async(EventType.MESSAGE, parsed)
        except (websockets.WebSocketException, JSONDecodeError) as exc:
            await self._emit_async(EventType.ERROR, exc)
        finally:
            await self._emit_async(EventType.CLOSE, None)

    async def recv(self) -> "V1SpeechToTextRealtimeSocketClientResponse":
        """
        Receive a single message from the websocket connection.
        """
        return self._parse(await self._websocket.recv())

    async def send_publish(self, message: SendAudioChunk) -> None:
        """
        Send a SendAudioChunk message to the websocket connection.
        """
        await self.send_model(message)

    async def send(self, data: typing.Any) -> None:
        """
        Send a raw message to the websocket connection.
        """
        if isinstance(data, dict):
            data = json.dumps(data)
        await self._websocket.send(data)

    async def send_model(self, data: typing.Any) -> None:
        """
        Send a model to the websocket connection.
        """
        await self.send(data.model_dump(by_alias=True, exclude_none=True))

    def _parse(
        self, message: typing.Any
    ) -> "V1SpeechToTextRealtimeSocketClientResponse":
        if isinstance(message, bytes):
            return message
        try:
            json_data = json.loads(message)
        except JSONDecodeError:
            return message
        if (
            isinstance(json_data, dict)
            and json_data.get("message_type") == "session_started"
        ):
            try:
                return SessionStarted._unmap(json_data)
            except Exception:
                _logger.warning(
                    "Discarding a malformed SessionStarted WebSocket message."
                )
                return None
        if (
            isinstance(json_data, dict)
            and json_data.get("message_type") == "session_resumed"
        ):
            try:
                return SessionResumed._unmap(json_data)
            except Exception:
                _logger.warning(
                    "Discarding a malformed SessionResumed WebSocket message."
                )
                return None
        if (
            isinstance(json_data, dict)
            and json_data.get("message_type") == "session_state_reset"
        ):
            try:
                return SessionStateReset._unmap(json_data)
            except Exception:
                _logger.warning(
                    "Discarding a malformed SessionStateReset WebSocket message."
                )
                return None
        if (
            isinstance(json_data, dict)
            and json_data.get("message_type") == "partial_transcript"
        ):
            try:
                return PartialTranscript._unmap(json_data)
            except Exception:
                _logger.warning(
                    "Discarding a malformed PartialTranscript WebSocket message."
                )
                return None
        if (
            isinstance(json_data, dict)
            and json_data.get("message_type") == "eager_end_of_turn"
        ):
            try:
                return EagerEndOfTurn._unmap(json_data)
            except Exception:
                _logger.warning(
                    "Discarding a malformed EagerEndOfTurn WebSocket message."
                )
                return None
        if (
            isinstance(json_data, dict)
            and json_data.get("message_type") == "turn_resumed"
        ):
            try:
                return TurnResumed._unmap(json_data)
            except Exception:
                _logger.warning("Discarding a malformed TurnResumed WebSocket message.")
                return None
        if (
            isinstance(json_data, dict)
            and json_data.get("message_type") == "committed_transcript"
        ):
            try:
                return CommittedTranscript._unmap(json_data)
            except Exception:
                _logger.warning(
                    "Discarding a malformed CommittedTranscript WebSocket message."
                )
                return None
        if (
            isinstance(json_data, dict)
            and json_data.get("message_type") == "diarized_transcript"
        ):
            try:
                return DiarizedTranscript._unmap(json_data)
            except Exception:
                _logger.warning(
                    "Discarding a malformed DiarizedTranscript WebSocket message."
                )
                return None
        if (
            isinstance(json_data, dict)
            and json_data.get("message_type") == "speakers_merged"
        ):
            try:
                return SpeakersMerged._unmap(json_data)
            except Exception:
                _logger.warning(
                    "Discarding a malformed SpeakersMerged WebSocket message."
                )
                return None
        if (
            isinstance(json_data, dict)
            and json_data.get("message_type") == "speaker_names"
        ):
            try:
                return SpeakerNames._unmap(json_data)
            except Exception:
                _logger.warning(
                    "Discarding a malformed SpeakerNames WebSocket message."
                )
                return None
        if (
            isinstance(json_data, dict)
            and json_data.get("message_type") == "committed_transcript_with_timestamps"
        ):
            try:
                return CommittedTranscriptWithTimestamps._unmap(json_data)
            except Exception:
                _logger.warning(
                    "Discarding a malformed CommittedTranscriptWithTimestamps WebSocket message."
                )
                return None
        if (
            isinstance(json_data, dict)
            and json_data.get("message_type") == "committed_transcript_entities"
        ):
            try:
                return CommittedTranscriptEntities._unmap(json_data)
            except Exception:
                _logger.warning(
                    "Discarding a malformed CommittedTranscriptEntities WebSocket message."
                )
                return None
        if (
            isinstance(json_data, dict)
            and json_data.get("message_type") == "redacted_transcript"
        ):
            try:
                return RedactedTranscript._unmap(json_data)
            except Exception:
                _logger.warning(
                    "Discarding a malformed RedactedTranscript WebSocket message."
                )
                return None
        if isinstance(json_data, dict) and json_data.get("message_type") == "warning":
            try:
                return ScribeWarning._unmap(json_data)
            except Exception:
                _logger.warning(
                    "Discarding a malformed ScribeWarning WebSocket message."
                )
                return None
        if (
            isinstance(json_data, dict)
            and json_data.get("message_type") == "keyterms_updated"
        ):
            try:
                return KeytermsUpdated._unmap(json_data)
            except Exception:
                _logger.warning(
                    "Discarding a malformed KeytermsUpdated WebSocket message."
                )
                return None
        if (
            isinstance(json_data, dict)
            and json_data.get("message_type") == "keyterms_update_rejected"
        ):
            try:
                return KeytermsUpdateRejected._unmap(json_data)
            except Exception:
                _logger.warning(
                    "Discarding a malformed KeytermsUpdateRejected WebSocket message."
                )
                return None
        if isinstance(json_data, dict) and json_data.get("message_type") == "error":
            try:
                return ScribeError._unmap(json_data)
            except Exception:
                _logger.warning("Discarding a malformed ScribeError WebSocket message.")
                return None
        if (
            isinstance(json_data, dict)
            and json_data.get("message_type") == "auth_error"
        ):
            try:
                return ScribeAuthError._unmap(json_data)
            except Exception:
                _logger.warning(
                    "Discarding a malformed ScribeAuthError WebSocket message."
                )
                return None
        if (
            isinstance(json_data, dict)
            and json_data.get("message_type") == "quota_exceeded"
        ):
            try:
                return ScribeQuotaExceededError._unmap(json_data)
            except Exception:
                _logger.warning(
                    "Discarding a malformed ScribeQuotaExceededError WebSocket message."
                )
                return None
        if (
            isinstance(json_data, dict)
            and json_data.get("message_type") == "commit_throttled"
        ):
            try:
                return ScribeThrottledError._unmap(json_data)
            except Exception:
                _logger.warning(
                    "Discarding a malformed ScribeThrottledError WebSocket message."
                )
                return None
        if (
            isinstance(json_data, dict)
            and json_data.get("message_type") == "unaccepted_terms"
        ):
            try:
                return ScribeUnacceptedTermsError._unmap(json_data)
            except Exception:
                _logger.warning(
                    "Discarding a malformed ScribeUnacceptedTermsError WebSocket message."
                )
                return None
        if (
            isinstance(json_data, dict)
            and json_data.get("message_type") == "rate_limited"
        ):
            try:
                return ScribeRateLimitedError._unmap(json_data)
            except Exception:
                _logger.warning(
                    "Discarding a malformed ScribeRateLimitedError WebSocket message."
                )
                return None
        if (
            isinstance(json_data, dict)
            and json_data.get("message_type") == "queue_overflow"
        ):
            try:
                return ScribeQueueOverflowError._unmap(json_data)
            except Exception:
                _logger.warning(
                    "Discarding a malformed ScribeQueueOverflowError WebSocket message."
                )
                return None
        if (
            isinstance(json_data, dict)
            and json_data.get("message_type") == "resource_exhausted"
        ):
            try:
                return ScribeResourceExhaustedError._unmap(json_data)
            except Exception:
                _logger.warning(
                    "Discarding a malformed ScribeResourceExhaustedError WebSocket message."
                )
                return None
        if (
            isinstance(json_data, dict)
            and json_data.get("message_type") == "session_time_limit_exceeded"
        ):
            try:
                return ScribeSessionTimeLimitExceededError._unmap(json_data)
            except Exception:
                _logger.warning(
                    "Discarding a malformed ScribeSessionTimeLimitExceededError WebSocket message."
                )
                return None
        if (
            isinstance(json_data, dict)
            and json_data.get("message_type") == "input_error"
        ):
            try:
                return ScribeInputError._unmap(json_data)
            except Exception:
                _logger.warning(
                    "Discarding a malformed ScribeInputError WebSocket message."
                )
                return None
        if (
            isinstance(json_data, dict)
            and json_data.get("message_type") == "invalid_request"
        ):
            try:
                return ScribeInvalidRequestError._unmap(json_data)
            except Exception:
                _logger.warning(
                    "Discarding a malformed ScribeInvalidRequestError WebSocket message."
                )
                return None
        if (
            isinstance(json_data, dict)
            and json_data.get("message_type") == "chunk_size_exceeded"
        ):
            try:
                return ScribeChunkSizeExceededError._unmap(json_data)
            except Exception:
                _logger.warning(
                    "Discarding a malformed ScribeChunkSizeExceededError WebSocket message."
                )
                return None
        if (
            isinstance(json_data, dict)
            and json_data.get("message_type") == "insufficient_audio_activity"
        ):
            try:
                return ScribeInsufficientAudioActivityError._unmap(json_data)
            except Exception:
                _logger.warning(
                    "Discarding a malformed ScribeInsufficientAudioActivityError WebSocket message."
                )
                return None
        if (
            isinstance(json_data, dict)
            and json_data.get("message_type") == "transcriber_error"
        ):
            try:
                return ScribeTranscriberError._unmap(json_data)
            except Exception:
                _logger.warning(
                    "Discarding a malformed ScribeTranscriberError WebSocket message."
                )
                return None
        try:
            return _UNDISCRIMINATED_ADAPTER.validate_python(json_data)
        except Exception:
            _logger.warning(
                "Skipping unknown WebSocket message; update your SDK version to support new message types."
            )
            return None
