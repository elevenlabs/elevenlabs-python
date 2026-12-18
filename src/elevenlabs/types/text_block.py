from __future__ import annotations
import typing
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel

TextBlockType = typing.Union[typing.Literal["text"], typing.Any]


class TextBlock(BaseModel):
    """TextBlock

    :param type: type, defaults to None
    :type type: TextBlockType, optional
    :param value: value
    :type value: str
    """

    type: Optional[TextBlockType] = Field(default=None)
    value: str
