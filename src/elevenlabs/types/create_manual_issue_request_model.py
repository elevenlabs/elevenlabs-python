from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Union
from .utils.base_model import BaseModel
from .agent_issue_priority import AgentIssuePriority


class CreateManualIssueRequestModel(BaseModel):
    """CreateManualIssueRequestModel

    :param title: One-line headline shown in the issues list. Defaults to one derived from qa_comment., defaults to None
    :type title: str, optional
    :param qa_comment: What the agent issue is about, e.g. a follow-up task for the agent.
    :type qa_comment: str
    :param priority: How urgently the agent issue needs attention., defaults to None
    :type priority: AgentIssuePriority, optional
    """

    title: Optional[str] = Field(
        default=None,
        description="One-line headline shown in the issues list. Defaults to one derived from qa_comment.",
    )
    qa_comment: str = Field(
        description="What the agent issue is about, e.g. a follow-up task for the agent."
    )
    priority: Optional[AgentIssuePriority] = Field(
        default=None, description="How urgently the agent issue needs attention."
    )
