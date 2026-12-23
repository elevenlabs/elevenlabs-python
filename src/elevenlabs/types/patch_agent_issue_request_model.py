from __future__ import annotations
from typing import List
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Union
from .utils.base_model import BaseModel
from .agent_issue_status import AgentIssueStatus
from .agent_issue_priority import AgentIssuePriority


class PatchAgentIssueRequestModel(BaseModel):
    """PatchAgentIssueRequestModel

    :param title: If provided, updates the agent issue's title. Omit to leave unchanged., defaults to None
    :type title: str, optional
    :param qa_comment: If provided, updates the agent issue's description. Omit to leave unchanged., defaults to None
    :type qa_comment: str, optional
    :param status: If provided, updates the agent issue's status. Omit to leave unchanged., defaults to None
    :type status: AgentIssueStatus, optional
    :param assignee_user_id: If provided, updates who is responsible for resolving this agent issue. Must be a workspace member with at least viewer access to the agent. Pass null to unassign. Omit to leave unchanged., defaults to None
    :type assignee_user_id: str, optional
    :param priority: If provided, updates how urgently the agent issue needs attention. Pass null to clear it. Omit to leave unchanged., defaults to None
    :type priority: AgentIssuePriority, optional
    :param labels: If provided, replaces the agent issue's labels with this list. Pass an empty list to remove them all. Omit to leave unchanged. Each label is trimmed and must be 1 to 50 characters; duplicates are dropped., defaults to None
    :type labels: List[str], optional
    """

    title: Optional[str] = Field(
        default=None,
        description="If provided, updates the agent issue's title. Omit to leave unchanged.",
    )
    qa_comment: Optional[str] = Field(
        default=None,
        description="If provided, updates the agent issue's description. Omit to leave unchanged.",
    )
    status: Optional[AgentIssueStatus] = Field(
        default=None,
        description="If provided, updates the agent issue's status. Omit to leave unchanged.",
    )
    assignee_user_id: Optional[str] = Field(
        default=None,
        description="If provided, updates who is responsible for resolving this agent issue. Must be a workspace member with at least viewer access to the agent. Pass null to unassign. Omit to leave unchanged.",
    )
    priority: Optional[AgentIssuePriority] = Field(
        default=None,
        description="If provided, updates how urgently the agent issue needs attention. Pass null to clear it. Omit to leave unchanged.",
    )
    labels: Optional[List[str]] = Field(
        default=None,
        description="If provided, replaces the agent issue's labels with this list. Pass an empty list to remove them all. Omit to leave unchanged. Each label is trimmed and must be 1 to 50 characters; duplicates are dropped.",
    )
