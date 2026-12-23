from __future__ import annotations
from typing import List
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Union
from .utils.base_model import BaseModel
from .agent_merge_proposal_response import AgentMergeProposalResponse


class PaginatedResultAgentMergeProposalResponse(BaseModel):
    """PaginatedResultAgentMergeProposalResponse

    :param results: results
    :type results: List[AgentMergeProposalResponse]
    :param next_cursor: next_cursor
    :type next_cursor: str
    :param has_more: has_more, defaults to None
    :type has_more: bool, optional
    """

    results: List[AgentMergeProposalResponse]
    next_cursor: Optional[str]
    has_more: Optional[bool] = Field(default=None)
