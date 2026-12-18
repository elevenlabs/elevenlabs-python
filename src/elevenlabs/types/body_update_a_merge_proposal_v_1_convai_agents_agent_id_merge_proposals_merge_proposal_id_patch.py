from __future__ import annotations
from typing import List
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Union
from .utils.base_model import BaseModel


class BodyUpdateAMergeProposalV1ConvaiAgentsAgentIdMergeProposalsMergeProposalIdPatch(
    BaseModel
):
    """BodyUpdateAMergeProposalV1ConvaiAgentsAgentIdMergeProposalsMergeProposalIdPatch

    :param title: New title for the merge_proposal., defaults to None
    :type title: str, optional
    :param description: New description for the merge_proposal., defaults to None
    :type description: str, optional
    :param requested_reviewer_user_ids: Replacement list of user IDs to request a review from., defaults to None
    :type requested_reviewer_user_ids: List[str], optional
    :param close: When true, close the merge_proposal without merging., defaults to None
    :type close: bool, optional
    """

    title: Optional[str] = Field(
        default=None, description="New title for the merge_proposal."
    )
    description: Optional[str] = Field(
        default=None, description="New description for the merge_proposal."
    )
    requested_reviewer_user_ids: Optional[List[str]] = Field(
        default=None,
        description="Replacement list of user IDs to request a review from.",
    )
    close: Optional[bool] = Field(
        default=None, description="When true, close the merge_proposal without merging."
    )
