from __future__ import annotations
import typing
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel

DubbingInputAudioChunkMessageType = typing.Union[
    typing.Literal["input_audio_chunk"], typing.Any
]


class DubbingInputAudioChunk(BaseModel):
    """DubbingInputAudioChunk

    :param message_type: message_type
    :type message_type: DubbingInputAudioChunkMessageType
    :param audio_base_64: audio_base_64
    :type audio_base_64: str
    """

    message_type: DubbingInputAudioChunkMessageType = Field(default="input_audio_chunk")
    audio_base_64: str
