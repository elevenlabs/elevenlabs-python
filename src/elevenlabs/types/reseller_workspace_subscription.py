from __future__ import annotations
import typing
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Union
from .utils.base_model import BaseModel

ResellerWorkspaceSubscriptionBillingPeriod = typing.Union[
    typing.Literal["monthly_period", "annual_period"], typing.Any
]


class ResellerWorkspaceSubscription(BaseModel):
    """A reseller-managed paid subscription, as the reseller can act on it. Present only for a workspace the reseller actually sells to: untiered and trial workspaces have no subscription to change or end, and are assigned to instead.

    :param tier_id: tier_id
    :type tier_id: str
    :param subscription_price_usd: Price frozen at grant for the current billing cadence, not the live catalog price., defaults to None
    :type subscription_price_usd: float, optional
    :param billing_period: Cadence being billed. None only for a subscription mid-provisioning.
    :type billing_period: ResellerWorkspaceSubscriptionBillingPeriod
    :param billing_period_end_unix: When the current period ends, and so when a deferred change lands.
    :type billing_period_end_unix: int
    :param cancel_at_unix: When the subscription ends. Set means a pending unassignment the reseller can still undo., defaults to None
    :type cancel_at_unix: int, optional
    :param pending_downgrade_tier: Tier this workspace drops to at the period boundary, if a downgrade is already scheduled., defaults to None
    :type pending_downgrade_tier: str, optional
    :param pending_downgrade_at_unix: When that scheduled downgrade takes effect., defaults to None
    :type pending_downgrade_at_unix: int, optional
    """

    tier_id: str
    subscription_price_usd: Optional[float] = Field(
        default=None,
        description="Price frozen at grant for the current billing cadence, not the live catalog price.",
    )
    billing_period: Optional[ResellerWorkspaceSubscriptionBillingPeriod] = Field(
        description="Cadence being billed. None only for a subscription mid-provisioning."
    )
    billing_period_end_unix: int = Field(
        description="When the current period ends, and so when a deferred change lands."
    )
    cancel_at_unix: Optional[int] = Field(
        default=None,
        description="When the subscription ends. Set means a pending unassignment the reseller can still undo.",
    )
    pending_downgrade_tier: Optional[str] = Field(
        default=None,
        description="Tier this workspace drops to at the period boundary, if a downgrade is already scheduled.",
    )
    pending_downgrade_at_unix: Optional[int] = Field(
        default=None, description="When that scheduled downgrade takes effect."
    )
