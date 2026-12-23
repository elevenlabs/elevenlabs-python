from __future__ import annotations
import typing
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel

TranslateEndOfStreamMessageType = typing.Union[
    typing.Literal["end_of_stream"], typing.Any
]


class TranslateEndOfStream(BaseModel):
    """TranslateEndOfStream

    :param message_type: message_type
    :type message_type: TranslateEndOfStreamMessageType
    """

    message_type: TranslateEndOfStreamMessageType = Field(default="end_of_stream")
