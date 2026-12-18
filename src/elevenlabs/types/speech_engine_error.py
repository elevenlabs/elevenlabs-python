from __future__ import annotations
import typing
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel

SpeechEngineErrorType = typing.Union[typing.Literal["error"], typing.Any]


class SpeechEngineError(BaseModel):
    """SpeechEngineError

    :param type: type
    :type type: SpeechEngineErrorType
    :param message: Human-readable description of the error.
    :type message: str
    """

    type: SpeechEngineErrorType = Field(default="error")
    message: str = Field(description="Human-readable description of the error.")
