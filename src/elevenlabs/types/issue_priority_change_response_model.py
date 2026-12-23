from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel
from .agent_issue_priority import AgentIssuePriority


class IssuePriorityChangeResponseModel(BaseModel):
    """IssuePriorityChangeResponseModel

    :param priority: priority
    :type priority: AgentIssuePriority
    :param changed_by_user_id: changed_by_user_id
    :type changed_by_user_id: str
    :param changed_at_unix_secs: changed_at_unix_secs
    :type changed_at_unix_secs: int
    """

    priority: AgentIssuePriority
    changed_by_user_id: str
    changed_at_unix_secs: int
