from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel
from .agent_hold_audio_config import AgentHoldAudioConfig


class PostAgentHoldAudioResponseModel(BaseModel):
    """PostAgentHoldAudioResponseModel

    :param agent_id: agent_id
    :type agent_id: str
    :param hold_audio: Custom hold audio played on loop to callers waiting in the agent's queue. Set by uploading a file through the agent hold-audio endpoint. Values sent in agent create or update requests are ignored.
    :type hold_audio: AgentHoldAudioConfig
    """

    agent_id: str
    hold_audio: AgentHoldAudioConfig = Field(
        description="Custom hold audio played on loop to callers waiting in the agent's queue. Set by uploading a file through the agent hold-audio endpoint. Values sent in agent create or update requests are ignored."
    )
