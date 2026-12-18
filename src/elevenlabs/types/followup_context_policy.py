from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel


class FollowupContextPolicy(BaseModel):
    """Which `campaign__` dynamic variables follow-up calls get.

    :param call_type: Pass the call type as `campaign__call_type`., defaults to None
    :type call_type: bool, optional
    :param previous_conversation_id: Pass the last conversation's ID as `campaign__previous_conversation_id`., defaults to None
    :type previous_conversation_id: bool, optional
    :param previous_summary: Pass the last conversation's summary as `campaign__previous_summary`., defaults to None
    :type previous_summary: bool, optional
    :param previous_transcript: Pass the last conversation's transcript as `campaign__previous_transcript`., defaults to None
    :type previous_transcript: bool, optional
    """

    call_type: Optional[bool] = Field(
        default=None, description="Pass the call type as `campaign__call_type`."
    )
    previous_conversation_id: Optional[bool] = Field(
        default=None,
        description="Pass the last conversation's ID as `campaign__previous_conversation_id`.",
    )
    previous_summary: Optional[bool] = Field(
        default=None,
        description="Pass the last conversation's summary as `campaign__previous_summary`.",
    )
    previous_transcript: Optional[bool] = Field(
        default=None,
        description="Pass the last conversation's transcript as `campaign__previous_transcript`.",
    )
