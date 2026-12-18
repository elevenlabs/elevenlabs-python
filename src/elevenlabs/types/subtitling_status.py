from __future__ import annotations
import typing
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel

SubtitlingStatusMessageType = typing.Union[typing.Literal["status"], typing.Any]


class SubtitlingStatus(BaseModel):
    """SubtitlingStatus

    :param message_type: message_type
    :type message_type: SubtitlingStatusMessageType
    :param status: status
    :type status: str
    """

    message_type: SubtitlingStatusMessageType = Field(default="status")
    status: str
