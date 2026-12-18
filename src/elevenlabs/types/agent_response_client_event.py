from __future__ import annotations
import typing
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Union
from .utils.base_model import BaseModel
from .agent_response_client_event_data import AgentResponseClientEventData

AgentResponseClientEventType = typing.Union[
    typing.Literal["agent_response"], typing.Any
]


class AgentResponseClientEvent(BaseModel):
    """AgentResponseClientEvent

    :param agent_response_event: agent_response_event
    :type agent_response_event: AgentResponseClientEventData
    :param type: type, defaults to None
    :type type: AgentResponseClientEventType, optional
    """

    agent_response_event: AgentResponseClientEventData
    type: Optional[AgentResponseClientEventType] = Field(default=None)
