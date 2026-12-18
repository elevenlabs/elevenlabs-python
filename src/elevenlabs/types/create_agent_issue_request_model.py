from __future__ import annotations
from typing import List
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Union
from .utils.base_model import BaseModel
from .turn_comment_request_model import TurnCommentRequestModel
from .agent_issue_priority import AgentIssuePriority


class CreateAgentIssueRequestModel(BaseModel):
    """CreateAgentIssueRequestModel

    :param conversation_id: Conversation this agent issue is about.
    :type conversation_id: str
    :param title: One-line headline shown in the issues list. Defaults to one derived from the comments, falling back to the conversation's summary title. Ignored when the comment is added to the conversation's open issue., defaults to None
    :type title: str, optional
    :param qa_comment: The problem this agent issue is about, covering the whole conversation rather than a single turn., defaults to None
    :type qa_comment: str, optional
    :param turn_comments: Optional turn-level comments on what went wrong., defaults to None
    :type turn_comments: List[TurnCommentRequestModel], optional
    :param priority: How urgently the agent issue needs attention. If the conversation already has an open issue, it is raised to this priority when lower., defaults to None
    :type priority: AgentIssuePriority, optional
    """

    conversation_id: str = Field(description="Conversation this agent issue is about.")
    title: Optional[str] = Field(
        default=None,
        description="One-line headline shown in the issues list. Defaults to one derived from the comments, falling back to the conversation's summary title. Ignored when the comment is added to the conversation's open issue.",
    )
    qa_comment: Optional[str] = Field(
        default=None,
        description="The problem this agent issue is about, covering the whole conversation rather than a single turn.",
    )
    turn_comments: Optional[List[TurnCommentRequestModel]] = Field(
        default=None, description="Optional turn-level comments on what went wrong."
    )
    priority: Optional[AgentIssuePriority] = Field(
        default=None,
        description="How urgently the agent issue needs attention. If the conversation already has an open issue, it is raised to this priority when lower.",
    )
