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

from ..net.transport.events import EventEmitterMixin, EventType
from ..net.transport.websocket_state import WebSocketState, resolve_websocket_state
from ..types import (
    DubbingAudio,
    DubbingAudioOutputError,
    DubbingAuthError,
    DubbingCommittedTranscript,
    DubbingErrorPayload,
    DubbingInputError,
    DubbingInvalidRequestError,
    DubbingPartialTranscript,
    DubbingQueueOverflowError,
    DubbingRateLimitedError,
    DubbingSessionStarted,
    DubbingStatus,
    DubbingTranscriberError,
    DubbingTranslation,
    DubbingTranslationError,
    SendDubbingStreamMessage,
)

_logger = logging.getLogger(__name__)

V1DubbingLiveSocketClientResponse = typing.Union[
    bytes,
    str,
    None,
    DubbingSessionStarted,
    DubbingStatus,
    DubbingPartialTranscript,
    DubbingCommittedTranscript,
    DubbingTranslation,
    DubbingAudio,
    DubbingErrorPayload,
    DubbingAuthError,
    DubbingRateLimitedError,
    DubbingQueueOverflowError,
    DubbingInvalidRequestError,
    DubbingInputError,
    DubbingTranscriberError,
    DubbingTranslationError,
    DubbingAudioOutputError,
]


