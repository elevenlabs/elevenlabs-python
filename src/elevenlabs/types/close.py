from __future__ import annotations
import typing
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel

CloseType = typing.Union[typing.Literal["close"], typing.Any]


class Close(BaseModel):
    """Close

    :param type: type
    :type type: CloseType
    """

    type: CloseType = Field(default="close")
