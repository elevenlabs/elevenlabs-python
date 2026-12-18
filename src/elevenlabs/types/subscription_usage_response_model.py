from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Union
from .utils.base_model import BaseModel


class SubscriptionUsageResponseModel(BaseModel):
    """SubscriptionUsageResponseModel

    :param rollover_credits_quota: The rollover credits quota.
    :type rollover_credits_quota: int
    :param subscription_cycle_credits_quota: The subscription cycle credits quota.
    :type subscription_cycle_credits_quota: int
    :param manually_gifted_credits_quota: The manually gifted credits quota.
    :type manually_gifted_credits_quota: int
    :param payg_credits_quota: The payg credits quota., defaults to None
    :type payg_credits_quota: int, optional
    :param rollover_credits_used: The rollover credits used.
    :type rollover_credits_used: int
    :param subscription_cycle_credits_used: The subscription cycle credits used.
    :type subscription_cycle_credits_used: int
    :param manually_gifted_credits_used: The manually gifted credits used.
    :type manually_gifted_credits_used: int
    :param payg_credits_used: The payg credits used., defaults to None
    :type payg_credits_used: int, optional
    :param paid_usage_based_credits_used: The paid usage based credits used.
    :type paid_usage_based_credits_used: int
    :param actual_reported_credits: The actual reported credits.
    :type actual_reported_credits: int
    """

    rollover_credits_quota: int = Field(description="The rollover credits quota.")
    subscription_cycle_credits_quota: int = Field(
        description="The subscription cycle credits quota."
    )
    manually_gifted_credits_quota: int = Field(
        description="The manually gifted credits quota."
    )
    payg_credits_quota: Optional[int] = Field(
        default=None, description="The payg credits quota."
    )
    rollover_credits_used: int = Field(description="The rollover credits used.")
    subscription_cycle_credits_used: int = Field(
        description="The subscription cycle credits used."
    )
    manually_gifted_credits_used: int = Field(
        description="The manually gifted credits used."
    )
    payg_credits_used: Optional[int] = Field(
        default=None, description="The payg credits used."
    )
    paid_usage_based_credits_used: int = Field(
        description="The paid usage based credits used."
    )
    actual_reported_credits: int = Field(description="The actual reported credits.")
