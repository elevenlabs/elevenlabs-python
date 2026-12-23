from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel


class UserAudioChunk(BaseModel):
    """UserAudioChunk

    :param user_audio_chunk: Base64-encoded audio data from the user's microphone.
    :type user_audio_chunk: str
    """

    user_audio_chunk: str = Field(
        description="Base64-encoded audio data from the user's microphone."
    )
