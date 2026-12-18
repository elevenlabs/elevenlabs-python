from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel


class BodyPostAgentHoldAudioV1ConvaiAgentsAgentIdHoldAudioPost(BaseModel):
    """BodyPostAgentHoldAudioV1ConvaiAgentsAgentIdHoldAudioPost

    :param hold_audio_file: An MP3 or WAV file played on loop to callers waiting in the agent's concurrency wait queue. Maximum size 40 MB, maximum duration 180 seconds.
    :type hold_audio_file: bytes
    """

    hold_audio_file: bytes = Field(
        description="An MP3 or WAV file played on loop to callers waiting in the agent's concurrency wait queue. Maximum size 40 MB, maximum duration 180 seconds."
    )
