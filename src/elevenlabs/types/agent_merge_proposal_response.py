from __future__ import annotations
from typing import Union
from typing import List
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Annotated
from pydantic import TypeAdapter
from typing import Literal
from .utils.base_model import BaseModel
from .merge_proposal_review import MergeProposalReview
from .merge_proposal_comment import MergeProposalComment
from .resource_access_info import ResourceAccessInfo
from .open_outcome import OpenOutcome
from .merged_outcome import MergedOutcome
from .closed_outcome import ClosedOutcome


# fernMode variant type for a shared-component member of AgentMergeProposalResponseOutcome
class AgentMergeProposalResponseOutcome_Open(OpenOutcome):
    status: Literal["open"] = Field(default="open")


# fernMode variant type for a shared-component member of AgentMergeProposalResponseOutcome
class AgentMergeProposalResponseOutcome_Merged(MergedOutcome):
    status: Literal["merged"] = Field(default="merged")


# fernMode variant type for a shared-component member of AgentMergeProposalResponseOutcome
class AgentMergeProposalResponseOutcome_Closed(ClosedOutcome):
    status: Literal["closed"] = Field(default="closed")


# Union type for AgentMergeProposalResponseOutcome
# Pydantic selects the member by the value of its "status" field
AgentMergeProposalResponseOutcome = Annotated[
    Union[
        AgentMergeProposalResponseOutcome_Open,
        AgentMergeProposalResponseOutcome_Merged,
        AgentMergeProposalResponseOutcome_Closed,
    ],
    Field(discriminator="status"),
]
# TypeAdapter for runtime validation of AgentMergeProposalResponseOutcome
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

AgentMergeProposalResponseOutcome_adapter: TypeAdapter[Any] = TypeAdapter(
    AgentMergeProposalResponseOutcome
)


class AgentMergeProposalResponse(BaseModel):
    """AgentMergeProposalResponse

    :param id: id
    :type id: str
    :param agent_id: agent_id
    :type agent_id: str
    :param source_branch_id: source_branch_id
    :type source_branch_id: str
    :param target_branch_id: target_branch_id
    :type target_branch_id: str
    :param source_tip_version_id_at_creation: source_tip_version_id_at_creation
    :type source_tip_version_id_at_creation: str
    :param title: title
    :type title: str
    :param description: description, defaults to None
    :type description: str, optional
    :param requested_reviewer_user_ids: requested_reviewer_user_ids, defaults to None
    :type requested_reviewer_user_ids: List[str], optional
    :param reviews: reviews, defaults to None
    :type reviews: List[MergeProposalReview], optional
    :param comments: comments, defaults to None
    :type comments: List[MergeProposalComment], optional
    :param outcome: outcome, defaults to None
    :type outcome: AgentMergeProposalResponseOutcome, optional
    :param created_at: created_at
    :type created_at: int
    :param updated_at: updated_at
    :type updated_at: int
    :param author_user_id: User ID of the merge_proposal's author., defaults to None
    :type author_user_id: str, optional
    :param access_info: Access information for the merge_proposal, including creator., defaults to None
    :type access_info: ResourceAccessInfo, optional
    """

    id: str
    agent_id: str
    source_branch_id: str
    target_branch_id: str
    source_tip_version_id_at_creation: str
    title: str
    description: Optional[str] = Field(default=None)
    requested_reviewer_user_ids: Optional[List[str]] = Field(default=None)
    reviews: Optional[List[MergeProposalReview]] = Field(default=None)
    comments: Optional[List[MergeProposalComment]] = Field(default=None)
    outcome: Optional[AgentMergeProposalResponseOutcome] = Field(default=None)
    created_at: int
    updated_at: int
    author_user_id: Optional[str] = Field(
        default=None, description="User ID of the merge_proposal's author."
    )
    access_info: Optional[ResourceAccessInfo] = Field(
        default=None,
        description="Access information for the merge_proposal, including creator.",
    )
