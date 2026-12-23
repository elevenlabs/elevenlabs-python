from __future__ import annotations
from typing import List
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Union
from .utils.base_model import BaseModel
from .reseller_workspace_summary import ResellerWorkspaceSummary


class ResellerWorkspacesResponse(BaseModel):
    """ResellerWorkspacesResponse

    :param workspaces: workspaces
    :type workspaces: List[ResellerWorkspaceSummary]
    :param total: Workspaces matching the search, across every page.
    :type total: int
    :param next_cursor: next_cursor, defaults to None
    :type next_cursor: str, optional
    :param has_more: has_more, defaults to None
    :type has_more: bool, optional
    """

    workspaces: List[ResellerWorkspaceSummary]
    total: int = Field(description="Workspaces matching the search, across every page.")
    next_cursor: Optional[str] = Field(default=None)
    has_more: Optional[bool] = Field(default=None)
