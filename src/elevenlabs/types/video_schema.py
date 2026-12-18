from __future__ import annotations
import typing
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Union
from .utils.base_model import BaseModel

VideoSchemaType = typing.Union[typing.Literal["video"], typing.Any]


class VideoSchema(BaseModel):
    """VideoSchema

    :param title: title, defaults to None
    :type title: str, optional
    :param description: description, defaults to None
    :type description: str, optional
    :param type: type, defaults to None
    :type type: VideoSchemaType, optional
    """

    title: Optional[str] = Field(default=None)
    description: Optional[str] = Field(default=None)
    type: Optional[VideoSchemaType] = Field(default=None)
