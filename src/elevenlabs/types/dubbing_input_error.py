from __future__ import annotations
import typing
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel

DubbingInputErrorMessageType = typing.Union[typing.Literal["input_error"], typing.Any]


class DubbingInputError(BaseModel):
    """DubbingInputError

    :param message_type: message_type
    :type message_type: DubbingInputErrorMessageType
    :param error: error
    :type error: str
    """

    message_type: DubbingInputErrorMessageType = Field(default="input_error")
    error: str
