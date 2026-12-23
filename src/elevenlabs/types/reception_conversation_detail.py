from __future__ import annotations
import typing
from typing import List
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Union
from .utils.base_model import BaseModel
from .usage_channel import UsageChannel
from .reception_conversation_usage import ReceptionConversationUsage
from .reception_conversation_analysis import ReceptionConversationAnalysis
from .reception_transcript_turn import ReceptionTranscriptTurn
from .reception_conversation_caller_message import ReceptionConversationCallerMessage
from .reception_conversation_knowledge_gap import ReceptionConversationKnowledgeGap

ReceptionConversationDetailDirection = typing.Union[
    typing.Literal["inbound", "outbound"], typing.Any
]

ReceptionConversationDetailStatus = typing.Union[
    typing.Literal["initiated", "in-progress", "processing", "done", "failed"],
    typing.Any,
]


class ReceptionConversationDetail(BaseModel):
    """ReceptionConversationDetail

    :param conversation_id: conversation_id
    :type conversation_id: str
    :param workspace_id: workspace_id
    :type workspace_id: str
    :param agent_id: The receptionist that took the conversation.
    :type agent_id: str
    :param channel: channel
    :type channel: UsageChannel
    :param direction: Null off the phone.
    :type direction: ReceptionConversationDetailDirection
    :param call_sid: The telephony provider's id for the inbound leg, e.g. the Twilio CallSid; null off the phone.
    :type call_sid: str
    :param status: status
    :type status: ReceptionConversationDetailStatus
    :param start_time_unix_secs: start_time_unix_secs
    :type start_time_unix_secs: int
    :param call_duration_secs: call_duration_secs
    :type call_duration_secs: int
    :param usage: The conversation's usage, in the same shape as the usage API.
    :type usage: ReceptionConversationUsage
    :param analysis: analysis
    :type analysis: ReceptionConversationAnalysis
    :param recording_available: recording_available
    :type recording_available: bool
    :param transcript: transcript
    :type transcript: List[ReceptionTranscriptTurn]
    :param messages: Messages the caller left on the conversation.
    :type messages: List[ReceptionConversationCallerMessage]
    :param knowledge_gaps: Questions the receptionist could not answer on the conversation.
    :type knowledge_gaps: List[ReceptionConversationKnowledgeGap]
    """

    conversation_id: str
    workspace_id: str
    agent_id: str = Field(description="The receptionist that took the conversation.")
    channel: UsageChannel
    direction: Optional[ReceptionConversationDetailDirection] = Field(
        description="Null off the phone."
    )
    call_sid: Optional[str] = Field(
        description="The telephony provider's id for the inbound leg, e.g. the Twilio CallSid; null off the phone."
    )
    status: ReceptionConversationDetailStatus
    start_time_unix_secs: int
    call_duration_secs: int
    usage: ReceptionConversationUsage = Field(
        description="The conversation's usage, in the same shape as the usage API."
    )
    analysis: ReceptionConversationAnalysis
    recording_available: bool
    transcript: List[ReceptionTranscriptTurn]
    messages: List[ReceptionConversationCallerMessage] = Field(
        description="Messages the caller left on the conversation."
    )
    knowledge_gaps: List[ReceptionConversationKnowledgeGap] = Field(
        description="Questions the receptionist could not answer on the conversation."
    )
