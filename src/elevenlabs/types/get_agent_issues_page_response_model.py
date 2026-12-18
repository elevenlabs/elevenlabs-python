from __future__ import annotations
from typing import List
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Union
from .utils.base_model import BaseModel
from .agent_issue_response_model import AgentIssueResponseModel


class GetAgentIssuesPageResponseModel(BaseModel):
    """GetAgentIssuesPageResponseModel

    :param issues: issues
    :type issues: List[AgentIssueResponseModel]
    :param agent_conversation_tickets: Deprecated: use `issues`.
    :type agent_conversation_tickets: List[AgentIssueResponseModel]
    :param next_cursor: next_cursor, defaults to None
    :type next_cursor: str, optional
    :param has_more: has_more
    :type has_more: bool
    """

    issues: List[AgentIssueResponseModel]
    agent_conversation_tickets: List[AgentIssueResponseModel] = Field(
        description="Deprecated: use `issues`."
    )
    next_cursor: Optional[str] = Field(default=None)
    has_more: bool
