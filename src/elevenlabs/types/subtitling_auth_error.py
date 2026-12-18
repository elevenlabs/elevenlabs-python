from __future__ import annotations
import typing
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel

SubtitlingAuthErrorMessageType = typing.Union[typing.Literal["auth_error"], typing.Any]


class SubtitlingAuthError(BaseModel):
    """SubtitlingAuthError

    :param message_type: message_type
    :type message_type: SubtitlingAuthErrorMessageType
    :param error: error
    :type error: str
    """

    message_type: SubtitlingAuthErrorMessageType = Field(default="auth_error")
    error: str
