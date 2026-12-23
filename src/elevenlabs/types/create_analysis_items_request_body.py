from __future__ import annotations
from typing import Union
from typing import Any
from typing import Annotated
from pydantic import TypeAdapter
from typing import Literal
from pydantic import Field
from .user_evaluation_analysis_item import UserEvaluationAnalysisItem
from .user_data_collection_analysis_item_input import (
    UserDataCollectionAnalysisItemInput,
)


# fernMode variant type for a shared-component member of CreateAnalysisItemsRequestBody
class CreateAnalysisItemsRequestBody_Evaluation(UserEvaluationAnalysisItem):
    kind: Literal["evaluation"] = Field(default="evaluation")


# fernMode variant type for a shared-component member of CreateAnalysisItemsRequestBody
class CreateAnalysisItemsRequestBody_DataCollection(
    UserDataCollectionAnalysisItemInput
):
    kind: Literal["data_collection"] = Field(default="data_collection")


# Union type for CreateAnalysisItemsRequestBody
# Pydantic selects the member by the value of its "kind" field
CreateAnalysisItemsRequestBody = Annotated[
    Union[
        CreateAnalysisItemsRequestBody_Evaluation,
        CreateAnalysisItemsRequestBody_DataCollection,
    ],
    Field(discriminator="kind"),
]
# TypeAdapter for runtime validation of CreateAnalysisItemsRequestBody
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

CreateAnalysisItemsRequestBody_adapter: TypeAdapter[Any] = TypeAdapter(
    CreateAnalysisItemsRequestBody
)
