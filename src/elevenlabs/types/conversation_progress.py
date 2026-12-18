from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Dict
from .utils.base_model import BaseModel


class ConversationProgress(BaseModel):
    """ConversationProgress

    :param scheduled: Calls due to be placed that haven't started.
    :type scheduled: int
    :param scheduled_by_type: Scheduled calls by call type. Missing keys mean none.
    :type scheduled_by_type: Dict[str, int]
    :param awaiting_permission: WhatsApp calls waiting on the contact to grant call permission.
    :type awaiting_permission: int
    :param in_progress: Calls under way.
    :type in_progress: int
    :param awaiting_analysis: Ended calls whose analysis the campaign is waiting on.
    :type awaiting_analysis: int
    """

    scheduled: int = Field(description="Calls due to be placed that haven't started.")
    scheduled_by_type: Dict[str, int] = Field(
        description="Scheduled calls by call type. Missing keys mean none."
    )
    awaiting_permission: int = Field(
        description="WhatsApp calls waiting on the contact to grant call permission."
    )
    in_progress: int = Field(description="Calls under way.")
    awaiting_analysis: int = Field(
        description="Ended calls whose analysis the campaign is waiting on."
    )
