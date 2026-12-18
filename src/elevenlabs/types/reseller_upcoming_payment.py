from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Union
from .utils.base_model import BaseModel
from .reseller_workspace_subscription import ResellerWorkspaceSubscription


class ResellerUpcomingPayment(BaseModel):
    """A workspace's next renewal, estimated before its invoice is created.

    :param workspace_id: workspace_id
    :type workspace_id: str
    :param workspace_name: workspace_name
    :type workspace_name: str
    :param subscription: A reseller-managed paid subscription, as the reseller can act on it. Present only for a workspace the reseller actually sells to: untiered and trial workspaces have no subscription to change or end, and are assigned to instead.
    :type subscription: ResellerWorkspaceSubscription
    :param plan_usd: The plan the renewal charges upfront: the pending downgrade's tier when there is one.
    :type plan_usd: float
    :param overage_so_far_usd: This period's usage beyond its included minutes so far, charged at the renewal and still growing.
    :type overage_so_far_usd: float
    """

    workspace_id: str
    workspace_name: str
    subscription: ResellerWorkspaceSubscription = Field(
        description="A reseller-managed paid subscription, as the reseller can act on it. Present only for a workspace the reseller actually sells to: untiered and trial workspaces have no subscription to change or end, and are assigned to instead."
    )
    plan_usd: float = Field(
        description="The plan the renewal charges upfront: the pending downgrade's tier when there is one."
    )
    overage_so_far_usd: float = Field(
        description="This period's usage beyond its included minutes so far, charged at the renewal and still growing."
    )
