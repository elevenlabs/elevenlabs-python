from __future__ import annotations
import typing
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel

SubtitlingPartialTranscriptMessageType = typing.Union[
    typing.Literal["partial_transcript"], typing.Any
]


class SubtitlingPartialTranscript(BaseModel):
    """SubtitlingPartialTranscript

    :param message_type: message_type
    :type message_type: SubtitlingPartialTranscriptMessageType
    :param text: text
    :type text: str
    :param language_code: The language of the speech so far in the current segment. Null until the text is long enough to tell and the same language has been seen on consecutive partials. The final transcript's language_code is authoritative., defaults to None
    :type language_code: str, optional
    """

    message_type: SubtitlingPartialTranscriptMessageType = Field(
        default="partial_transcript"
    )
    text: str
    language_code: Optional[str] = Field(
        default=None,
        description="The language of the speech so far in the current segment. Null until the text is long enough to tell and the same language has been seen on consecutive partials. The final transcript's language_code is authoritative.",
    )
