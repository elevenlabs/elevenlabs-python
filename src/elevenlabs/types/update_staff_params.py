from __future__ import annotations
import typing
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel

UpdateStaffParamsSmbToolType = typing.Union[typing.Literal["update_staff"], typing.Any]


class UpdateStaffParams(BaseModel):
    """Update an existing staff member's information.

    :param smb_tool_type: smb_tool_type, defaults to None
    :type smb_tool_type: UpdateStaffParamsSmbToolType, optional
    :param per_resource_timezones: Whether to offer an operating_hours timezone, set from the workspace's enable_per_resource_timezones. While that is off every staff member uses the workspace timezone, so the key is not offered., defaults to None
    :type per_resource_timezones: bool, optional
    """

    smb_tool_type: Optional[UpdateStaffParamsSmbToolType] = Field(default=None)
    per_resource_timezones: Optional[bool] = Field(
        default=None,
        description="Whether to offer an operating_hours timezone, set from the workspace's enable_per_resource_timezones. While that is off every staff member uses the workspace timezone, so the key is not offered.",
    )
