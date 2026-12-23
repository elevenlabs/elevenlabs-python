from __future__ import annotations
import typing
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel
from .agent_tool_request_client_event_data import AgentToolRequestClientEventData

AgentToolRequestStreamedEventType = typing.Union[
    typing.Literal["agent_tool_request"], typing.Any
]


class AgentToolRequestStreamedEvent(BaseModel):
    """AgentToolRequestStreamedEvent

    :param agent_tool_request: agent_tool_request
    :type agent_tool_request: AgentToolRequestClientEventData
    :param type: type, defaults to None
    :type type: AgentToolRequestStreamedEventType, optional
    """

    agent_tool_request: AgentToolRequestClientEventData
    type: Optional[AgentToolRequestStreamedEventType] = Field(default=None)
