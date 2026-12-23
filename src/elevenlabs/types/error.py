from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel


class Error(BaseModel):
    """Error

    :param message: message
    :type message: str
    :param error: error
    :type error: str
    :param code: code
    :type code: int
    :param param: param, defaults to None
    :type param: str, optional
    """

    message: str
    error: str
    code: int
    param: Optional[str] = Field(default=None)
