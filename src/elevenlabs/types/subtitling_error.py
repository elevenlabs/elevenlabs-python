from __future__ import annotations
import typing
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel

SubtitlingErrorMessageType = typing.Union[typing.Literal["error"], typing.Any]


class SubtitlingError(BaseModel):
    """SubtitlingError

    :param message_type: message_type
    :type message_type: SubtitlingErrorMessageType
    :param error: error
    :type error: str
    """

    message_type: SubtitlingErrorMessageType = Field(default="error")
    error: str
