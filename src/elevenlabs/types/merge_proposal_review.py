from __future__ import annotations
import typing
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Union
from .utils.base_model import BaseModel
from .merge_proposal_review_state import MergeProposalReviewState

MergeProposalReviewReviewerRole = typing.Union[
    typing.Literal["admin", "editor", "commenter", "viewer"], typing.Any
]


class MergeProposalReview(BaseModel):
    """MergeProposalReview

    :param user_id: user_id
    :type user_id: str
    :param state: state
    :type state: MergeProposalReviewState
    :param submitted_at: submitted_at
    :type submitted_at: int
    :param comment: comment, defaults to None
    :type comment: str, optional
    :param reviewer_role: reviewer_role, defaults to None
    :type reviewer_role: MergeProposalReviewReviewerRole, optional
    """

    user_id: str
    state: MergeProposalReviewState
    submitted_at: int
    comment: Optional[str] = Field(default=None)
    reviewer_role: Optional[MergeProposalReviewReviewerRole] = Field(default=None)
