from __future__ import annotations
import typing
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel

ListTransferRulesParamsSmbToolType = typing.Union[
    typing.Literal["list_transfer_rules"], typing.Any
]


class ListTransferRulesParams(BaseModel):
    """ListTransferRulesParams

    :param smb_tool_type: smb_tool_type, defaults to None
    :type smb_tool_type: ListTransferRulesParamsSmbToolType, optional
    """

    smb_tool_type: Optional[ListTransferRulesParamsSmbToolType] = Field(default=None)
