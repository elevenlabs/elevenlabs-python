from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Union
from .utils.base_model import BaseModel
from .analysis_scope import AnalysisScope


class RunConversationEvaluationsRequest(BaseModel):
    """RunConversationEvaluationsRequest

    :param evaluation_id: ID of the single evaluation criterion to rerun.
    :type evaluation_id: str
    :param scope: scope, defaults to None
    :type scope: AnalysisScope, optional
    :param evaluated_agent_id: ID of the agent whose evaluation result to rerun, for conversations that transferred between agents. If omitted, a conversation-scoped evaluation reruns for the agent that started the conversation., defaults to None
    :type evaluated_agent_id: str, optional
    :param evaluated_branch_id: Branch of `evaluated_agent_id` whose evaluation result to rerun, for conversations that visited the agent on more than one branch. If omitted, the result reruns for every branch of that agent., defaults to None
    :type evaluated_branch_id: str, optional
    """

    evaluation_id: str = Field(
        description="ID of the single evaluation criterion to rerun."
    )
    scope: Optional[AnalysisScope] = Field(default=None)
    evaluated_agent_id: Optional[str] = Field(
        default=None,
        description="ID of the agent whose evaluation result to rerun, for conversations that transferred between agents. If omitted, a conversation-scoped evaluation reruns for the agent that started the conversation.",
    )
    evaluated_branch_id: Optional[str] = Field(
        default=None,
        description="Branch of `evaluated_agent_id` whose evaluation result to rerun, for conversations that visited the agent on more than one branch. If omitted, the result reruns for every branch of that agent.",
    )
