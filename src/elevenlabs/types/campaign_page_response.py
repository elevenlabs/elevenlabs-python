from __future__ import annotations
from typing import List
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Union
from .utils.base_model import BaseModel
from .campaign_response import CampaignResponse


class CampaignPageResponse(BaseModel):
    """CampaignPageResponse

    :param campaigns: campaigns
    :type campaigns: List[CampaignResponse]
    :param next_cursor: next_cursor
    :type next_cursor: str
    :param has_more: has_more
    :type has_more: bool
    """

    campaigns: List[CampaignResponse]
    next_cursor: Optional[str]
    has_more: bool
