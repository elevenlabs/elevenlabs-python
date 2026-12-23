from __future__ import annotations
from typing import List
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Union
from .utils.base_model import BaseModel
from .reseller_channel_usage import ResellerChannelUsage
from .reseller_llm_token_usage import ResellerLlmTokenUsage


class ResellerReceptionistUsage(BaseModel):
    """ResellerReceptionistUsage

    :param channels: channels
    :type channels: List[ResellerChannelUsage]
    :param llm_tokens: llm_tokens
    :type llm_tokens: List[ResellerLlmTokenUsage]
    :param agent_id: The receptionist; null for usage recorded before receptionists were stored.
    :type agent_id: str
    """

    channels: List[ResellerChannelUsage]
    llm_tokens: List[ResellerLlmTokenUsage]
    agent_id: Optional[str] = Field(
        description="The receptionist; null for usage recorded before receptionists were stored."
    )
