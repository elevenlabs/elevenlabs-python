from __future__ import annotations
import typing
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Union
from .utils.base_model import BaseModel

BooleanSchemaType = typing.Union[typing.Literal["boolean"], typing.Any]


class BooleanSchema(BaseModel):
    """BooleanSchema

    :param title: title, defaults to None
    :type title: str, optional
    :param description: description, defaults to None
    :type description: str, optional
    :param type: type, defaults to None
    :type type: BooleanSchemaType, optional
    """

    title: Optional[str] = Field(default=None)
    description: Optional[str] = Field(default=None)
    type: Optional[BooleanSchemaType] = Field(default=None)
