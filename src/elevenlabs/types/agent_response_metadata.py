from __future__ import annotations
import typing
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel


class AgentResponseMetadataAgentResponseMetadataEvent(BaseModel):
    """AgentResponseMetadataAgentResponseMetadataEvent

    :param metadata: metadata
    :type metadata: dict
    :param event_id: event_id
    :type event_id: int
    """

    metadata: dict
    event_id: int


AgentResponseMetadataType = typing.Union[
    typing.Literal["agent_response_metadata"], typing.Any
]


class AgentResponseMetadata(BaseModel):
    """AgentResponseMetadata

    :param agent_response_metadata_event: agent_response_metadata_event
    :type agent_response_metadata_event: AgentResponseMetadataAgentResponseMetadataEvent
    :param type: type, defaults to None
    :type type: AgentResponseMetadataType, optional
    """

    agent_response_metadata_event: AgentResponseMetadataAgentResponseMetadataEvent
    type: Optional[AgentResponseMetadataType] = Field(default=None)
