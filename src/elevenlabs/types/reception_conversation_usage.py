from __future__ import annotations
from typing import List
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Union
from .utils.base_model import BaseModel
from .reseller_channel_usage import ResellerChannelUsage
from .reseller_llm_token_usage import ResellerLlmTokenUsage
from .reception_usage_state import ReceptionUsageState


class ReceptionConversationUsage(BaseModel):
    """The conversation's usage, in the same shape as the usage API.

    :param channels: channels
    :type channels: List[ResellerChannelUsage]
    :param llm_tokens: llm_tokens
    :type llm_tokens: List[ResellerLlmTokenUsage]
    :param state: Where the usage stood against the plan's allowance; null when the conversation drew nothing or ended before this was recorded.
    :type state: ReceptionUsageState
    """

    channels: List[ResellerChannelUsage]
    llm_tokens: List[ResellerLlmTokenUsage]
    state: Optional[ReceptionUsageState] = Field(
        description="Where the usage stood against the plan's allowance; null when the conversation drew nothing or ended before this was recorded."
    )
