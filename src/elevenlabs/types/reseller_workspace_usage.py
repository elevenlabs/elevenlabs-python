from __future__ import annotations
from typing import List
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Union
from typing import Dict
from .utils.base_model import BaseModel
from .reseller_channel_usage import ResellerChannelUsage
from .reseller_llm_token_usage import ResellerLlmTokenUsage
from .reseller_receptionist_usage import ResellerReceptionistUsage


class ResellerWorkspaceUsage(BaseModel):
    """ResellerWorkspaceUsage

    :param channels: channels
    :type channels: List[ResellerChannelUsage]
    :param llm_tokens: llm_tokens
    :type llm_tokens: List[ResellerLlmTokenUsage]
    :param workspace_id: workspace_id
    :type workspace_id: str
    :param business_name: business_name
    :type business_name: str
    :param metadata: Your own key-value pairs for the workspace., defaults to None
    :type metadata: Dict[str, str], optional
    :param phone_numbers: Numbers assigned to the business's receptionists now.
    :type phone_numbers: List[str]
    :param receptionists: The business's totals split by receptionist.
    :type receptionists: List[ResellerReceptionistUsage]
    """

    channels: List[ResellerChannelUsage]
    llm_tokens: List[ResellerLlmTokenUsage]
    workspace_id: str
    business_name: str
    metadata: Optional[Dict[str, str]] = Field(
        default=None, description="Your own key-value pairs for the workspace."
    )
    phone_numbers: List[str] = Field(
        description="Numbers assigned to the business's receptionists now."
    )
    receptionists: List[ResellerReceptionistUsage] = Field(
        description="The business's totals split by receptionist."
    )
