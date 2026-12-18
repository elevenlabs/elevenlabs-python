from __future__ import annotations
from typing import List
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Union
from .utils.base_model import BaseModel
from .lead_view import LeadView


class CampaignLeadsResponse(BaseModel):
    """CampaignLeadsResponse

    :param leads: leads
    :type leads: List[LeadView]
    :param next_cursor: next_cursor
    :type next_cursor: str
    :param has_more: has_more
    :type has_more: bool
    """

    leads: List[LeadView]
    next_cursor: Optional[str]
    has_more: bool
