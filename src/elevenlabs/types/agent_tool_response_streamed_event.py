from __future__ import annotations
import typing
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel
from .agent_tool_response_client_event_data import AgentToolResponseClientEventData

AgentToolResponseStreamedEventType = typing.Union[
    typing.Literal["agent_tool_response"], typing.Any
]


class AgentToolResponseStreamedEvent(BaseModel):
    """AgentToolResponseStreamedEvent

    :param agent_tool_response: agent_tool_response
    :type agent_tool_response: AgentToolResponseClientEventData
    :param type: type, defaults to None
    :type type: AgentToolResponseStreamedEventType, optional
    """

    agent_tool_response: AgentToolResponseClientEventData
    type: Optional[AgentToolResponseStreamedEventType] = Field(default=None)
