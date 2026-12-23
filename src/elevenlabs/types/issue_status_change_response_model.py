from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Union
from .utils.base_model import BaseModel
from .agent_issue_status import AgentIssueStatus


class IssueStatusChangeResponseModel(BaseModel):
    """IssueStatusChangeResponseModel

    :param status: status
    :type status: AgentIssueStatus
    :param changed_by_user_id: changed_by_user_id
    :type changed_by_user_id: str
    :param changed_at_unix_secs: changed_at_unix_secs
    :type changed_at_unix_secs: int
    """

    status: AgentIssueStatus
    changed_by_user_id: Optional[str]
    changed_at_unix_secs: int
