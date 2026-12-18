from __future__ import annotations
import typing
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel

InitType = typing.Union[typing.Literal["init"], typing.Any]


class Init(BaseModel):
    """Init

    :param type: type
    :type type: InitType
    :param conversation_id: conversation_id
    :type conversation_id: str
    """

    type: InitType = Field(default="init")
    conversation_id: str
