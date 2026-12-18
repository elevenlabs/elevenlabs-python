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
    AgentChatResponsePart,
    AgentResponseComplete,
    AgentResponseCorrection,
    AgentResponseMetadata,
    AgentSpeaker,
    AgentToolRequest,
    AgentToolResponse,
    AgentToolResponseFullPayload,
    AudioResponse,
    ClientError,
    ClientToolCall,
    ContextUsage,
    ConversationAgentResponse,
    ConversationInitiationMetadata,
    ConversationPing,
    ConversationUserTranscript,
    GuardrailTriggered,
    Interruption,
    McpConnectionStatus,
    McpToolCall,
    PublishEvent,
    QueueStatus,
    VadScore,
)

_logger = logging.getLogger(__name__)

V1ConvaiConversationSocketClientResponse = typing.Union[
    bytes,
    str,
    None,
    ConversationInitiationMetadata,
    AgentResponseComplete,
    ContextUsage,
    AgentSpeaker,
    McpToolCall,
    ClientError,
    GuardrailTriggered,
    ConversationUserTranscript,
    ConversationAgentResponse,
    QueueStatus,
    AgentResponseCorrection,
    AgentResponseMetadata,
    AudioResponse,
    Interruption,
    VadScore,
    AgentChatResponsePart,
    ClientToolCall,
    AgentToolResponse,
    AgentToolResponseFullPayload,
    AgentToolRequest,
    ConversationPing,
    McpConnectionStatus,
]


