from __future__ import annotations
import typing
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel

TranslateTranslationMessageType = typing.Union[
    typing.Literal["translation"], typing.Any
]


class TranslateTranslation(BaseModel):
    """TranslateTranslation

    :param message_type: message_type
    :type message_type: TranslateTranslationMessageType
    :param text: text
    :type text: str
    """

    message_type: TranslateTranslationMessageType = Field(default="translation")
    text: str
