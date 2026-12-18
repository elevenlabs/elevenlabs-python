from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Union
from .utils.base_model import BaseModel
from .recipient_delivery_counts import RecipientDeliveryCounts


class CampaignSummaryCounts(BaseModel):
    """CampaignSummaryCounts

    :param leads: leads
    :type leads: int
    :param terminal_leads: Leads that won't be called again.
    :type terminal_leads: int
    :param open_attention: Attention items not yet resolved.
    :type open_attention: int
    :param delivery: How many messages reached each stage; set when getting one message campaign., defaults to None
    :type delivery: RecipientDeliveryCounts, optional
    """

    leads: int
    terminal_leads: int = Field(description="Leads that won't be called again.")
    open_attention: int = Field(description="Attention items not yet resolved.")
    delivery: Optional[RecipientDeliveryCounts] = Field(
        default=None,
        description="How many messages reached each stage; set when getting one message campaign.",
    )
