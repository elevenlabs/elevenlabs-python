from __future__ import annotations
from typing import Union
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Annotated
from pydantic import TypeAdapter
from typing import Literal
from .utils.base_model import BaseModel
from .user_evaluation_analysis_item import UserEvaluationAnalysisItem
from .user_data_collection_analysis_item_output import (
    UserDataCollectionAnalysisItemOutput,
)


# fernMode variant type for a shared-component member of AnalysisItemVersionResponseModelDefinition
class AnalysisItemVersionResponseModelDefinition_Evaluation(UserEvaluationAnalysisItem):
    kind: Literal["evaluation"] = Field(default="evaluation")


# fernMode variant type for a shared-component member of AnalysisItemVersionResponseModelDefinition
class AnalysisItemVersionResponseModelDefinition_DataCollection(
    UserDataCollectionAnalysisItemOutput
):
    kind: Literal["data_collection"] = Field(default="data_collection")


# Union type for AnalysisItemVersionResponseModelDefinition
# Pydantic selects the member by the value of its "kind" field
AnalysisItemVersionResponseModelDefinition = Annotated[
    Union[
        AnalysisItemVersionResponseModelDefinition_Evaluation,
        AnalysisItemVersionResponseModelDefinition_DataCollection,
    ],
    Field(discriminator="kind"),
]
# TypeAdapter for runtime validation of AnalysisItemVersionResponseModelDefinition
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

AnalysisItemVersionResponseModelDefinition_adapter: TypeAdapter[Any] = TypeAdapter(
    AnalysisItemVersionResponseModelDefinition
)


class AnalysisItemVersionResponseModel(BaseModel):
    """AnalysisItemVersionResponseModel

    :param id: id
    :type id: str
    :param version_number: version_number
    :type version_number: int
    :param created_at_unix_secs: created_at_unix_secs
    :type created_at_unix_secs: int
    :param definition: definition
    :type definition: AnalysisItemVersionResponseModelDefinition
    """

    id: str
    version_number: int
    created_at_unix_secs: int
    definition: AnalysisItemVersionResponseModelDefinition
