from __future__ import annotations
import typing
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel

UpdateAssetParamsSmbToolType = typing.Union[typing.Literal["update_asset"], typing.Any]


class UpdateAssetParams(BaseModel):
    """UpdateAssetParams

    :param smb_tool_type: smb_tool_type, defaults to None
    :type smb_tool_type: UpdateAssetParamsSmbToolType, optional
    :param per_resource_timezones: Whether to offer an operating_hours timezone, set from the workspace's enable_per_resource_timezones., defaults to None
    :type per_resource_timezones: bool, optional
    """

    smb_tool_type: Optional[UpdateAssetParamsSmbToolType] = Field(default=None)
    per_resource_timezones: Optional[bool] = Field(
        default=None,
        description="Whether to offer an operating_hours timezone, set from the workspace's enable_per_resource_timezones.",
    )
