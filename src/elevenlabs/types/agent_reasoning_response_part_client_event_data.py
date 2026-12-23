from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel
from .agent_chat_response_part_type import AgentChatResponsePartType


class AgentReasoningResponsePartClientEventData(BaseModel):
    """AgentReasoningResponsePartClientEventData

    :param text: text
    :type text: str
    :param type: type
    :type type: AgentChatResponsePartType
    :param event_id: event_id
    :type event_id: int
    """

    text: str
    type: AgentChatResponsePartType
    event_id: int
