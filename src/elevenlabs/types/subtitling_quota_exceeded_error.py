from __future__ import annotations
import typing
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel

SubtitlingQuotaExceededErrorMessageType = typing.Union[
    typing.Literal["quota_exceeded"], typing.Any
]


class SubtitlingQuotaExceededError(BaseModel):
    """SubtitlingQuotaExceededError

    :param message_type: message_type
    :type message_type: SubtitlingQuotaExceededErrorMessageType
    :param error: error
    :type error: str
    """

    message_type: SubtitlingQuotaExceededErrorMessageType = Field(
        default="quota_exceeded"
    )
    error: str
