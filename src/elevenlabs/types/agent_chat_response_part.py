from __future__ import annotations
import typing
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel

AgentChatResponsePartTextResponsePartType = typing.Union[
    typing.Literal["start", "delta", "stop"], typing.Any
]


class AgentChatResponsePartTextResponsePart(BaseModel):
    """AgentChatResponsePartTextResponsePart

    :param text: text
    :type text: str
    :param type: type
    :type type: AgentChatResponsePartTextResponsePartType
    :param event_id: event_id
    :type event_id: int
    :param response_id: response_id
    :type response_id: str
    """

    text: str
    type: AgentChatResponsePartTextResponsePartType
    event_id: int
    response_id: str


Type2 = typing.Union[typing.Literal["agent_chat_response_part"], typing.Any]


class AgentChatResponsePart(BaseModel):
    """AgentChatResponsePart

    :param text_response_part: text_response_part
    :type text_response_part: AgentChatResponsePartTextResponsePart
    :param type: type, defaults to None
    :type type: Type2, optional
    """

    text_response_part: AgentChatResponsePartTextResponsePart
    type: Optional[Type2] = Field(default=None)
