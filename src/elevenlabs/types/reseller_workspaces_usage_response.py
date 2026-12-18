from __future__ import annotations
from typing import List
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Union
from .utils.base_model import BaseModel
from .reseller_workspace_usage import ResellerWorkspaceUsage


class ResellerWorkspacesUsageResponse(BaseModel):
    """ResellerWorkspacesUsageResponse

    :param start_unix: start_unix
    :type start_unix: int
    :param end_unix: end_unix
    :type end_unix: int
    :param workspaces: workspaces
    :type workspaces: List[ResellerWorkspaceUsage]
    :param next_cursor: next_cursor, defaults to None
    :type next_cursor: str, optional
    :param has_more: has_more, defaults to None
    :type has_more: bool, optional
    """

    start_unix: int
    end_unix: int
    workspaces: List[ResellerWorkspaceUsage]
    next_cursor: Optional[str] = Field(default=None)
    has_more: Optional[bool] = Field(default=None)
