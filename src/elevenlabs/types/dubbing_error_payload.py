from __future__ import annotations
import typing
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel

DubbingErrorPayloadMessageType = typing.Union[typing.Literal["error"], typing.Any]


class DubbingErrorPayload(BaseModel):
    """DubbingErrorPayload

    :param message_type: message_type
    :type message_type: DubbingErrorPayloadMessageType
    :param error: error
    :type error: str
    """

    message_type: DubbingErrorPayloadMessageType = Field(default="error")
    error: str
