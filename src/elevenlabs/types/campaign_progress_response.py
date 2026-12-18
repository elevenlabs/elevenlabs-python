from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Union
from .utils.base_model import BaseModel
from .leads_progress import LeadsProgress
from .conversation_progress import ConversationProgress


class CampaignProgressResponse(BaseModel):
    """CampaignProgressResponse

    :param leads: leads
    :type leads: LeadsProgress
    :param conversations: conversations
    :type conversations: ConversationProgress
    :param next_call_time_unix: When the next call is due; unset when none is scheduled.
    :type next_call_time_unix: int
    """

    leads: LeadsProgress
    conversations: ConversationProgress
    next_call_time_unix: Optional[int] = Field(
        description="When the next call is due; unset when none is scheduled."
    )
