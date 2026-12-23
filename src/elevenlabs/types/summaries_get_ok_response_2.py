from __future__ import annotations
from typing import Union
from typing import Any
from typing import Annotated
from pydantic import TypeAdapter
from typing import Literal
from pydantic import Field
from .knowledge_base_summary_batch_successful_response_model import (
    KnowledgeBaseSummaryBatchSuccessfulResponseModel,
)
from .batch_failure_response_model import BatchFailureResponseModel


# fernMode variant type for a shared-component member of SummariesGetOkResponse2
class SummariesGetOkResponse2_Success(KnowledgeBaseSummaryBatchSuccessfulResponseModel):
    status: Literal["success"] = Field(default="success")


# fernMode variant type for a shared-component member of SummariesGetOkResponse2
class SummariesGetOkResponse2_Failure(BatchFailureResponseModel):
    status: Literal["failure"] = Field(default="failure")


# Union type for SummariesGetOkResponse2
# Pydantic selects the member by the value of its "status" field
SummariesGetOkResponse2 = Annotated[
    Union[SummariesGetOkResponse2_Success, SummariesGetOkResponse2_Failure],
    Field(discriminator="status"),
]
# TypeAdapter for runtime validation of SummariesGetOkResponse2
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

SummariesGetOkResponse2_adapter: TypeAdapter[Any] = TypeAdapter(SummariesGetOkResponse2)
