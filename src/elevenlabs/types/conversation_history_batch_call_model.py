from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Union
from .utils.base_model import BaseModel
from .batch_calling_campaign_information import BatchCallingCampaignInformation


class ConversationHistoryBatchCallModel(BaseModel):
    """ConversationHistoryBatchCallModel

    :param batch_call_id: batch_call_id
    :type batch_call_id: str
    :param batch_call_recipient_id: batch_call_recipient_id
    :type batch_call_recipient_id: str
    :param campaign: campaign, defaults to None
    :type campaign: BatchCallingCampaignInformation, optional
    """

    batch_call_id: str
    batch_call_recipient_id: str
    campaign: Optional[BatchCallingCampaignInformation] = Field(default=None)
