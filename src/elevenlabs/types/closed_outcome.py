from __future__ import annotations
import typing
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Union
from .utils.base_model import BaseModel
from .merge_proposal_close_reason import MergeProposalCloseReason

ClosedOutcomeStatus = typing.Union[typing.Literal["closed"], typing.Any]


class ClosedOutcome(BaseModel):
    """ClosedOutcome

    :param status: status, defaults to None
    :type status: ClosedOutcomeStatus, optional
    :param reason: reason
    :type reason: MergeProposalCloseReason
    :param at: at
    :type at: int
    :param by_user_id: by_user_id
    :type by_user_id: str
    """

    status: Optional[ClosedOutcomeStatus] = Field(default=None)
    reason: MergeProposalCloseReason
    at: int
    by_user_id: Optional[str]
