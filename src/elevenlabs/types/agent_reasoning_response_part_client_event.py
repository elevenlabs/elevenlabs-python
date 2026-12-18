from __future__ import annotations
import typing
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel
from .agent_reasoning_response_part_client_event_data import (
    AgentReasoningResponsePartClientEventData,
)

AgentReasoningResponsePartClientEventType = typing.Union[
    typing.Literal["agent_reasoning_response_part"], typing.Any
]


class AgentReasoningResponsePartClientEvent(BaseModel):
    """AgentReasoningResponsePartClientEvent

    :param reasoning_response_part: reasoning_response_part
    :type reasoning_response_part: AgentReasoningResponsePartClientEventData
    :param type: type, defaults to None
    :type type: AgentReasoningResponsePartClientEventType, optional
    """

    reasoning_response_part: AgentReasoningResponsePartClientEventData
    type: Optional[AgentReasoningResponsePartClientEventType] = Field(default=None)
