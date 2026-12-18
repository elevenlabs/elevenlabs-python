from __future__ import annotations
import typing
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel

TranslateStatusMessageType = typing.Union[typing.Literal["status"], typing.Any]


class TranslateStatus(BaseModel):
    """TranslateStatus

    :param message_type: message_type
    :type message_type: TranslateStatusMessageType
    :param status: status
    :type status: str
    """

    message_type: TranslateStatusMessageType = Field(default="status")
    status: str
