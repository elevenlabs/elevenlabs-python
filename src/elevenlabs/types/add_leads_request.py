from __future__ import annotations
from typing import List
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Union
from .utils.base_model import BaseModel
from .submit_campaign_recipient import SubmitCampaignRecipient


class AddLeadsRequest(BaseModel):
    """AddLeadsRequest

    :param recipients: Who to add. A recipient whose `id` the campaign already has is skipped, so retrying a request with ids is safe. Recipients without an `id` are always added.
    :type recipients: List[SubmitCampaignRecipient]
    """

    recipients: List[SubmitCampaignRecipient] = Field(
        description="Who to add. A recipient whose `id` the campaign already has is skipped, so retrying a request with ids is safe. Recipients without an `id` are always added."
    )
