from __future__ import annotations
from typing import Union
from typing import Any
from typing import Annotated
from pydantic import TypeAdapter
from .conversation_initiation_metadata import ConversationInitiationMetadata
from .agent_response_complete import AgentResponseComplete
from .context_usage import ContextUsage
from .agent_speaker import AgentSpeaker
from .mcp_tool_call import McpToolCall
from .client_error import ClientError
from .guardrail_triggered import GuardrailTriggered
from .conversation_user_transcript import ConversationUserTranscript
from .conversation_agent_response import ConversationAgentResponse
from .queue_status import QueueStatus
from .agent_response_correction import AgentResponseCorrection
from .agent_response_metadata import AgentResponseMetadata
from .audio_response import AudioResponse
from .interruption import Interruption
from .vad_score import VadScore
from .agent_chat_response_part import AgentChatResponsePart
from .client_tool_call import ClientToolCall
from .agent_tool_response import AgentToolResponse
from .agent_tool_response_full_payload import AgentToolResponseFullPayload
from .agent_tool_request import AgentToolRequest
from .conversation_ping import ConversationPing
from .mcp_connection_status import McpConnectionStatus

# Union type for SubscribeEvent
# Pydantic will attempt to validate against each type in order
SubscribeEvent = Union[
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
# TypeAdapter for runtime validation of SubscribeEvent
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

SubscribeEvent_adapter: TypeAdapter[Any] = TypeAdapter(SubscribeEvent)
