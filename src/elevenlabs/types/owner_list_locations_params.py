from __future__ import annotations
import typing
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel

OwnerListLocationsParamsSmbToolType = typing.Union[
    typing.Literal["owner_list_locations"], typing.Any
]


class OwnerListLocationsParams(BaseModel):
    """Every location, inactive ones included, with every owner-editable field.

    :param smb_tool_type: smb_tool_type, defaults to None
    :type smb_tool_type: OwnerListLocationsParamsSmbToolType, optional
    """

    smb_tool_type: Optional[OwnerListLocationsParamsSmbToolType] = Field(default=None)
