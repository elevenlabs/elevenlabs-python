from __future__ import annotations
import typing
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel

GetClientOrdersParamsSmbToolType = typing.Union[
    typing.Literal["get_client_orders"], typing.Any
]


class GetClientOrdersParams(BaseModel):
    """GetClientOrdersParams

    :param smb_tool_type: smb_tool_type, defaults to None
    :type smb_tool_type: GetClientOrdersParamsSmbToolType, optional
    :param include_cancelled: include_cancelled, defaults to None
    :type include_cancelled: bool, optional
    """

    smb_tool_type: Optional[GetClientOrdersParamsSmbToolType] = Field(default=None)
    include_cancelled: Optional[bool] = Field(default=None)
