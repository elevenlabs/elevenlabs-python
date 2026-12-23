from __future__ import annotations
import typing
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel

ProvisionResellerWorkspaceSubscriptionBillingPeriod = typing.Union[
    typing.Literal["monthly_period", "annual_period"], typing.Any
]


class ProvisionResellerWorkspaceSubscription(BaseModel):
    """ProvisionResellerWorkspaceSubscription

    :param tier_id: tier_id
    :type tier_id: str
    :param billing_period: billing_period, defaults to None
    :type billing_period: ProvisionResellerWorkspaceSubscriptionBillingPeriod, optional
    """

    tier_id: str
    billing_period: Optional[ProvisionResellerWorkspaceSubscriptionBillingPeriod] = (
        Field(default=None)
    )
