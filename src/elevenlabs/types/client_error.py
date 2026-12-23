from __future__ import annotations
import typing
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel


class ClientErrorErrorEvent(BaseModel):
    """ClientErrorErrorEvent

    :param code: code
    :type code: int
    :param error_name: error_name
    :type error_name: str
    :param message: message, defaults to None
    :type message: str, optional
    """

    code: int
    error_name: str
    message: Optional[str] = Field(default=None)


ClientErrorType = typing.Union[typing.Literal["client_error"], typing.Any]


class ClientError(BaseModel):
    """ClientError

    :param error_event: error_event
    :type error_event: ClientErrorErrorEvent
    :param type: type, defaults to None
    :type type: ClientErrorType, optional
    """

    error_event: ClientErrorErrorEvent
    type: Optional[ClientErrorType] = Field(default=None)
