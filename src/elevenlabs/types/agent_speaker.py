from __future__ import annotations
import typing
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel


class AgentSpeakerAgentSpeakerEvent(BaseModel):
    """AgentSpeakerAgentSpeakerEvent

    :param voice_id: voice_id
    :type voice_id: str
    :param event_id: event_id
    :type event_id: int
    """

    voice_id: str
    event_id: int


AgentSpeakerType = typing.Union[typing.Literal["agent_speaker"], typing.Any]


class AgentSpeaker(BaseModel):
    """AgentSpeaker

    :param agent_speaker_event: agent_speaker_event
    :type agent_speaker_event: AgentSpeakerAgentSpeakerEvent
    :param type: type, defaults to None
    :type type: AgentSpeakerType, optional
    """

    agent_speaker_event: AgentSpeakerAgentSpeakerEvent
    type: Optional[AgentSpeakerType] = Field(default=None)
