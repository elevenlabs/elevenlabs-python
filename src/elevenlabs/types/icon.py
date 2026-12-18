from __future__ import annotations
import typing
from typing import List
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Union
from .utils.base_model import BaseModel

IconTheme = typing.Union[typing.Literal["light", "dark"], typing.Any]


class Icon(BaseModel):
    """An optionally-sized icon for display in a user interface (2025-11-25+).

    :param src: src
    :type src: str
    :param mime_type: mime_type, defaults to None
    :type mime_type: str, optional
    :param sizes: sizes, defaults to None
    :type sizes: List[str], optional
    :param theme: theme, defaults to None
    :type theme: IconTheme, optional
    """

    src: str
    mime_type: Optional[str] = Field(
        validation_alias="mimeType", serialization_alias="mimeType", default=None
    )
    sizes: Optional[List[str]] = Field(default=None)
    theme: Optional[IconTheme] = Field(default=None)
