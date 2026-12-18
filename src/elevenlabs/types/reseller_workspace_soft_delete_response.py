from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel


class ResellerWorkspaceSoftDeleteResponse(BaseModel):
    """ResellerWorkspaceSoftDeleteResponse

    :param workspace_id: workspace_id
    :type workspace_id: str
    :param is_deleted: Always true: the workspace no longer appears in the reseller's workspace list.
    :type is_deleted: bool
    """

    workspace_id: str
    is_deleted: bool = Field(
        description="Always true: the workspace no longer appears in the reseller's workspace list."
    )
