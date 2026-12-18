from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Union
from .utils.base_model import BaseModel
from .campaign_response import CampaignResponse


class AddLeadsResponse(BaseModel):
    """AddLeadsResponse

    :param campaign: campaign
    :type campaign: CampaignResponse
    :param added: Recipients the campaign didn't have yet.
    :type added: int
    """

    campaign: CampaignResponse
    added: int = Field(description="Recipients the campaign didn't have yet.")
