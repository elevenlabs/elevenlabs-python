from __future__ import annotations
import typing
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel

DubbingQueueOverflowErrorMessageType = typing.Union[
    typing.Literal["queue_overflow"], typing.Any
]


class DubbingQueueOverflowError(BaseModel):
    """DubbingQueueOverflowError

    :param message_type: message_type
    :type message_type: DubbingQueueOverflowErrorMessageType
    :param error: error
    :type error: str
    """

    message_type: DubbingQueueOverflowErrorMessageType = Field(default="queue_overflow")
    error: str
