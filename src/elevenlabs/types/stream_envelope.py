from __future__ import annotations
from typing import Union
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Annotated
from pydantic import TypeAdapter
from typing import Literal
from .utils.base_model import BaseModel
from .stream_ended_event import StreamEndedEvent
from .agent_chat_response_part_client_event import AgentChatResponsePartClientEvent
from .agent_reasoning_response_part_client_event import (
    AgentReasoningResponsePartClientEvent,
)
from .agent_response_client_event import AgentResponseClientEvent
from .agent_tool_request_streamed_event import AgentToolRequestStreamedEvent
from .agent_tool_response_streamed_event import AgentToolResponseStreamedEvent
from .client_tool_call_event import ClientToolCallEvent
from .context_usage_client_event import ContextUsageClientEvent
from .mcp_tool_call_client_event import McpToolCallClientEvent
from .agent_tool_response_full_payload_streamed_event import (
    AgentToolResponseFullPayloadStreamedEvent,
)
from .agent_response_metadata_streamed_event import AgentResponseMetadataStreamedEvent


# fernMode variant type for a shared-component member of StreamEnvelopeEvent
class StreamEnvelopeEvent_StreamEnded(StreamEndedEvent):
    type: Literal["stream_ended"] = Field(default="stream_ended")


# fernMode variant type for a shared-component member of StreamEnvelopeEvent
class StreamEnvelopeEvent_AgentChatResponsePart(AgentChatResponsePartClientEvent):
    type: Literal["agent_chat_response_part"] = Field(
        default="agent_chat_response_part"
    )


# fernMode variant type for a shared-component member of StreamEnvelopeEvent
class StreamEnvelopeEvent_AgentReasoningResponsePart(
    AgentReasoningResponsePartClientEvent
):
    type: Literal["agent_reasoning_response_part"] = Field(
        default="agent_reasoning_response_part"
    )


# fernMode variant type for a shared-component member of StreamEnvelopeEvent
class StreamEnvelopeEvent_AgentResponse(AgentResponseClientEvent):
    type: Literal["agent_response"] = Field(default="agent_response")


# fernMode variant type for a shared-component member of StreamEnvelopeEvent
class StreamEnvelopeEvent_AgentToolRequest(AgentToolRequestStreamedEvent):
    type: Literal["agent_tool_request"] = Field(default="agent_tool_request")


# fernMode variant type for a shared-component member of StreamEnvelopeEvent
class StreamEnvelopeEvent_AgentToolResponse(AgentToolResponseStreamedEvent):
    type: Literal["agent_tool_response"] = Field(default="agent_tool_response")


# fernMode variant type for a shared-component member of StreamEnvelopeEvent
class StreamEnvelopeEvent_ClientToolCall(ClientToolCallEvent):
    type: Literal["client_tool_call"] = Field(default="client_tool_call")


# fernMode variant type for a shared-component member of StreamEnvelopeEvent
class StreamEnvelopeEvent_ContextUsage(ContextUsageClientEvent):
    type: Literal["context_usage"] = Field(default="context_usage")


# fernMode variant type for a shared-component member of StreamEnvelopeEvent
class StreamEnvelopeEvent_McpToolCall(McpToolCallClientEvent):
    type: Literal["mcp_tool_call"] = Field(default="mcp_tool_call")


# fernMode variant type for a shared-component member of StreamEnvelopeEvent
class StreamEnvelopeEvent_AgentToolResponseFullPayload(
    AgentToolResponseFullPayloadStreamedEvent
):
    type: Literal["agent_tool_response_full_payload"] = Field(
        default="agent_tool_response_full_payload"
    )


# fernMode variant type for a shared-component member of StreamEnvelopeEvent
class StreamEnvelopeEvent_AgentResponseMetadata(AgentResponseMetadataStreamedEvent):
    type: Literal["agent_response_metadata"] = Field(default="agent_response_metadata")


# Union type for StreamEnvelopeEvent
# Pydantic selects the member by the value of its "type" field
StreamEnvelopeEvent = Annotated[
    Union[
        StreamEnvelopeEvent_StreamEnded,
        StreamEnvelopeEvent_AgentChatResponsePart,
        StreamEnvelopeEvent_AgentReasoningResponsePart,
        StreamEnvelopeEvent_AgentResponse,
        StreamEnvelopeEvent_AgentToolRequest,
        StreamEnvelopeEvent_AgentToolResponse,
        StreamEnvelopeEvent_ClientToolCall,
        StreamEnvelopeEvent_ContextUsage,
        StreamEnvelopeEvent_McpToolCall,
        StreamEnvelopeEvent_AgentToolResponseFullPayload,
        StreamEnvelopeEvent_AgentResponseMetadata,
    ],
    Field(discriminator="type"),
]
# TypeAdapter for runtime validation of StreamEnvelopeEvent
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

StreamEnvelopeEvent_adapter: TypeAdapter[Any] = TypeAdapter(StreamEnvelopeEvent)


class StreamEnvelope(BaseModel):
    """StreamEnvelope

    :param conversation_id: conversation_id
    :type conversation_id: str
    :param turn_id: turn_id
    :type turn_id: str
    :param created_at_unix_ms: created_at_unix_ms
    :type created_at_unix_ms: int
    :param event: event
    :type event: StreamEnvelopeEvent
    """

    conversation_id: str
    turn_id: str
    created_at_unix_ms: int
    event: StreamEnvelopeEvent
