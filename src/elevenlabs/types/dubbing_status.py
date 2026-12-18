from __future__ import annotations
import typing
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel

DubbingStatusMessageType = typing.Union[typing.Literal["status"], typing.Any]

DubbingStatusStatus = typing.Union[typing.Literal["started", "stopped"], typing.Any]


class DubbingStatus(BaseModel):
    """DubbingStatus

    :param message_type: message_type
    :type message_type: DubbingStatusMessageType
    :param status: status
    :type status: DubbingStatusStatus
    """

    message_type: DubbingStatusMessageType = Field(default="status")
    status: DubbingStatusStatus
