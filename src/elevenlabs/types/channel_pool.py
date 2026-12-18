from __future__ import annotations
from typing import List
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Union
from .utils.base_model import BaseModel
from .usage_channel import UsageChannel


class ChannelPool(BaseModel):
    """An allowance; each of its channels draws one unit per minute or message.

    :param channels: channels
    :type channels: List[UsageChannel]
    :param included_units: Minutes for voice pools, messages for chat.
    :type included_units: float
    :param overage_price_per_unit_usd: Shown per minute or message past the allowance; never billed by us. Null for a hard cap., defaults to None
    :type overage_price_per_unit_usd: float, optional
    """

    channels: List[UsageChannel]
    included_units: float = Field(
        description="Minutes for voice pools, messages for chat."
    )
    overage_price_per_unit_usd: Optional[float] = Field(
        default=None,
        description="Shown per minute or message past the allowance; never billed by us. Null for a hard cap.",
    )
