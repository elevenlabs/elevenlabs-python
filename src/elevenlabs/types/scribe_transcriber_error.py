from __future__ import annotations
import typing
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Union
from .utils.base_model import BaseModel

ScribeTranscriberErrorMessageType = typing.Union[
    typing.Literal["transcriber_error"], typing.Any
]


class ScribeTranscriberError(BaseModel):
    """ScribeTranscriberError

    :param message_type: message_type
    :type message_type: ScribeTranscriberErrorMessageType
    :param error: error
    :type error: str
    :param channel_index: Zero-based audio channel index, present on multichannel sessions., defaults to None
    :type channel_index: int, optional
    """

    message_type: ScribeTranscriberErrorMessageType = Field(default="transcriber_error")
    error: str
    channel_index: Optional[int] = Field(
        default=None,
        description="Zero-based audio channel index, present on multichannel sessions.",
    )
