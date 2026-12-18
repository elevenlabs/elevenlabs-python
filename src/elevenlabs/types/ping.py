from __future__ import annotations
import typing
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel

PingType = typing.Union[typing.Literal["ping"], typing.Any]


class Ping(BaseModel):
    """Ping

    :param type: type
    :type type: PingType
    """

    type: PingType = Field(default="ping")
