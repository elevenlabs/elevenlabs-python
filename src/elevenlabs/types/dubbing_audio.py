from __future__ import annotations
import typing
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel

DubbingAudioMessageType = typing.Union[typing.Literal["audio"], typing.Any]


class DubbingAudio(BaseModel):
    """DubbingAudio

    :param message_type: message_type
    :type message_type: DubbingAudioMessageType
    :param data: data
    :type data: str
    :param sample_rate: sample_rate
    :type sample_rate: int
    """

    message_type: DubbingAudioMessageType = Field(default="audio")
    data: str
    sample_rate: int
