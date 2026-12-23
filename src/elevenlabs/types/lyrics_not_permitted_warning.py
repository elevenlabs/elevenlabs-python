from __future__ import annotations
import typing
from typing import List
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel

LyricsNotPermittedWarningType = typing.Union[
    typing.Literal["lyrics_not_permitted"], typing.Any
]


class LyricsNotPermittedWarning(BaseModel):
    """LyricsNotPermittedWarning

    :param type: Identifies this warning; branch on it to read the other fields.
    :type type: LyricsNotPermittedWarningType
    :param segment_ids: Segments whose lyrics matched licensed music. They were left untranslated.
    :type segment_ids: List[str]
    :param message: Human-readable description of the warning, for display. The wording may change at any time, so we recommend branching on `type` instead.
    :type message: str
    """

    type: LyricsNotPermittedWarningType = Field(
        default="lyrics_not_permitted",
        description="Identifies this warning; branch on it to read the other fields.",
    )
    segment_ids: List[str] = Field(
        description="Segments whose lyrics matched licensed music. They were left untranslated."
    )
    message: str = Field(
        description="Human-readable description of the warning, for display. The wording may change at any time, so we recommend branching on `type` instead."
    )
