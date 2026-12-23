from __future__ import annotations
import typing
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel

SubtitlingEndOfStreamMessageType = typing.Union[
    typing.Literal["end_of_stream"], typing.Any
]


class SubtitlingEndOfStream(BaseModel):
    """SubtitlingEndOfStream

    :param message_type: message_type
    :type message_type: SubtitlingEndOfStreamMessageType
    """

    message_type: SubtitlingEndOfStreamMessageType = Field(default="end_of_stream")
