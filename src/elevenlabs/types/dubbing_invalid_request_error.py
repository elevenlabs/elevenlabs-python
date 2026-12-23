from __future__ import annotations
import typing
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel

DubbingInvalidRequestErrorMessageType = typing.Union[
    typing.Literal["invalid_request"], typing.Any
]


class DubbingInvalidRequestError(BaseModel):
    """DubbingInvalidRequestError

    :param message_type: message_type
    :type message_type: DubbingInvalidRequestErrorMessageType
    :param error: error
    :type error: str
    """

    message_type: DubbingInvalidRequestErrorMessageType = Field(
        default="invalid_request"
    )
    error: str
