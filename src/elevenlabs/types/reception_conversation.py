from __future__ import annotations
import typing
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Union
from .utils.base_model import BaseModel
from .usage_channel import UsageChannel
from .reception_conversation_usage import ReceptionConversationUsage
from .reception_conversation_analysis import ReceptionConversationAnalysis

ReceptionConversationDirection = typing.Union[
    typing.Literal["inbound", "outbound"], typing.Any
]

ReceptionConversationStatus = typing.Union[
    typing.Literal["initiated", "in-progress", "processing", "done", "failed"],
    typing.Any,
]


class ReceptionConversation(BaseModel):
    """ReceptionConversation

    :param conversation_id: conversation_id
    :type conversation_id: str
    :param workspace_id: workspace_id
    :type workspace_id: str
    :param agent_id: The receptionist that took the conversation.
    :type agent_id: str
    :param channel: channel
    :type channel: UsageChannel
    :param direction: Null off the phone.
    :type direction: ReceptionConversationDirection
    :param call_sid: The telephony provider's id for the inbound leg, e.g. the Twilio CallSid; null off the phone.
    :type call_sid: str
    :param status: status
    :type status: ReceptionConversationStatus
    :param start_time_unix_secs: start_time_unix_secs
    :type start_time_unix_secs: int
    :param call_duration_secs: call_duration_secs
    :type call_duration_secs: int
    :param usage: The conversation's usage, in the same shape as the usage API.
    :type usage: ReceptionConversationUsage
    :param analysis: analysis
    :type analysis: ReceptionConversationAnalysis
    """

    conversation_id: str
    workspace_id: str
    agent_id: str = Field(description="The receptionist that took the conversation.")
    channel: UsageChannel
    direction: Optional[ReceptionConversationDirection] = Field(
        description="Null off the phone."
    )
    call_sid: Optional[str] = Field(
        description="The telephony provider's id for the inbound leg, e.g. the Twilio CallSid; null off the phone."
    )
    status: ReceptionConversationStatus
    start_time_unix_secs: int
    call_duration_secs: int
    usage: ReceptionConversationUsage = Field(
        description="The conversation's usage, in the same shape as the usage API."
    )
    analysis: ReceptionConversationAnalysis