class V1DubbingLiveSocketClient(EventEmitterMixin):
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

    def recv(self) -> "V1DubbingLiveSocketClientResponse":
        """
        Receive a single message from the websocket connection.
        """
        return self._parse(self._websocket.recv())

    def send_publish(self, message: SendDubbingStreamMessage) -> None:
        """
        Send a SendDubbingStreamMessage message to the websocket connection.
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

    def _parse(self, message: typing.Any) -> "V1DubbingLiveSocketClientResponse":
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
                return DubbingSessionStarted._unmap(json_data)
            except Exception:
                _logger.warning(
                    "Discarding a malformed DubbingSessionStarted WebSocket message."
                )
                return None
        if isinstance(json_data, dict) and json_data.get("message_type") == "status":
            try:
                return DubbingStatus._unmap(json_data)
            except Exception:
                _logger.warning(
                    "Discarding a malformed DubbingStatus WebSocket message."
                )
                return None
        if (
            isinstance(json_data, dict)
            and json_data.get("message_type") == "partial_transcript"
        ):
            try:
                return DubbingPartialTranscript._unmap(json_data)
            except Exception:
                _logger.warning(
                    "Discarding a malformed DubbingPartialTranscript WebSocket message."
                )
                return None
        if (
            isinstance(json_data, dict)
            and json_data.get("message_type") == "committed_transcript"
        ):
            try:
                return DubbingCommittedTranscript._unmap(json_data)
            except Exception:
                _logger.warning(
                    "Discarding a malformed DubbingCommittedTranscript WebSocket message."
                )
                return None
        if (
            isinstance(json_data, dict)
            and json_data.get("message_type") == "translation"
        ):
            try:
                return DubbingTranslation._unmap(json_data)
            except Exception:
                _logger.warning(
                    "Discarding a malformed DubbingTranslation WebSocket message."
                )
                return None
        if isinstance(json_data, dict) and json_data.get("message_type") == "audio":
            try:
                return DubbingAudio._unmap(json_data)
            except Exception:
                _logger.warning(
                    "Discarding a malformed DubbingAudio WebSocket message."
                )
                return None
        if isinstance(json_data, dict) and json_data.get("message_type") == "error":
            try:
                return DubbingErrorPayload._unmap(json_data)
            except Exception:
                _logger.warning(
                    "Discarding a malformed DubbingErrorPayload WebSocket message."
                )
                return None
        if (
            isinstance(json_data, dict)
            and json_data.get("message_type") == "auth_error"
        ):
            try:
                return DubbingAuthError._unmap(json_data)
            except Exception:
                _logger.warning(
                    "Discarding a malformed DubbingAuthError WebSocket message."
                )
                return None
        if (
            isinstance(json_data, dict)
            and json_data.get("message_type") == "rate_limited"
        ):
            try:
                return DubbingRateLimitedError._unmap(json_data)
            except Exception:
                _logger.warning(
                    "Discarding a malformed DubbingRateLimitedError WebSocket message."
                )
                return None
        if (
            isinstance(json_data, dict)
            and json_data.get("message_type") == "queue_overflow"
        ):
            try:
                return DubbingQueueOverflowError._unmap(json_data)
            except Exception:
                _logger.warning(
                    "Discarding a malformed DubbingQueueOverflowError WebSocket message."
                )
                return None
        if (
            isinstance(json_data, dict)
            and json_data.get("message_type") == "invalid_request"
        ):
            try:
                return DubbingInvalidRequestError._unmap(json_data)
            except Exception:
                _logger.warning(
                    "Discarding a malformed DubbingInvalidRequestError WebSocket message."
                )
                return None
        if (
            isinstance(json_data, dict)
            and json_data.get("message_type") == "input_error"
        ):
            try:
                return DubbingInputError._unmap(json_data)
            except Exception:
                _logger.warning(
                    "Discarding a malformed DubbingInputError WebSocket message."
                )
                return None
        if (
            isinstance(json_data, dict)
            and json_data.get("message_type") == "transcriber_error"
        ):
            try:
                return DubbingTranscriberError._unmap(json_data)
            except Exception:
                _logger.warning(
                    "Discarding a malformed DubbingTranscriberError WebSocket message."
                )
                return None
        if (
            isinstance(json_data, dict)
            and json_data.get("message_type") == "translation_error"
        ):
            try:
                return DubbingTranslationError._unmap(json_data)
            except Exception:
                _logger.warning(
                    "Discarding a malformed DubbingTranslationError WebSocket message."
                )
                return None
        if (
            isinstance(json_data, dict)
            and json_data.get("message_type") == "audio_output_error"
        ):
            try:
                return DubbingAudioOutputError._unmap(json_data)
            except Exception:
                _logger.warning(
                    "Discarding a malformed DubbingAudioOutputError WebSocket message."
                )
                return None
        _logger.warning(
            "Skipping unknown WebSocket message; update your SDK version to support new message types."
        )
        return None


class AsyncV1DubbingLiveSocketClient(EventEmitterMixin):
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

    async def recv(self) -> "V1DubbingLiveSocketClientResponse":
        """
        Receive a single message from the websocket connection.
        """
        return self._parse(await self._websocket.recv())

    async def send_publish(self, message: SendDubbingStreamMessage) -> None:
        """
        Send a SendDubbingStreamMessage message to the websocket connection.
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

    def _parse(self, message: typing.Any) -> "V1DubbingLiveSocketClientResponse":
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
                return DubbingSessionStarted._unmap(json_data)
            except Exception:
                _logger.warning(
                    "Discarding a malformed DubbingSessionStarted WebSocket message."
                )
                return None
        if isinstance(json_data, dict) and json_data.get("message_type") == "status":
            try:
                return DubbingStatus._unmap(json_data)
            except Exception:
                _logger.warning(
                    "Discarding a malformed DubbingStatus WebSocket message."
                )
                return None
        if (
            isinstance(json_data, dict)
            and json_data.get("message_type") == "partial_transcript"
        ):
            try:
                return DubbingPartialTranscript._unmap(json_data)
            except Exception:
                _logger.warning(
                    "Discarding a malformed DubbingPartialTranscript WebSocket message."
                )
                return None
        if (
            isinstance(json_data, dict)
            and json_data.get("message_type") == "committed_transcript"
        ):
            try:
                return DubbingCommittedTranscript._unmap(json_data)
            except Exception:
                _logger.warning(
                    "Discarding a malformed DubbingCommittedTranscript WebSocket message."
                )
                return None
        if (
            isinstance(json_data, dict)
            and json_data.get("message_type") == "translation"
        ):
            try:
                return DubbingTranslation._unmap(json_data)
            except Exception:
                _logger.warning(
                    "Discarding a malformed DubbingTranslation WebSocket message."
                )
                return None
        if isinstance(json_data, dict) and json_data.get("message_type") == "audio":
            try:
                return DubbingAudio._unmap(json_data)
            except Exception:
                _logger.warning(
                    "Discarding a malformed DubbingAudio WebSocket message."
                )
                return None
        if isinstance(json_data, dict) and json_data.get("message_type") == "error":
            try:
                return DubbingErrorPayload._unmap(json_data)
            except Exception:
                _logger.warning(
                    "Discarding a malformed DubbingErrorPayload WebSocket message."
                )
                return None
        if (
            isinstance(json_data, dict)
            and json_data.get("message_type") == "auth_error"
        ):
            try:
                return DubbingAuthError._unmap(json_data)
            except Exception:
                _logger.warning(
                    "Discarding a malformed DubbingAuthError WebSocket message."
                )
                return None
        if (
            isinstance(json_data, dict)
            and json_data.get("message_type") == "rate_limited"
        ):
            try:
                return DubbingRateLimitedError._unmap(json_data)
            except Exception:
                _logger.warning(
                    "Discarding a malformed DubbingRateLimitedError WebSocket message."
                )
                return None
        if (
            isinstance(json_data, dict)
            and json_data.get("message_type") == "queue_overflow"
        ):
            try:
                return DubbingQueueOverflowError._unmap(json_data)
            except Exception:
                _logger.warning(
                    "Discarding a malformed DubbingQueueOverflowError WebSocket message."
                )
                return None
        if (
            isinstance(json_data, dict)
            and json_data.get("message_type") == "invalid_request"
        ):
            try:
                return DubbingInvalidRequestError._unmap(json_data)
            except Exception:
                _logger.warning(
                    "Discarding a malformed DubbingInvalidRequestError WebSocket message."
                )
                return None
        if (
            isinstance(json_data, dict)
            and json_data.get("message_type") == "input_error"
        ):
            try:
                return DubbingInputError._unmap(json_data)
            except Exception:
                _logger.warning(
                    "Discarding a malformed DubbingInputError WebSocket message."
                )
                return None
        if (
            isinstance(json_data, dict)
            and json_data.get("message_type") == "transcriber_error"
        ):
            try:
                return DubbingTranscriberError._unmap(json_data)
            except Exception:
                _logger.warning(
                    "Discarding a malformed DubbingTranscriberError WebSocket message."
                )
                return None
        if (
            isinstance(json_data, dict)
            and json_data.get("message_type") == "translation_error"
        ):
            try:
                return DubbingTranslationError._unmap(json_data)
            except Exception:
                _logger.warning(
                    "Discarding a malformed DubbingTranslationError WebSocket message."
                )
                return None
        if (
            isinstance(json_data, dict)
            and json_data.get("message_type") == "audio_output_error"
        ):
            try:
                return DubbingAudioOutputError._unmap(json_data)
            except Exception:
                _logger.warning(
                    "Discarding a malformed DubbingAudioOutputError WebSocket message."
                )
                return None
        _logger.warning(
            "Skipping unknown WebSocket message; update your SDK version to support new message types."
        )
        return None
