from __future__ import annotations
from typing import Union
from typing import Any
from typing import Annotated
from pydantic import TypeAdapter
from typing import Literal
from pydantic import Field
from .agent_summary_batch_successful_response_model import (
    AgentSummaryBatchSuccessfulResponseModel,
)
from .batch_failure_response_model import BatchFailureResponseModel


# fernMode variant type for a shared-component member of SummariesGetOkResponse1
class SummariesGetOkResponse1_Success(AgentSummaryBatchSuccessfulResponseModel):
    status: Literal["success"] = Field(default="success")


# fernMode variant type for a shared-component member of SummariesGetOkResponse1
class SummariesGetOkResponse1_Failure(BatchFailureResponseModel):
    status: Literal["failure"] = Field(default="failure")


# Union type for SummariesGetOkResponse1
# Pydantic selects the member by the value of its "status" field
SummariesGetOkResponse1 = Annotated[
    Union[SummariesGetOkResponse1_Success, SummariesGetOkResponse1_Failure],
    Field(discriminator="status"),
]
# TypeAdapter for runtime validation of SummariesGetOkResponse1
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

SummariesGetOkResponse1_adapter: TypeAdapter[Any] = TypeAdapter(SummariesGetOkResponse1)
