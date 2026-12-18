from __future__ import annotations
from typing import List
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Union
from .utils.base_model import BaseModel
from .asset_response import AssetResponse


class AssetListResponse(BaseModel):
    """One page of the workspace's assets, most recently created first.

    :param assets: List of Asset objects.
    :type assets: List[AssetResponse]
    :param next_cursor: Pass as `cursor` to fetch the next page. `null` if there are no more results.
    :type next_cursor: str
    :param has_more: Whether there are more results to fetch., defaults to None
    :type has_more: bool, optional
    """

    assets: List[AssetResponse] = Field(description="List of Asset objects.")
    next_cursor: Optional[str] = Field(
        description="Pass as `cursor` to fetch the next page. `null` if there are no more results."
    )
    has_more: Optional[bool] = Field(
        default=None, description="Whether there are more results to fetch."
    )
