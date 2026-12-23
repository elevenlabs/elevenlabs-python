from __future__ import annotations
import typing
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel

CancelOrderParamsSmbToolType = typing.Union[typing.Literal["cancel_order"], typing.Any]


class CancelOrderParams(BaseModel):
    """CancelOrderParams

    :param smb_tool_type: smb_tool_type, defaults to None
    :type smb_tool_type: CancelOrderParamsSmbToolType, optional
    """

    smb_tool_type: Optional[CancelOrderParamsSmbToolType] = Field(default=None)
