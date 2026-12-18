from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Dict
from .utils.base_model import BaseModel


class FollowUpRequestCounts(BaseModel):
    """FollowUpRequestCounts

    :param requested: How many times contacts asked.
    :type requested: int
    :param requested_by_disposition: Requests by what the campaign did about them; adds up to `requested`. Missing keys mean none.
    :type requested_by_disposition: Dict[str, int]
    :param distinct_leads: Leads that asked at least once.
    :type distinct_leads: int
    """

    requested: int = Field(description="How many times contacts asked.")
    requested_by_disposition: Dict[str, int] = Field(
        description="Requests by what the campaign did about them; adds up to `requested`. Missing keys mean none."
    )
    distinct_leads: int = Field(description="Leads that asked at least once.")
