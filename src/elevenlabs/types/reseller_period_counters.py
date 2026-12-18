from __future__ import annotations
from typing import List
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Union
from .utils.base_model import BaseModel
from .reseller_channel_pool_counter import ResellerChannelPoolCounter


class ResellerPeriodCounters(BaseModel):
    """ResellerPeriodCounters

    :param credits_used: Null on a per-channel tier.
    :type credits_used: float
    :param overage_credits: Credits past the allowance billed as overage; null on a per-channel tier.
    :type overage_credits: float
    :param channel_pools: channel_pools
    :type channel_pools: List[ResellerChannelPoolCounter]
    """

    credits_used: Optional[float] = Field(description="Null on a per-channel tier.")
    overage_credits: Optional[float] = Field(
        description="Credits past the allowance billed as overage; null on a per-channel tier."
    )
    channel_pools: List[ResellerChannelPoolCounter]
