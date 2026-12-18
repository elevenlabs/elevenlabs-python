from __future__ import annotations
from typing import List
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel


class StopAllCampaignsResponse(BaseModel):
    """StopAllCampaignsResponse

    :param stopped_campaign_ids: stopped_campaign_ids
    :type stopped_campaign_ids: List[str]
    :param stopping_campaign_ids: Campaigns whose calls already placed are still finishing.
    :type stopping_campaign_ids: List[str]
    """

    stopped_campaign_ids: List[str]
    stopping_campaign_ids: List[str] = Field(
        description="Campaigns whose calls already placed are still finishing."
    )
