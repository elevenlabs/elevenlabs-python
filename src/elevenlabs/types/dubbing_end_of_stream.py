from __future__ import annotations
import typing
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel

DubbingEndOfStreamMessageType = typing.Union[
    typing.Literal["end_of_stream"], typing.Any
]


class DubbingEndOfStream(BaseModel):
    """DubbingEndOfStream

    :param message_type: message_type
    :type message_type: DubbingEndOfStreamMessageType
    """

    message_type: DubbingEndOfStreamMessageType = Field(default="end_of_stream")
