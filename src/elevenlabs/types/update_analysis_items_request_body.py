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


# fernMode variant type for a shared-component member of UpdateAnalysisItemsRequestBody
class UpdateAnalysisItemsRequestBody_Evaluation(UserEvaluationAnalysisItem):
    kind: Literal["evaluation"] = Field(default="evaluation")


# fernMode variant type for a shared-component member of UpdateAnalysisItemsRequestBody
class UpdateAnalysisItemsRequestBody_DataCollection(
    UserDataCollectionAnalysisItemInput
):
    kind: Literal["data_collection"] = Field(default="data_collection")


# Union type for UpdateAnalysisItemsRequestBody
# Pydantic selects the member by the value of its "kind" field
UpdateAnalysisItemsRequestBody = Annotated[
    Union[
        UpdateAnalysisItemsRequestBody_Evaluation,
        UpdateAnalysisItemsRequestBody_DataCollection,
    ],
    Field(discriminator="kind"),
]
# TypeAdapter for runtime validation of UpdateAnalysisItemsRequestBody
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

UpdateAnalysisItemsRequestBody_adapter: TypeAdapter[Any] = TypeAdapter(
    UpdateAnalysisItemsRequestBody
)
