from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel
from .follow_up_request_counts import FollowUpRequestCounts


class CampaignFollowUpRequestsResponse(BaseModel):
    """CampaignFollowUpRequestsResponse

    :param callbacks: callbacks
    :type callbacks: FollowUpRequestCounts
    :param redirects: redirects
    :type redirects: FollowUpRequestCounts
    """

    callbacks: FollowUpRequestCounts
    redirects: FollowUpRequestCounts
