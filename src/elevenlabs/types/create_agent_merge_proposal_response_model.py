from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel


class CreateAgentMergeProposalResponseModel(BaseModel):
    """CreateAgentMergeProposalResponseModel

    :param created_merge_proposal_id: ID of the created merge_proposal
    :type created_merge_proposal_id: str
    """

    created_merge_proposal_id: str = Field(
        description="ID of the created merge_proposal"
    )
