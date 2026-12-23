from __future__ import annotations
import typing
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel

DubbingTranscriberErrorMessageType = typing.Union[
    typing.Literal["transcriber_error"], typing.Any
]


class DubbingTranscriberError(BaseModel):
    """DubbingTranscriberError

    :param message_type: message_type
    :type message_type: DubbingTranscriberErrorMessageType
    :param error: error
    :type error: str
    """

    message_type: DubbingTranscriberErrorMessageType = Field(
        default="transcriber_error"
    )
    error: str
