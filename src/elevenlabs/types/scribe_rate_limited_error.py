from __future__ import annotations
import typing
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Union
from .utils.base_model import BaseModel

ScribeRateLimitedErrorMessageType = typing.Union[
    typing.Literal["rate_limited"], typing.Any
]


class ScribeRateLimitedError(BaseModel):
    """ScribeRateLimitedError

    :param message_type: message_type
    :type message_type: ScribeRateLimitedErrorMessageType
    :param error: error
    :type error: str
    :param channel_index: Zero-based audio channel index, present on multichannel sessions., defaults to None
    :type channel_index: int, optional
    """

    message_type: ScribeRateLimitedErrorMessageType = Field(default="rate_limited")
    error: str
    channel_index: Optional[int] = Field(
        default=None,
        description="Zero-based audio channel index, present on multichannel sessions.",
    )
