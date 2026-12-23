from __future__ import annotations
import typing
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel
from .agent_chat_response_part_client_event_data import (
    AgentChatResponsePartClientEventData,
)

AgentChatResponsePartClientEventType = typing.Union[
    typing.Literal["agent_chat_response_part"], typing.Any
]


class AgentChatResponsePartClientEvent(BaseModel):
    """AgentChatResponsePartClientEvent

    :param text_response_part: text_response_part
    :type text_response_part: AgentChatResponsePartClientEventData
    :param type: type, defaults to None
    :type type: AgentChatResponsePartClientEventType, optional
    """

    text_response_part: AgentChatResponsePartClientEventData
    type: Optional[AgentChatResponsePartClientEventType] = Field(default=None)
