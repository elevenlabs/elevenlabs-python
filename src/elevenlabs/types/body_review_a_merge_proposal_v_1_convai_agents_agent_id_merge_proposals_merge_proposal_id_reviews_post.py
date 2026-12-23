from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel
from .merge_proposal_review_state import MergeProposalReviewState


class BodyReviewAMergeProposalV1ConvaiAgentsAgentIdMergeProposalsMergeProposalIdReviewsPost(
    BaseModel
):
    """BodyReviewAMergeProposalV1ConvaiAgentsAgentIdMergeProposalsMergeProposalIdReviewsPost

    :param state: state
    :type state: MergeProposalReviewState
    :param comment: Optional comment to leave with the review., defaults to None
    :type comment: str, optional
    """

    state: MergeProposalReviewState
    comment: Optional[str] = Field(
        default=None, description="Optional comment to leave with the review."
    )
