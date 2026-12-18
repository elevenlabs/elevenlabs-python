from __future__ import annotations
import typing
from typing import List
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Union
from .utils.base_model import BaseModel
from .evaluation_success_result import EvaluationSuccessResult
from .conversation_summary_message_model import ConversationSummaryMessageModel

GetConversationSummaryResponseModelStatus = typing.Union[
    typing.Literal["initiated", "in-progress", "processing", "done", "failed"],
    typing.Any,
]


class GetConversationSummaryResponseModel(BaseModel):
    """GetConversationSummaryResponseModel

    :param conversation_id: conversation_id
    :type conversation_id: str
    :param agent_id: agent_id
    :type agent_id: str
    :param status: status
    :type status: GetConversationSummaryResponseModelStatus
    :param call_summary_title: Short generated title for the conversation., defaults to None
    :type call_summary_title: str, optional
    :param transcript_summary: Generated natural-language summary of the call., defaults to None
    :type transcript_summary: str, optional
    :param call_successful: call_successful, defaults to None
    :type call_successful: EvaluationSuccessResult, optional
    :param message_count: Number of plain chat message turns in the conversation.
    :type message_count: int
    :param messages: The plain chat messages (role and text only). Included only when message_count does not exceed the requested max_messages; otherwise null and messages_omitted is true., defaults to None
    :type messages: List[ConversationSummaryMessageModel], optional
    :param messages_omitted: True when the chat messages were omitted because the conversation was too long. Fetch the full transcript for the messages., defaults to None
    :type messages_omitted: bool, optional
    :param note: Guidance telling the agent how to get the full transcript.
    :type note: str
    """

    conversation_id: str
    agent_id: str
    status: GetConversationSummaryResponseModelStatus
    call_summary_title: Optional[str] = Field(
        default=None, description="Short generated title for the conversation."
    )
    transcript_summary: Optional[str] = Field(
        default=None, description="Generated natural-language summary of the call."
    )
    call_successful: Optional[EvaluationSuccessResult] = Field(default=None)
    message_count: int = Field(
        description="Number of plain chat message turns in the conversation."
    )
    messages: Optional[List[ConversationSummaryMessageModel]] = Field(
        default=None,
        description="The plain chat messages (role and text only). Included only when message_count does not exceed the requested max_messages; otherwise null and messages_omitted is true.",
    )
    messages_omitted: Optional[bool] = Field(
        default=None,
        description="True when the chat messages were omitted because the conversation was too long. Fetch the full transcript for the messages.",
    )
    note: str = Field(
        description="Guidance telling the agent how to get the full transcript."
    )
