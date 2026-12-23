from __future__ import annotations
from typing import Union
from typing import Any
from typing import Annotated
from pydantic import TypeAdapter
from typing import Literal
from pydantic import Field
from .rag_index_batch_successful_response_model import (
    RagIndexBatchSuccessfulResponseModel,
)
from .batch_failure_response_model import BatchFailureResponseModel


# fernMode variant type for a shared-component member of GetOrCreateRagIndexesKnowledgeBaseResponse
class GetOrCreateRagIndexesKnowledgeBaseResponse_Success(
    RagIndexBatchSuccessfulResponseModel
):
    status: Literal["success"] = Field(default="success")


# fernMode variant type for a shared-component member of GetOrCreateRagIndexesKnowledgeBaseResponse
class GetOrCreateRagIndexesKnowledgeBaseResponse_Failure(BatchFailureResponseModel):
    status: Literal["failure"] = Field(default="failure")


# Union type for GetOrCreateRagIndexesKnowledgeBaseResponse
# Pydantic selects the member by the value of its "status" field
GetOrCreateRagIndexesKnowledgeBaseResponse = Annotated[
    Union[
        GetOrCreateRagIndexesKnowledgeBaseResponse_Success,
        GetOrCreateRagIndexesKnowledgeBaseResponse_Failure,
    ],
    Field(discriminator="status"),
]
# TypeAdapter for runtime validation of GetOrCreateRagIndexesKnowledgeBaseResponse
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

GetOrCreateRagIndexesKnowledgeBaseResponse_adapter: TypeAdapter[Any] = TypeAdapter(
    GetOrCreateRagIndexesKnowledgeBaseResponse
)
