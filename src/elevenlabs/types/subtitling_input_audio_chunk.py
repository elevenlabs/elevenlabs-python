from __future__ import annotations
import typing
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel

SubtitlingInputAudioChunkMessageType = typing.Union[
    typing.Literal["input_audio_chunk"], typing.Any
]


class SubtitlingInputAudioChunk(BaseModel):
    """SubtitlingInputAudioChunk

    :param message_type: message_type
    :type message_type: SubtitlingInputAudioChunkMessageType
    :param audio_base_64: Base64-encoded audio data. Recommended chunk size is around 100 ms of audio.
    :type audio_base_64: str
    """

    message_type: SubtitlingInputAudioChunkMessageType = Field(
        default="input_audio_chunk"
    )
    audio_base_64: str = Field(
        description="Base64-encoded audio data. Recommended chunk size is around 100 ms of audio."
    )
