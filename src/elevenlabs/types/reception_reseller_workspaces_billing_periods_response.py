from __future__ import annotations
from typing import List
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Union
from .utils.base_model import BaseModel
from .reception_reseller_workspace_billing_periods import (
    ReceptionResellerWorkspaceBillingPeriods,
)


class ReceptionResellerWorkspacesBillingPeriodsResponse(BaseModel):
    """ReceptionResellerWorkspacesBillingPeriodsResponse

    :param workspaces: workspaces
    :type workspaces: List[ReceptionResellerWorkspaceBillingPeriods]
    :param next_cursor: next_cursor, defaults to None
    :type next_cursor: str, optional
    :param has_more: has_more, defaults to None
    :type has_more: bool, optional
    """

    workspaces: List[ReceptionResellerWorkspaceBillingPeriods]
    next_cursor: Optional[str] = Field(default=None)
    has_more: Optional[bool] = Field(default=None)
