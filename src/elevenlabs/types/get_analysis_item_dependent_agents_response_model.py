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
from .dependent_branch_info import DependentBranchInfo
from .dependent_available_agent_identifier import DependentAvailableAgentIdentifier
from .dependent_unknown_agent_identifier import DependentUnknownAgentIdentifier


# fernMode variant type for a shared-component member of GetAnalysisItemDependentAgentsResponseModelAgentsItem
class GetAnalysisItemDependentAgentsResponseModelAgentsItem_Available(
    DependentAvailableAgentIdentifier
):
    type: Literal["available"] = Field(default="available")


# fernMode variant type for a shared-component member of GetAnalysisItemDependentAgentsResponseModelAgentsItem
class GetAnalysisItemDependentAgentsResponseModelAgentsItem_Unknown(
    DependentUnknownAgentIdentifier
):
    type: Literal["unknown"] = Field(default="unknown")


# Union type for GetAnalysisItemDependentAgentsResponseModelAgentsItem
# Pydantic selects the member by the value of its "type" field
GetAnalysisItemDependentAgentsResponseModelAgentsItem = Annotated[
    Union[
        GetAnalysisItemDependentAgentsResponseModelAgentsItem_Available,
        GetAnalysisItemDependentAgentsResponseModelAgentsItem_Unknown,
    ],
    Field(discriminator="type"),
]
# TypeAdapter for runtime validation of GetAnalysisItemDependentAgentsResponseModelAgentsItem
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

GetAnalysisItemDependentAgentsResponseModelAgentsItem_adapter: TypeAdapter[Any] = (
    TypeAdapter(GetAnalysisItemDependentAgentsResponseModelAgentsItem)
)


class GetAnalysisItemDependentAgentsResponseModel(BaseModel):
    """GetAnalysisItemDependentAgentsResponseModel

    :param agents: agents
    :type agents: List[GetAnalysisItemDependentAgentsResponseModelAgentsItem]
    :param branches: branches, defaults to None
    :type branches: List[DependentBranchInfo], optional
    :param next_cursor: next_cursor, defaults to None
    :type next_cursor: str, optional
    :param has_more: has_more
    :type has_more: bool
    """

    agents: List[GetAnalysisItemDependentAgentsResponseModelAgentsItem]
    branches: Optional[List[DependentBranchInfo]] = Field(default=None)
    next_cursor: Optional[str] = Field(default=None)
    has_more: bool
