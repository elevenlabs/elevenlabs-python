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
from .batch_success_response_model_analysis_item_attachment_result_data import (
    BatchSuccessResponseModelAnalysisItemAttachmentResultData,
)
from .batch_failure_response_model import BatchFailureResponseModel


# fernMode variant type for a shared-component member of UpdateAnalysisItemAttachmentsResponseModelResultsItem
class UpdateAnalysisItemAttachmentsResponseModelResultsItem_Success(
    BatchSuccessResponseModelAnalysisItemAttachmentResultData
):
    status: Literal["success"] = Field(default="success")


# fernMode variant type for a shared-component member of UpdateAnalysisItemAttachmentsResponseModelResultsItem
class UpdateAnalysisItemAttachmentsResponseModelResultsItem_Failure(
    BatchFailureResponseModel
):
    status: Literal["failure"] = Field(default="failure")


# Union type for UpdateAnalysisItemAttachmentsResponseModelResultsItem
# Pydantic selects the member by the value of its "status" field
UpdateAnalysisItemAttachmentsResponseModelResultsItem = Annotated[
    Union[
        UpdateAnalysisItemAttachmentsResponseModelResultsItem_Success,
        UpdateAnalysisItemAttachmentsResponseModelResultsItem_Failure,
    ],
    Field(discriminator="status"),
]
# TypeAdapter for runtime validation of UpdateAnalysisItemAttachmentsResponseModelResultsItem
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

UpdateAnalysisItemAttachmentsResponseModelResultsItem_adapter: TypeAdapter[Any] = (
    TypeAdapter(UpdateAnalysisItemAttachmentsResponseModelResultsItem)
)


class UpdateAnalysisItemAttachmentsResponseModel(BaseModel):
    """UpdateAnalysisItemAttachmentsResponseModel

    :param results: results
    :type results: List[UpdateAnalysisItemAttachmentsResponseModelResultsItem]
    """

    results: List[UpdateAnalysisItemAttachmentsResponseModelResultsItem]
