from __future__ import annotations
import typing
from typing import List
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Union
from .utils.base_model import BaseModel

StringSchemaType = typing.Union[typing.Literal["string"], typing.Any]


class StringSchema(BaseModel):
    """StringSchema

    :param title: title, defaults to None
    :type title: str, optional
    :param description: description, defaults to None
    :type description: str, optional
    :param type: type, defaults to None
    :type type: StringSchemaType, optional
    :param enum: enum, defaults to None
    :type enum: List[str], optional
    """

    title: Optional[str] = Field(default=None)
    description: Optional[str] = Field(default=None)
    type: Optional[StringSchemaType] = Field(default=None)
    enum: Optional[List[str]] = Field(default=None)
