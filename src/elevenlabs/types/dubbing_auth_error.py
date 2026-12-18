from __future__ import annotations
import typing
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel

DubbingAuthErrorMessageType = typing.Union[typing.Literal["auth_error"], typing.Any]


class DubbingAuthError(BaseModel):
    """DubbingAuthError

    :param message_type: message_type
    :type message_type: DubbingAuthErrorMessageType
    :param error: error
    :type error: str
    """

    message_type: DubbingAuthErrorMessageType = Field(default="auth_error")
    error: str