class V1ConvaiConversationSocketClient(EventEmitterMixin):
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

    def recv(self) -> "V1ConvaiConversationSocketClientResponse":
        """
        Receive a single message from the websocket connection.
        """
        return self._parse(self._websocket.recv())

    def send_publish(self, message: PublishEvent) -> None:
        """
        Send a PublishEvent message to the websocket connection.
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

    def _parse(self, message: typing.Any) -> "V1ConvaiConversationSocketClientResponse":
        if isinstance(message, bytes):
            return message
        try:
            json_data = json.loads(message)
        except JSONDecodeError:
            return message
        if (
            isinstance(json_data, dict)
            and json_data.get("type") == "conversation_initiation_metadata"
        ):
            try:
                return ConversationInitiationMetadata._unmap(json_data)
            except Exception:
                _logger.warning(
                    "Discarding a malformed ConversationInitiationMetadata WebSocket message."
                )
                return None
        if (
            isinstance(json_data, dict)
            and json_data.get("type") == "agent_response_complete"
        ):
            try:
                return AgentResponseComplete._unmap(json_data)
            except Exception:
                _logger.warning(
                    "Discarding a malformed AgentResponseComplete WebSocket message."
                )
                return None
        if isinstance(json_data, dict) and json_data.get("type") == "context_usage":
            try:
                return ContextUsage._unmap(json_data)
            except Exception:
                _logger.warning(
                    "Discarding a malformed ContextUsage WebSocket message."
                )
                return None
        if isinstance(json_data, dict) and json_data.get("type") == "agent_speaker":
            try:
                return AgentSpeaker._unmap(json_data)
            except Exception:
                _logger.warning(
                    "Discarding a malformed AgentSpeaker WebSocket message."
                )
                return None
        if isinstance(json_data, dict) and json_data.get("type") == "mcp_tool_call":
            try:
                return McpToolCall._unmap(json_data)
            except Exception:
                _logger.warning("Discarding a malformed McpToolCall WebSocket message.")
                return None
        if isinstance(json_data, dict) and json_data.get("type") == "client_error":
            try:
                return ClientError._unmap(json_data)
            except Exception:
                _logger.warning("Discarding a malformed ClientError WebSocket message.")
                return None
        if (
            isinstance(json_data, dict)
            and json_data.get("type") == "guardrail_triggered"
        ):
            try:
                return GuardrailTriggered._unmap(json_data)
            except Exception:
                _logger.warning(
                    "Discarding a malformed GuardrailTriggered WebSocket message."
                )
                return None
        if isinstance(json_data, dict) and json_data.get("type") == "user_transcript":
            try:
                return ConversationUserTranscript._unmap(json_data)
            except Exception:
                _logger.warning(
                    "Discarding a malformed ConversationUserTranscript WebSocket message."
                )
                return None
        if isinstance(json_data, dict) and json_data.get("type") == "agent_response":
            try:
                return ConversationAgentResponse._unmap(json_data)
            except Exception:
                _logger.warning(
                    "Discarding a malformed ConversationAgentResponse WebSocket message."
                )
                return None
        if isinstance(json_data, dict) and json_data.get("type") == "queue_status":
            try:
                return QueueStatus._unmap(json_data)
            except Exception:
                _logger.warning("Discarding a malformed QueueStatus WebSocket message.")
                return None
        if (
            isinstance(json_data, dict)
            and json_data.get("type") == "agent_response_correction"
        ):
            try:
                return AgentResponseCorrection._unmap(json_data)
            except Exception:
                _logger.warning(
                    "Discarding a malformed AgentResponseCorrection WebSocket message."
                )
                return None
        if (
            isinstance(json_data, dict)
            and json_data.get("type") == "agent_response_metadata"
        ):
            try:
                return AgentResponseMetadata._unmap(json_data)
            except Exception:
                _logger.warning(
                    "Discarding a malformed AgentResponseMetadata WebSocket message."
                )
                return None
        if isinstance(json_data, dict) and json_data.get("type") == "audio":
            try:
                return AudioResponse._unmap(json_data)
            except Exception:
                _logger.warning(
                    "Discarding a malformed AudioResponse WebSocket message."
                )
                return None
        if isinstance(json_data, dict) and json_data.get("type") == "interruption":
            try:
                return Interruption._unmap(json_data)
            except Exception:
                _logger.warning(
                    "Discarding a malformed Interruption WebSocket message."
                )
                return None
        if isinstance(json_data, dict) and json_data.get("type") == "vad_score":
            try:
                return VadScore._unmap(json_data)
            except Exception:
                _logger.warning("Discarding a malformed VadScore WebSocket message.")
                return None
        if (
            isinstance(json_data, dict)
            and json_data.get("type") == "agent_chat_response_part"
        ):
            try:
                return AgentChatResponsePart._unmap(json_data)
            except Exception:
                _logger.warning(
                    "Discarding a malformed AgentChatResponsePart WebSocket message."
                )
                return None
        if isinstance(json_data, dict) and json_data.get("type") == "client_tool_call":
            try:
                return ClientToolCall._unmap(json_data)
            except Exception:
                _logger.warning(
                    "Discarding a malformed ClientToolCall WebSocket message."
                )
                return None
        if (
            isinstance(json_data, dict)
            and json_data.get("type") == "agent_tool_response"
        ):
            try:
                return AgentToolResponse._unmap(json_data)
            except Exception:
                _logger.warning(
                    "Discarding a malformed AgentToolResponse WebSocket message."
                )
                return None
        if (
            isinstance(json_data, dict)
            and json_data.get("type") == "agent_tool_response_full_payload"
        ):
            try:
                return AgentToolResponseFullPayload._unmap(json_data)
            except Exception:
                _logger.warning(
                    "Discarding a malformed AgentToolResponseFullPayload WebSocket message."
                )
                return None
        if (
            isinstance(json_data, dict)
            and json_data.get("type") == "agent_tool_request"
        ):
            try:
                return AgentToolRequest._unmap(json_data)
            except Exception:
                _logger.warning(
                    "Discarding a malformed AgentToolRequest WebSocket message."
                )
                return None
        if isinstance(json_data, dict) and json_data.get("type") == "ping":
            try:
                return ConversationPing._unmap(json_data)
            except Exception:
                _logger.warning(
                    "Discarding a malformed ConversationPing WebSocket message."
                )
                return None
        if (
            isinstance(json_data, dict)
            and json_data.get("type") == "mcp_connection_status"
        ):
            try:
                return McpConnectionStatus._unmap(json_data)
            except Exception:
                _logger.warning(
                    "Discarding a malformed McpConnectionStatus WebSocket message."
                )
                return None
        _logger.warning(
            "Skipping unknown WebSocket message; update your SDK version to support new message types."
        )
        return None


class AsyncV1ConvaiConversationSocketClient(EventEmitterMixin):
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

    async def recv(self) -> "V1ConvaiConversationSocketClientResponse":
        """
        Receive a single message from the websocket connection.
        """
        return self._parse(await self._websocket.recv())

    async def send_publish(self, message: PublishEvent) -> None:
        """
        Send a PublishEvent message to the websocket connection.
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

    def _parse(self, message: typing.Any) -> "V1ConvaiConversationSocketClientResponse":
        if isinstance(message, bytes):
            return message
        try:
            json_data = json.loads(message)
        except JSONDecodeError:
            return message
        if (
            isinstance(json_data, dict)
            and json_data.get("type") == "conversation_initiation_metadata"
        ):
            try:
                return ConversationInitiationMetadata._unmap(json_data)
            except Exception:
                _logger.warning(
                    "Discarding a malformed ConversationInitiationMetadata WebSocket message."
                )
                return None
        if (
            isinstance(json_data, dict)
            and json_data.get("type") == "agent_response_complete"
        ):
            try:
                return AgentResponseComplete._unmap(json_data)
            except Exception:
                _logger.warning(
                    "Discarding a malformed AgentResponseComplete WebSocket message."
                )
                return None
        if isinstance(json_data, dict) and json_data.get("type") == "context_usage":
            try:
                return ContextUsage._unmap(json_data)
            except Exception:
                _logger.warning(
                    "Discarding a malformed ContextUsage WebSocket message."
                )
                return None
        if isinstance(json_data, dict) and json_data.get("type") == "agent_speaker":
            try:
                return AgentSpeaker._unmap(json_data)
            except Exception:
                _logger.warning(
                    "Discarding a malformed AgentSpeaker WebSocket message."
                )
                return None
        if isinstance(json_data, dict) and json_data.get("type") == "mcp_tool_call":
            try:
                return McpToolCall._unmap(json_data)
            except Exception:
                _logger.warning("Discarding a malformed McpToolCall WebSocket message.")
                return None
        if isinstance(json_data, dict) and json_data.get("type") == "client_error":
            try:
                return ClientError._unmap(json_data)
            except Exception:
                _logger.warning("Discarding a malformed ClientError WebSocket message.")
                return None
        if (
            isinstance(json_data, dict)
            and json_data.get("type") == "guardrail_triggered"
        ):
            try:
                return GuardrailTriggered._unmap(json_data)
            except Exception:
                _logger.warning(
                    "Discarding a malformed GuardrailTriggered WebSocket message."
                )
                return None
        if isinstance(json_data, dict) and json_data.get("type") == "user_transcript":
            try:
                return ConversationUserTranscript._unmap(json_data)
            except Exception:
                _logger.warning(
                    "Discarding a malformed ConversationUserTranscript WebSocket message."
                )
                return None
        if isinstance(json_data, dict) and json_data.get("type") == "agent_response":
            try:
                return ConversationAgentResponse._unmap(json_data)
            except Exception:
                _logger.warning(
                    "Discarding a malformed ConversationAgentResponse WebSocket message."
                )
                return None
        if isinstance(json_data, dict) and json_data.get("type") == "queue_status":
            try:
                return QueueStatus._unmap(json_data)
            except Exception:
                _logger.warning("Discarding a malformed QueueStatus WebSocket message.")
                return None
        if (
            isinstance(json_data, dict)
            and json_data.get("type") == "agent_response_correction"
        ):
            try:
                return AgentResponseCorrection._unmap(json_data)
            except Exception:
                _logger.warning(
                    "Discarding a malformed AgentResponseCorrection WebSocket message."
                )
                return None
        if (
            isinstance(json_data, dict)
            and json_data.get("type") == "agent_response_metadata"
        ):
            try:
                return AgentResponseMetadata._unmap(json_data)
            except Exception:
                _logger.warning(
                    "Discarding a malformed AgentResponseMetadata WebSocket message."
                )
                return None
        if isinstance(json_data, dict) and json_data.get("type") == "audio":
            try:
                return AudioResponse._unmap(json_data)
            except Exception:
                _logger.warning(
                    "Discarding a malformed AudioResponse WebSocket message."
                )
                return None
        if isinstance(json_data, dict) and json_data.get("type") == "interruption":
            try:
                return Interruption._unmap(json_data)
            except Exception:
                _logger.warning(
                    "Discarding a malformed Interruption WebSocket message."
                )
                return None
        if isinstance(json_data, dict) and json_data.get("type") == "vad_score":
            try:
                return VadScore._unmap(json_data)
            except Exception:
                _logger.warning("Discarding a malformed VadScore WebSocket message.")
                return None
        if (
            isinstance(json_data, dict)
            and json_data.get("type") == "agent_chat_response_part"
        ):
            try:
                return AgentChatResponsePart._unmap(json_data)
            except Exception:
                _logger.warning(
                    "Discarding a malformed AgentChatResponsePart WebSocket message."
                )
                return None
        if isinstance(json_data, dict) and json_data.get("type") == "client_tool_call":
            try:
                return ClientToolCall._unmap(json_data)
            except Exception:
                _logger.warning(
                    "Discarding a malformed ClientToolCall WebSocket message."
                )
                return None
        if (
            isinstance(json_data, dict)
            and json_data.get("type") == "agent_tool_response"
        ):
            try:
                return AgentToolResponse._unmap(json_data)
            except Exception:
                _logger.warning(
                    "Discarding a malformed AgentToolResponse WebSocket message."
                )
                return None
        if (
            isinstance(json_data, dict)
            and json_data.get("type") == "agent_tool_response_full_payload"
        ):
            try:
                return AgentToolResponseFullPayload._unmap(json_data)
            except Exception:
                _logger.warning(
                    "Discarding a malformed AgentToolResponseFullPayload WebSocket message."
                )
                return None
        if (
            isinstance(json_data, dict)
            and json_data.get("type") == "agent_tool_request"
        ):
            try:
                return AgentToolRequest._unmap(json_data)
            except Exception:
                _logger.warning(
                    "Discarding a malformed AgentToolRequest WebSocket message."
                )
                return None
        if isinstance(json_data, dict) and json_data.get("type") == "ping":
            try:
                return ConversationPing._unmap(json_data)
            except Exception:
                _logger.warning(
                    "Discarding a malformed ConversationPing WebSocket message."
                )
                return None
        if (
            isinstance(json_data, dict)
            and json_data.get("type") == "mcp_connection_status"
        ):
            try:
                return McpConnectionStatus._unmap(json_data)
            except Exception:
                _logger.warning(
                    "Discarding a malformed McpConnectionStatus WebSocket message."
                )
                return None
        _logger.warning(
            "Skipping unknown WebSocket message; update your SDK version to support new message types."
        )
        return None
