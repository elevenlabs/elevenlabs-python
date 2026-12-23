from __future__ import annotations
import typing
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel

MarkActivityReadParamsSmbToolType = typing.Union[
    typing.Literal["mark_activity_read"], typing.Any
]


class MarkActivityReadParams(BaseModel):
    """MarkActivityReadParams

    :param smb_tool_type: smb_tool_type, defaults to None
    :type smb_tool_type: MarkActivityReadParamsSmbToolType, optional
    """

    smb_tool_type: Optional[MarkActivityReadParamsSmbToolType] = Field(default=None)
