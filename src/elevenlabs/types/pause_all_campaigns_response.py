from __future__ import annotations
from typing import List
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel


class PauseAllCampaignsResponse(BaseModel):
    """PauseAllCampaignsResponse

    :param paused_campaign_ids: paused_campaign_ids
    :type paused_campaign_ids: List[str]
    """

    paused_campaign_ids: List[str]
