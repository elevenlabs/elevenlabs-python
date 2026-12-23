from __future__ import annotations
import typing
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Union
from .utils.base_model import BaseModel

ScribeResourceExhaustedErrorMessageType = typing.Union[
    typing.Literal["resource_exhausted"], typing.Any
]


class ScribeResourceExhaustedError(BaseModel):
    """ScribeResourceExhaustedError

    :param message_type: message_type
    :type message_type: ScribeResourceExhaustedErrorMessageType
    :param error: error
    :type error: str
    :param channel_index: Zero-based audio channel index, present on multichannel sessions., defaults to None
    :type channel_index: int, optional
    """

    message_type: ScribeResourceExhaustedErrorMessageType = Field(
        default="resource_exhausted"
    )
    error: str
    channel_index: Optional[int] = Field(
        default=None,
        description="Zero-based audio channel index, present on multichannel sessions.",
    )
