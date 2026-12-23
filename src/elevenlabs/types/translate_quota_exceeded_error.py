from __future__ import annotations
import typing
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel

TranslateQuotaExceededErrorMessageType = typing.Union[
    typing.Literal["quota_exceeded"], typing.Any
]


class TranslateQuotaExceededError(BaseModel):
    """TranslateQuotaExceededError

    :param message_type: message_type
    :type message_type: TranslateQuotaExceededErrorMessageType
    :param error: error
    :type error: str
    """

    message_type: TranslateQuotaExceededErrorMessageType = Field(
        default="quota_exceeded"
    )
    error: str
