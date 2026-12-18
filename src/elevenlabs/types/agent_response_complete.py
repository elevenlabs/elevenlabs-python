from __future__ import annotations
import typing
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel


class AgentResponseCompleteAgentResponseCompleteEvent(BaseModel):
    """AgentResponseCompleteAgentResponseCompleteEvent

    :param event_id: event_id
    :type event_id: int
    """

    event_id: int


AgentResponseCompleteType = typing.Union[
    typing.Literal["agent_response_complete"], typing.Any
]


class AgentResponseComplete(BaseModel):
    """AgentResponseComplete

    :param agent_response_complete_event: agent_response_complete_event
    :type agent_response_complete_event: AgentResponseCompleteAgentResponseCompleteEvent
    :param type: type, defaults to None
    :type type: AgentResponseCompleteType, optional
    """

    agent_response_complete_event: AgentResponseCompleteAgentResponseCompleteEvent
    type: Optional[AgentResponseCompleteType] = Field(default=None)
