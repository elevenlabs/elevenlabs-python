from __future__ import annotations
import typing
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel
from .agent_tool_response_full_payload_client_event_data import (
    AgentToolResponseFullPayloadClientEventData,
)

AgentToolResponseFullPayloadStreamedEventType = typing.Union[
    typing.Literal["agent_tool_response_full_payload"], typing.Any
]


class AgentToolResponseFullPayloadStreamedEvent(BaseModel):
    """AgentToolResponseFullPayloadStreamedEvent

    :param agent_tool_response_full_payload: agent_tool_response_full_payload
    :type agent_tool_response_full_payload: AgentToolResponseFullPayloadClientEventData
    :param type: type, defaults to None
    :type type: AgentToolResponseFullPayloadStreamedEventType, optional
    """

    agent_tool_response_full_payload: AgentToolResponseFullPayloadClientEventData
    type: Optional[AgentToolResponseFullPayloadStreamedEventType] = Field(default=None)
