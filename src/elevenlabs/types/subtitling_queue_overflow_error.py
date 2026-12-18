from __future__ import annotations
import typing
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel

SubtitlingQueueOverflowErrorMessageType = typing.Union[
    typing.Literal["queue_overflow"], typing.Any
]


class SubtitlingQueueOverflowError(BaseModel):
    """SubtitlingQueueOverflowError

    :param message_type: message_type
    :type message_type: SubtitlingQueueOverflowErrorMessageType
    :param error: error
    :type error: str
    """

    message_type: SubtitlingQueueOverflowErrorMessageType = Field(
        default="queue_overflow"
    )
    error: str
