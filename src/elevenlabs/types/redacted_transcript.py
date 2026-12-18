from __future__ import annotations
import typing
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Union
from .utils.base_model import BaseModel

RedactedTranscriptMessageType = typing.Union[
    typing.Literal["redacted_transcript"], typing.Any
]


class RedactedTranscript(BaseModel):
    """RedactedTranscript

    :param message_type: message_type, defaults to None
    :type message_type: RedactedTranscriptMessageType, optional
    :param channel_index: Zero-based audio channel index, present on multichannel sessions., defaults to None
    :type channel_index: int, optional
    :param text: text
    :type text: str
    :param redacted_text: redacted_text
    :type redacted_text: str
    """

    message_type: Optional[RedactedTranscriptMessageType] = Field(default=None)
    channel_index: Optional[int] = Field(
        default=None,
        description="Zero-based audio channel index, present on multichannel sessions.",
    )
    text: str
    redacted_text: str
