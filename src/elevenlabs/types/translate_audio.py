from __future__ import annotations
import typing
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel

TranslateAudioMessageType = typing.Union[typing.Literal["audio"], typing.Any]


class TranslateAudio(BaseModel):
    """TranslateAudio

    :param message_type: message_type
    :type message_type: TranslateAudioMessageType
    :param data: data
    :type data: str
    :param sample_rate: sample_rate
    :type sample_rate: int
    """

    message_type: TranslateAudioMessageType = Field(default="audio")
    data: str
    sample_rate: int
