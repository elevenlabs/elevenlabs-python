from __future__ import annotations
from typing import List
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Union
from .utils.base_model import BaseModel
from .issue_comment_response_model import IssueCommentResponseModel
from .turn_comment_response_model import TurnCommentResponseModel
from .agent_issue_status import AgentIssueStatus
from .agent_issue_priority import AgentIssuePriority
from .issue_priority_change_response_model import IssuePriorityChangeResponseModel
from .issue_status_change_response_model import IssueStatusChangeResponseModel
from .agent_issue_source import AgentIssueSource
from .issue_search_match_response_model import IssueSearchMatchResponseModel


class AgentIssueResponseModel(BaseModel):
    """AgentIssueResponseModel

    :param issue_id: issue_id
    :type issue_id: str
    :param agentqa_ticket_id: Deprecated: use `issue_id`.
    :type agentqa_ticket_id: str
    :param workspace_id: workspace_id
    :type workspace_id: str
    :param owner_user_id: owner_user_id
    :type owner_user_id: str
    :param agent_id: agent_id
    :type agent_id: str
    :param needs_clustering: needs_clustering
    :type needs_clustering: bool
    :param title: One-line headline for the agent issue. None only on issues created before titles existed.
    :type title: str
    :param issue_type: Always null. Issue types are labels, written as `issue_type:<value>`., defaults to None
    :type issue_type: Any, optional
    :param labels: labels
    :type labels: List[str]
    :param conversation_ids: conversation_ids
    :type conversation_ids: List[str]
    :param first_seen_unix_secs: first_seen_unix_secs
    :type first_seen_unix_secs: int
    :param last_seen_unix_secs: last_seen_unix_secs
    :type last_seen_unix_secs: int
    :param qa_comment: qa_comment
    :type qa_comment: str
    :param comments: Discussion of how to resolve the agent issue, oldest first.
    :type comments: List[IssueCommentResponseModel]
    :param ticket_comments: Deprecated: use `comments`.
    :type ticket_comments: List[IssueCommentResponseModel]
    :param turn_comments: turn_comments
    :type turn_comments: List[TurnCommentResponseModel]
    :param status: status
    :type status: AgentIssueStatus
    :param priority: priority
    :type priority: AgentIssuePriority
    :param priority_changes: priority_changes
    :type priority_changes: List[IssuePriorityChangeResponseModel]
    :param status_changes: status_changes
    :type status_changes: List[IssueStatusChangeResponseModel]
    :param merged_into_issue_id: The agent issue this one was merged into, set while its status is 'merged'., defaults to None
    :type merged_into_issue_id: str, optional
    :param merged_into_ticket_id: Deprecated: use `merged_into_issue_id`., defaults to None
    :type merged_into_ticket_id: str, optional
    :param source: source
    :type source: AgentIssueSource
    :param assignee_user_id: assignee_user_id
    :type assignee_user_id: str
    :param created_at_unix_secs: created_at_unix_secs
    :type created_at_unix_secs: int
    :param updated_at_unix_secs: updated_at_unix_secs
    :type updated_at_unix_secs: int
    :param search_match: Where the list's `search` query matched. Set only on searched lists., defaults to None
    :type search_match: IssueSearchMatchResponseModel, optional
    """

    issue_id: str
    agentqa_ticket_id: str = Field(description="Deprecated: use `issue_id`.")
    workspace_id: str
    owner_user_id: str
    agent_id: str
    needs_clustering: bool
    title: Optional[str] = Field(
        description="One-line headline for the agent issue. None only on issues created before titles existed."
    )
    issue_type: Optional[Any] = Field(
        default=None,
        description="Always null. Issue types are labels, written as `issue_type:<value>`.",
    )
    labels: List[str]
    conversation_ids: List[str]
    first_seen_unix_secs: Optional[int]
    last_seen_unix_secs: Optional[int]
    qa_comment: Optional[str]
    comments: List[IssueCommentResponseModel] = Field(
        description="Discussion of how to resolve the agent issue, oldest first."
    )
    ticket_comments: List[IssueCommentResponseModel] = Field(
        description="Deprecated: use `comments`."
    )
    turn_comments: List[TurnCommentResponseModel]
    status: AgentIssueStatus
    priority: AgentIssuePriority
    priority_changes: List[IssuePriorityChangeResponseModel]
    status_changes: List[IssueStatusChangeResponseModel]
    merged_into_issue_id: Optional[str] = Field(
        default=None,
        description="The agent issue this one was merged into, set while its status is 'merged'.",
    )
    merged_into_ticket_id: Optional[str] = Field(
        default=None, description="Deprecated: use `merged_into_issue_id`."
    )
    source: AgentIssueSource
    assignee_user_id: Optional[str]
    created_at_unix_secs: int
    updated_at_unix_secs: int
    search_match: Optional[IssueSearchMatchResponseModel] = Field(
        default=None,
        description="Where the list's `search` query matched. Set only on searched lists.",
    )
