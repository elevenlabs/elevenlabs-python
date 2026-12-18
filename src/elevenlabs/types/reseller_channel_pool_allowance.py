from __future__ import annotations
from typing import List
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel
from .usage_channel import UsageChannel


class ResellerChannelPoolAllowance(BaseModel):
    """ResellerChannelPoolAllowance

    :param channels: channels
    :type channels: List[UsageChannel]
    :param included_units: Minutes, or messages for chat.
    :type included_units: float
    """

    channels: List[UsageChannel]
    included_units: float = Field(description="Minutes, or messages for chat.")
