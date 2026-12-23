from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel
from .usage_channel import UsageChannel


class ResellerChannelUsage(BaseModel):
    """ResellerChannelUsage

    :param channel: channel
    :type channel: UsageChannel
    :param quantity: Minutes, or messages for chat_message.
    :type quantity: float
    """

    channel: UsageChannel
    quantity: float = Field(description="Minutes, or messages for chat_message.")
