from __future__ import annotations
from typing import List
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Union
from .utils.base_model import BaseModel


class BodyCreateAMergeProposalV1ConvaiAgentsAgentIdMergeProposalsPost(BaseModel):
    """BodyCreateAMergeProposalV1ConvaiAgentsAgentIdMergeProposalsPost

    :param source_branch_id: Branch whose changes should be merged.
    :type source_branch_id: str
    :param target_branch_id: Branch that should receive the changes.
    :type target_branch_id: str
    :param title: Short title for the merge_proposal.
    :type title: str
    :param description: Optional longer description for reviewers., defaults to None
    :type description: str, optional
    :param requested_reviewer_user_ids: User IDs to request a review from., defaults to None
    :type requested_reviewer_user_ids: List[str], optional
    :param issue_id: Issue of this agent that the merge_proposal resolves. Merging it resolves the issue if still open., defaults to None
    :type issue_id: str, optional
    :param triage_ticket_id: Deprecated: use `issue_id`., defaults to None
    :type triage_ticket_id: str, optional
    """

    source_branch_id: str = Field(description="Branch whose changes should be merged.")
    target_branch_id: str = Field(description="Branch that should receive the changes.")
    title: str = Field(description="Short title for the merge_proposal.")
    description: Optional[str] = Field(
        default=None, description="Optional longer description for reviewers."
    )
    requested_reviewer_user_ids: Optional[List[str]] = Field(
        default=None, description="User IDs to request a review from."
    )
    issue_id: Optional[str] = Field(
        default=None,
        description="Issue of this agent that the merge_proposal resolves. Merging it resolves the issue if still open.",
    )
    triage_ticket_id: Optional[str] = Field(
        default=None, description="Deprecated: use `issue_id`."
    )
