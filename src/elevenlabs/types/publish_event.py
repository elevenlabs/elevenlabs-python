from __future__ import annotations
from typing import Union
from typing import Any
from typing import Annotated
from pydantic import TypeAdapter
from .user_audio_chunk import UserAudioChunk
from .feedback import Feedback
from .user_message import UserMessage
from .user_activity import UserActivity
from .multimodal_message import MultimodalMessage
from .conversation_pong import ConversationPong
from .client_tool_result import ClientToolResult
from .mcp_tool_approval_result import McpToolApprovalResult
from .contextual_update import ContextualUpdate
from .conversation_initiation_client_data import ConversationInitiationClientData

# Union type for PublishEvent
# Pydantic will attempt to validate against each type in order
PublishEvent = Union[
    UserAudioChunk,
    Feedback,
    UserMessage,
    UserActivity,
    MultimodalMessage,
    ConversationPong,
    ClientToolResult,
    McpToolApprovalResult,
    ContextualUpdate,
    ConversationInitiationClientData,
]
# TypeAdapter for runtime validation of PublishEvent
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

PublishEvent_adapter: TypeAdapter[Any] = TypeAdapter(PublishEvent)
