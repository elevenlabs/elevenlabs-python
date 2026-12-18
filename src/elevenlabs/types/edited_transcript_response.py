from __future__ import annotations
import typing
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel

EditedTranscriptResponseKind = typing.Union[typing.Literal["transcript"], typing.Any]


class EditedTranscriptResponse(BaseModel):
    """A transcript produced by the optional transcript edit (text only, untimed).

    :param kind: kind
    :type kind: EditedTranscriptResponseKind
    :param text: The edited transcript text.
    :type text: str
    :param edited_text: The edited transcript text. Same value as `text`; matches the `edited_text` field of the realtime `edited_transcript` event., defaults to None
    :type edited_text: str, optional
    """

    kind: EditedTranscriptResponseKind = Field(default="transcript")
    text: str = Field(description="The edited transcript text.")
    edited_text: Optional[str] = Field(
        default=None,
        description="The edited transcript text. Same value as `text`; matches the `edited_text` field of the realtime `edited_transcript` event.",
    )
