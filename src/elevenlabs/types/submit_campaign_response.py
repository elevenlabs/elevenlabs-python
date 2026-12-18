from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Union
from .utils.base_model import BaseModel
from .campaign_response import CampaignResponse


class SubmitCampaignResponse(BaseModel):
    """SubmitCampaignResponse

    :param campaign: campaign
    :type campaign: CampaignResponse
    :param created: False when the request repeated an earlier one and returned its campaign.
    :type created: bool
    :param within_calling_window: Whether calling starts right away rather than at the next calling window.
    :type within_calling_window: bool
    """

    campaign: CampaignResponse
    created: bool = Field(
        description="False when the request repeated an earlier one and returned its campaign."
    )
    within_calling_window: bool = Field(
        description="Whether calling starts right away rather than at the next calling window."
    )
