from __future__ import annotations
import typing
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel

TranslateErrorMessageType = typing.Union[typing.Literal["error"], typing.Any]


class TranslateError(BaseModel):
    """TranslateError

    :param message_type: message_type
    :type message_type: TranslateErrorMessageType
    :param error: error
    :type error: str
    """

    message_type: TranslateErrorMessageType = Field(default="error")
    error: str
