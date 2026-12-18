from __future__ import annotations
import typing
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel

SubtitlingFinalTranscriptMessageType = typing.Union[
    typing.Literal["final_transcript"], typing.Any
]


class SubtitlingFinalTranscript(BaseModel):
    """SubtitlingFinalTranscript

    :param message_type: message_type
    :type message_type: SubtitlingFinalTranscriptMessageType
    :param text: text
    :type text: str
    :param language_code: The detected language of the segment's speech, as an ISO 639 code (for example `en`, `zh` or `yue`), detected the same way as the realtime speech-to-text `language_code`. Null when the language could not be determined., defaults to None
    :type language_code: str, optional
    """

    message_type: SubtitlingFinalTranscriptMessageType = Field(
        default="final_transcript"
    )
    text: str
    language_code: Optional[str] = Field(
        default=None,
        description="The detected language of the segment's speech, as an ISO 639 code (for example `en`, `zh` or `yue`), detected the same way as the realtime speech-to-text `language_code`. Null when the language could not be determined.",
    )
