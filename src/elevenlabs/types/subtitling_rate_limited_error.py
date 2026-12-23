from __future__ import annotations
import typing
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel

SubtitlingRateLimitedErrorMessageType = typing.Union[
    typing.Literal["rate_limited"], typing.Any
]


class SubtitlingRateLimitedError(BaseModel):
    """SubtitlingRateLimitedError

    :param message_type: message_type
    :type message_type: SubtitlingRateLimitedErrorMessageType
    :param error: error
    :type error: str
    """

    message_type: SubtitlingRateLimitedErrorMessageType = Field(default="rate_limited")
    error: str
