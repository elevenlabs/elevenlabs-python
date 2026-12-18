from __future__ import annotations
import typing
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Union
from .utils.base_model import BaseModel

TextOutputItemType = typing.Union[typing.Literal["text"], typing.Any]

TextOutputItemRole = typing.Union[typing.Literal["agent"], typing.Any]


class TextOutputItem(BaseModel):
    """TextOutputItem

    :param type: type, defaults to None
    :type type: TextOutputItemType, optional
    :param role: role
    :type role: TextOutputItemRole
    :param id: id, defaults to None
    :type id: str, optional
    :param text: text
    :type text: str
    :param created_at_unix_ms: created_at_unix_ms, defaults to None
    :type created_at_unix_ms: int, optional
    """

    type: Optional[TextOutputItemType] = Field(default=None)
    role: TextOutputItemRole = Field(default="agent")
    id: Optional[str] = Field(default=None)
    text: str
    created_at_unix_ms: Optional[int] = Field(default=None)
