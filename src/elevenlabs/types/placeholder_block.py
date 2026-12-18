from __future__ import annotations
import typing
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel

PlaceholderBlockType = typing.Union[typing.Literal["placeholder"], typing.Any]


class PlaceholderBlock(BaseModel):
    """PlaceholderBlock

    :param type: type, defaults to None
    :type type: PlaceholderBlockType, optional
    :param key: key
    :type key: str
    """

    type: Optional[PlaceholderBlockType] = Field(default=None)
    key: str
