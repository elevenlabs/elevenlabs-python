from __future__ import annotations
import typing
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel

TextContentPartType = typing.Union[typing.Literal["text"], typing.Any]


class TextContentPart(BaseModel):
    """TextContentPart

    :param type: type
    :type type: TextContentPartType
    :param text: text
    :type text: str
    """

    type: TextContentPartType = Field(default="text")
    text: str
