from __future__ import annotations
import typing
from typing import Union
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Annotated
from pydantic import TypeAdapter
from typing import Literal
from .utils.base_model import BaseModel
from .get_knowledge_base_summary_url_response_model import (
    GetKnowledgeBaseSummaryUrlResponseModel,
)
from .get_knowledge_base_summary_file_response_model import (
    GetKnowledgeBaseSummaryFileResponseModel,
)
from .get_knowledge_base_summary_text_response_model import (
    GetKnowledgeBaseSummaryTextResponseModel,
)
from .get_knowledge_base_summary_folder_response_model import (
    GetKnowledgeBaseSummaryFolderResponseModel,
)

KnowledgeBaseSummaryBatchSuccessfulResponseModelStatus = typing.Union[
    typing.Literal["success"], typing.Any
]


# fernMode variant type for a shared-component member of KnowledgeBaseSummaryBatchSuccessfulResponseModelData
class KnowledgeBaseSummaryBatchSuccessfulResponseModelData_Url(
    GetKnowledgeBaseSummaryUrlResponseModel
):
    type: Literal["url"] = Field(default="url")


# fernMode variant type for a shared-component member of KnowledgeBaseSummaryBatchSuccessfulResponseModelData
class KnowledgeBaseSummaryBatchSuccessfulResponseModelData_File(
    GetKnowledgeBaseSummaryFileResponseModel
):
    type: Literal["file"] = Field(default="file")


# fernMode variant type for a shared-component member of KnowledgeBaseSummaryBatchSuccessfulResponseModelData
class KnowledgeBaseSummaryBatchSuccessfulResponseModelData_Text(
    GetKnowledgeBaseSummaryTextResponseModel
):
    type: Literal["text"] = Field(default="text")


# fernMode variant type for a shared-component member of KnowledgeBaseSummaryBatchSuccessfulResponseModelData
class KnowledgeBaseSummaryBatchSuccessfulResponseModelData_Folder(
    GetKnowledgeBaseSummaryFolderResponseModel
):
    type: Literal["folder"] = Field(default="folder")


# Union type for KnowledgeBaseSummaryBatchSuccessfulResponseModelData
# Pydantic selects the member by the value of its "type" field
KnowledgeBaseSummaryBatchSuccessfulResponseModelData = Annotated[
    Union[
        KnowledgeBaseSummaryBatchSuccessfulResponseModelData_Url,
        KnowledgeBaseSummaryBatchSuccessfulResponseModelData_File,
        KnowledgeBaseSummaryBatchSuccessfulResponseModelData_Text,
        KnowledgeBaseSummaryBatchSuccessfulResponseModelData_Folder,
    ],
    Field(discriminator="type"),
]
# TypeAdapter for runtime validation of KnowledgeBaseSummaryBatchSuccessfulResponseModelData
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

KnowledgeBaseSummaryBatchSuccessfulResponseModelData_adapter: TypeAdapter[Any] = (
    TypeAdapter(KnowledgeBaseSummaryBatchSuccessfulResponseModelData)
)


class KnowledgeBaseSummaryBatchSuccessfulResponseModel(BaseModel):
    """KnowledgeBaseSummaryBatchSuccessfulResponseModel

    :param status: status
    :type status: KnowledgeBaseSummaryBatchSuccessfulResponseModelStatus
    :param data: data
    :type data: KnowledgeBaseSummaryBatchSuccessfulResponseModelData
    """

    status: KnowledgeBaseSummaryBatchSuccessfulResponseModelStatus = Field(
        default="success"
    )
    data: KnowledgeBaseSummaryBatchSuccessfulResponseModelData
