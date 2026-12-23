from __future__ import annotations
from typing import List
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Union
from .utils.base_model import BaseModel
from .reseller_channel_pool_allowance import ResellerChannelPoolAllowance


class ResellerPeriodTier(BaseModel):
    """ResellerPeriodTier

    :param tier_id: tier_id
    :type tier_id: str
    :param tier_name: tier_name
    :type tier_name: str
    :param credits: Credits the shared pool granted, rollover included; null on a per-channel tier.
    :type credits: float
    :param channel_pools: Allowances per channel; empty on a shared-pool tier.
    :type channel_pools: List[ResellerChannelPoolAllowance]
    """

    tier_id: str
    tier_name: str
    credits: Optional[float] = Field(
        description="Credits the shared pool granted, rollover included; null on a per-channel tier."
    )
    channel_pools: List[ResellerChannelPoolAllowance] = Field(
        description="Allowances per channel; empty on a shared-pool tier."
    )
