from __future__ import annotations
import typing
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Union
from .utils.base_model import BaseModel
from .agent_response_metadata_client_event_data import (
    AgentResponseMetadataClientEventData,
)

AgentResponseMetadataStreamedEventType = typing.Union[
    typing.Literal["agent_response_metadata"], typing.Any
]


class AgentResponseMetadataStreamedEvent(BaseModel):
    """AgentResponseMetadataStreamedEvent

    :param agent_response_metadata_event: agent_response_metadata_event
    :type agent_response_metadata_event: AgentResponseMetadataClientEventData
    :param type: type, defaults to None
    :type type: AgentResponseMetadataStreamedEventType, optional
    """

    agent_response_metadata_event: AgentResponseMetadataClientEventData
    type: Optional[AgentResponseMetadataStreamedEventType] = Field(default=None)
