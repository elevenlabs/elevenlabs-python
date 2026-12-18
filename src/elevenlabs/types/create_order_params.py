from __future__ import annotations
import typing
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel

CreateOrderParamsSmbToolType = typing.Union[typing.Literal["create_order"], typing.Any]


class CreateOrderParams(BaseModel):
    """CreateOrderParams

    :param smb_tool_type: smb_tool_type, defaults to None
    :type smb_tool_type: CreateOrderParamsSmbToolType, optional
    """

    smb_tool_type: Optional[CreateOrderParamsSmbToolType] = Field(default=None)
