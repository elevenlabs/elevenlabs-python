from __future__ import annotations
from typing import Union
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Annotated
from pydantic import TypeAdapter
from typing import Literal
from .utils.base_model import BaseModel
from .resource_access_info import ResourceAccessInfo
from .user_evaluation_analysis_item import UserEvaluationAnalysisItem
from .user_data_collection_analysis_item_output import (
    UserDataCollectionAnalysisItemOutput,
)


# fernMode variant type for a shared-component member of AnalysisItemResponseModelDefinition
class AnalysisItemResponseModelDefinition_Evaluation(UserEvaluationAnalysisItem):
    kind: Literal["evaluation"] = Field(default="evaluation")


# fernMode variant type for a shared-component member of AnalysisItemResponseModelDefinition
class AnalysisItemResponseModelDefinition_DataCollection(
    UserDataCollectionAnalysisItemOutput
):
    kind: Literal["data_collection"] = Field(default="data_collection")


# Union type for AnalysisItemResponseModelDefinition
# Pydantic selects the member by the value of its "kind" field
AnalysisItemResponseModelDefinition = Annotated[
    Union[
        AnalysisItemResponseModelDefinition_Evaluation,
        AnalysisItemResponseModelDefinition_DataCollection,
    ],
    Field(discriminator="kind"),
]
# TypeAdapter for runtime validation of AnalysisItemResponseModelDefinition
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

AnalysisItemResponseModelDefinition_adapter: TypeAdapter[Any] = TypeAdapter(
    AnalysisItemResponseModelDefinition
)


class AnalysisItemResponseModel(BaseModel):
    """AnalysisItemResponseModel

    :param id: id
    :type id: str
    :param definition: definition
    :type definition: AnalysisItemResponseModelDefinition
    :param access_info: access_info
    :type access_info: ResourceAccessInfo
    :param created_at_unix_secs: created_at_unix_secs
    :type created_at_unix_secs: int
    :param updated_at_unix_secs: updated_at_unix_secs
    :type updated_at_unix_secs: int
    :param current_version_id: current_version_id
    :type current_version_id: str
    :param legacy_source_id: legacy_source_id, defaults to None
    :type legacy_source_id: str, optional
    """

    id: str
    definition: AnalysisItemResponseModelDefinition
    access_info: ResourceAccessInfo
    created_at_unix_secs: int
    updated_at_unix_secs: int
    current_version_id: str
    legacy_source_id: Optional[str] = Field(default=None)
