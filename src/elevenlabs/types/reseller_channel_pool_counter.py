from __future__ import annotations
from typing import List
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel
from .usage_channel import UsageChannel


class ResellerChannelPoolCounter(BaseModel):
    """ResellerChannelPoolCounter

    :param channels: channels
    :type channels: List[UsageChannel]
    :param units_used: Minutes, or messages for chat.
    :type units_used: float
    """

    channels: List[UsageChannel]
    units_used: float = Field(description="Minutes, or messages for chat.")
