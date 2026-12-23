from __future__ import annotations
import typing
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel

SubtitlingInputErrorMessageType = typing.Union[
    typing.Literal["input_error"], typing.Any
]


class SubtitlingInputError(BaseModel):
    """SubtitlingInputError

    :param message_type: message_type
    :type message_type: SubtitlingInputErrorMessageType
    :param error: error
    :type error: str
    """

    message_type: SubtitlingInputErrorMessageType = Field(default="input_error")
    error: str
