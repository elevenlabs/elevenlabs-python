from __future__ import annotations
import typing
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel

SubtitlingTranslationErrorMessageType = typing.Union[
    typing.Literal["translation_error"], typing.Any
]


class SubtitlingTranslationError(BaseModel):
    """SubtitlingTranslationError

    :param message_type: message_type
    :type message_type: SubtitlingTranslationErrorMessageType
    :param error: error
    :type error: str
    """

    message_type: SubtitlingTranslationErrorMessageType = Field(
        default="translation_error"
    )
    error: str
