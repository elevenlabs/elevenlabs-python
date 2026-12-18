from __future__ import annotations
import typing
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel

DubbingTranslationMessageType = typing.Union[typing.Literal["translation"], typing.Any]


class DubbingTranslation(BaseModel):
    """DubbingTranslation

    :param message_type: message_type
    :type message_type: DubbingTranslationMessageType
    :param text: text
    :type text: str
    :param segment_id: segment_id
    :type segment_id: str
    :param start_s: start_s
    :type start_s: float
    :param end_s: end_s
    :type end_s: float
    :param speaker_id: speaker_id
    :type speaker_id: str
    """

    message_type: DubbingTranslationMessageType = Field(default="translation")
    text: str
    segment_id: str
    start_s: float
    end_s: float
    speaker_id: str
