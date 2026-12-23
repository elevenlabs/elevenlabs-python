from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel


class SuppressLeadResponse(BaseModel):
    """SuppressLeadResponse

    :param campaign_id: campaign_id
    :type campaign_id: str
    :param lead_id: lead_id
    :type lead_id: str
    :param has_calls_in_flight: Whether a call already handed off for dialing may still go through.
    :type has_calls_in_flight: bool
    """

    campaign_id: str
    lead_id: str
    has_calls_in_flight: bool = Field(
        description="Whether a call already handed off for dialing may still go through."
    )
