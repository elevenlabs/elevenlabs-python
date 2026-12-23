from __future__ import annotations
from typing import Union
from typing import Any
from typing import Annotated
from pydantic import TypeAdapter
from typing import Literal
from pydantic import Field
from .knowledge_base_bulk_delete_successful_response_model import (
    KnowledgeBaseBulkDeleteSuccessfulResponseModel,
)
from .batch_failure_response_model import BatchFailureResponseModel


# fernMode variant type for a shared-component member of BulkDeleteDocumentsResponse
class BulkDeleteDocumentsResponse_Success(
    KnowledgeBaseBulkDeleteSuccessfulResponseModel
):
    status: Literal["success"] = Field(default="success")


# fernMode variant type for a shared-component member of BulkDeleteDocumentsResponse
class BulkDeleteDocumentsResponse_Failure(BatchFailureResponseModel):
    status: Literal["failure"] = Field(default="failure")


# Union type for BulkDeleteDocumentsResponse
# Pydantic selects the member by the value of its "status" field
BulkDeleteDocumentsResponse = Annotated[
    Union[BulkDeleteDocumentsResponse_Success, BulkDeleteDocumentsResponse_Failure],
    Field(discriminator="status"),
]
# TypeAdapter for runtime validation of BulkDeleteDocumentsResponse
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

BulkDeleteDocumentsResponse_adapter: TypeAdapter[Any] = TypeAdapter(
    BulkDeleteDocumentsResponse
)
