from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Union
from .utils.base_model import BaseModel
from .campaign_conversation_type import CampaignConversationType


class BatchCallingCampaignInformation(BaseModel):
    """BatchCallingCampaignInformation

    :param campaign_id: campaign_id
    :type campaign_id: str
    :param campaign_lead_id: campaign_lead_id
    :type campaign_lead_id: str
    :param cold_attempt: cold_attempt, defaults to None
    :type cold_attempt: int, optional
    :param conversation_type: conversation_type, defaults to None
    :type conversation_type: CampaignConversationType, optional
    """

    campaign_id: str
    campaign_lead_id: str
    cold_attempt: Optional[int] = Field(default=None)
    conversation_type: Optional[CampaignConversationType] = Field(default=None)
