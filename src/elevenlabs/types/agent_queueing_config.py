from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Union
from .utils.base_model import BaseModel
from .agent_hold_audio_config import AgentHoldAudioConfig


class AgentQueueingConfig(BaseModel):
    """AgentQueueingConfig

    :param enabled: Hold callers in a wait queue when the agent is at its concurrency limit, instead of rejecting them immediately. New agents are created with queueing enabled unless this field is set explicitly., defaults to None
    :type enabled: bool, optional
    :param wait_timeout_seconds: Maximum time a caller can wait in the queue before being rejected, defaults to None
    :type wait_timeout_seconds: int, optional
    :param hold_audio: Custom hold audio played to queued callers; when unset, callers hear the default hold tone. Read-only: set it by uploading a file through the agent hold-audio endpoint., defaults to None
    :type hold_audio: AgentHoldAudioConfig, optional
    """

    enabled: Optional[bool] = Field(
        default=None,
        description="Hold callers in a wait queue when the agent is at its concurrency limit, instead of rejecting them immediately. New agents are created with queueing enabled unless this field is set explicitly.",
    )
    wait_timeout_seconds: Optional[int] = Field(
        default=None,
        description="Maximum time a caller can wait in the queue before being rejected",
    )
    hold_audio: Optional[AgentHoldAudioConfig] = Field(
        default=None,
        description="Custom hold audio played to queued callers; when unset, callers hear the default hold tone. Read-only: set it by uploading a file through the agent hold-audio endpoint.",
    )
