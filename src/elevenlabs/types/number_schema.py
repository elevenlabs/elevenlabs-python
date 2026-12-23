from __future__ import annotations
import typing
from typing import List
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Union
from .utils.base_model import BaseModel

NumberSchemaType = typing.Union[typing.Literal["number"], typing.Any]


class NumberSchema(BaseModel):
    """NumberSchema

    :param title: title, defaults to None
    :type title: str, optional
    :param description: description, defaults to None
    :type description: str, optional
    :param type: type, defaults to None
    :type type: NumberSchemaType, optional
    :param enum: enum, defaults to None
    :type enum: List[float], optional
    """

    title: Optional[str] = Field(default=None)
    description: Optional[str] = Field(default=None)
    type: Optional[NumberSchemaType] = Field(default=None)
    enum: Optional[List[float]] = Field(default=None)
