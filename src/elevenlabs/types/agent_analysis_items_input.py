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
from .attached_user_evaluation_ref import AttachedUserEvaluationRef
from .attached_system_evaluation_ref import AttachedSystemEvaluationRef
from .attached_user_data_collection_ref import AttachedUserDataCollectionRef
from .attached_system_data_collection_ref import AttachedSystemDataCollectionRef


# fernMode variant type for a shared-component member of AgentAnalysisItemsInputEvaluationCriteriaItem
class AgentAnalysisItemsInputEvaluationCriteriaItem_User(AttachedUserEvaluationRef):
    source: Literal["user"] = Field(default="user")


# fernMode variant type for a shared-component member of AgentAnalysisItemsInputEvaluationCriteriaItem
class AgentAnalysisItemsInputEvaluationCriteriaItem_System(AttachedSystemEvaluationRef):
    source: Literal["system"] = Field(default="system")


# Union type for AgentAnalysisItemsInputEvaluationCriteriaItem
# Pydantic selects the member by the value of its "source" field
AgentAnalysisItemsInputEvaluationCriteriaItem = Annotated[
    Union[
        AgentAnalysisItemsInputEvaluationCriteriaItem_User,
        AgentAnalysisItemsInputEvaluationCriteriaItem_System,
    ],
    Field(discriminator="source"),
]
# TypeAdapter for runtime validation of AgentAnalysisItemsInputEvaluationCriteriaItem
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

AgentAnalysisItemsInputEvaluationCriteriaItem_adapter: TypeAdapter[Any] = TypeAdapter(
    AgentAnalysisItemsInputEvaluationCriteriaItem
)


# fernMode variant type for a shared-component member of AgentAnalysisItemsInputDataCollectionItem
class AgentAnalysisItemsInputDataCollectionItem_User(AttachedUserDataCollectionRef):
    source: Literal["user"] = Field(default="user")


# fernMode variant type for a shared-component member of AgentAnalysisItemsInputDataCollectionItem
class AgentAnalysisItemsInputDataCollectionItem_System(AttachedSystemDataCollectionRef):
    source: Literal["system"] = Field(default="system")


# Union type for AgentAnalysisItemsInputDataCollectionItem
# Pydantic selects the member by the value of its "source" field
AgentAnalysisItemsInputDataCollectionItem = Annotated[
    Union[
        AgentAnalysisItemsInputDataCollectionItem_User,
        AgentAnalysisItemsInputDataCollectionItem_System,
    ],
    Field(discriminator="source"),
]
# TypeAdapter for runtime validation of AgentAnalysisItemsInputDataCollectionItem
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

AgentAnalysisItemsInputDataCollectionItem_adapter: TypeAdapter[Any] = TypeAdapter(
    AgentAnalysisItemsInputDataCollectionItem
)


class AgentAnalysisItemsInput(BaseModel):
    """AgentAnalysisItemsInput

    :param evaluation_criteria: evaluation_criteria, defaults to None
    :type evaluation_criteria: List[AgentAnalysisItemsInputEvaluationCriteriaItem], optional
    :param data_collection: data_collection, defaults to None
    :type data_collection: List[AgentAnalysisItemsInputDataCollectionItem], optional
    """

    evaluation_criteria: Optional[
        List[AgentAnalysisItemsInputEvaluationCriteriaItem]
    ] = Field(default=None)
    data_collection: Optional[List[AgentAnalysisItemsInputDataCollectionItem]] = Field(
        default=None
    )
