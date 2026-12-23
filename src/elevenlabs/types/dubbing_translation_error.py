from __future__ import annotations
import typing
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel

DubbingTranslationErrorMessageType = typing.Union[
    typing.Literal["translation_error"], typing.Any
]


class DubbingTranslationError(BaseModel):
    """DubbingTranslationError

    :param message_type: message_type
    :type message_type: DubbingTranslationErrorMessageType
    :param error: error
    :type error: str
    """

    message_type: DubbingTranslationErrorMessageType = Field(
        default="translation_error"
    )
    error: str
