from __future__ import annotations
import typing
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel

PongType = typing.Union[typing.Literal["pong"], typing.Any]


class Pong(BaseModel):
    """Pong

    :param type: type
    :type type: PongType
    """

    type: PongType = Field(default="pong")
