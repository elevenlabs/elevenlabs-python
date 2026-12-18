from __future__ import annotations
import typing
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel

DubbingRateLimitedErrorMessageType = typing.Union[
    typing.Literal["rate_limited"], typing.Any
]


class DubbingRateLimitedError(BaseModel):
    """DubbingRateLimitedError

    :param message_type: message_type
    :type message_type: DubbingRateLimitedErrorMessageType
    :param error: error
    :type error: str
    """

    message_type: DubbingRateLimitedErrorMessageType = Field(default="rate_limited")
    error: str
