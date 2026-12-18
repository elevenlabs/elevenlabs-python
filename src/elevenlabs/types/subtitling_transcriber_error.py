from __future__ import annotations
import typing
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel

SubtitlingTranscriberErrorMessageType = typing.Union[
    typing.Literal["transcriber_error"], typing.Any
]


class SubtitlingTranscriberError(BaseModel):
    """SubtitlingTranscriberError

    :param message_type: message_type
    :type message_type: SubtitlingTranscriberErrorMessageType
    :param error: error
    :type error: str
    """

    message_type: SubtitlingTranscriberErrorMessageType = Field(
        default="transcriber_error"
    )
    error: str
