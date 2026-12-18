from __future__ import annotations
import typing
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel

DubbingPartialTranscriptMessageType = typing.Union[
    typing.Literal["partial_transcript"], typing.Any
]


class DubbingPartialTranscript(BaseModel):
    """DubbingPartialTranscript

    :param message_type: message_type
    :type message_type: DubbingPartialTranscriptMessageType
    :param text: text
    :type text: str
    """

    message_type: DubbingPartialTranscriptMessageType = Field(
        default="partial_transcript"
    )
    text: str
