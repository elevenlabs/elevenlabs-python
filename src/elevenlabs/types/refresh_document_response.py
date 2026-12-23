from __future__ import annotations
from typing import Union
from typing import Any
from typing import Annotated
from pydantic import TypeAdapter
from typing import Literal
from pydantic import Field
from .get_knowledge_base_url_response_model import GetKnowledgeBaseUrlResponseModel
from .get_knowledge_base_file_response_model import GetKnowledgeBaseFileResponseModel
from .get_knowledge_base_text_response_model import GetKnowledgeBaseTextResponseModel
from .get_knowledge_base_folder_response_model import (
    GetKnowledgeBaseFolderResponseModel,
)


# fernMode variant type for a shared-component member of RefreshDocumentResponse
class RefreshDocumentResponse_Url(GetKnowledgeBaseUrlResponseModel):
    type: Literal["url"] = Field(default="url")


# fernMode variant type for a shared-component member of RefreshDocumentResponse
class RefreshDocumentResponse_File(GetKnowledgeBaseFileResponseModel):
    type: Literal["file"] = Field(default="file")


# fernMode variant type for a shared-component member of RefreshDocumentResponse
class RefreshDocumentResponse_Text(GetKnowledgeBaseTextResponseModel):
    type: Literal["text"] = Field(default="text")


# fernMode variant type for a shared-component member of RefreshDocumentResponse
class RefreshDocumentResponse_Folder(GetKnowledgeBaseFolderResponseModel):
    type: Literal["folder"] = Field(default="folder")


# Union type for RefreshDocumentResponse
# Pydantic selects the member by the value of its "type" field
RefreshDocumentResponse = Annotated[
    Union[
        RefreshDocumentResponse_Url,
        RefreshDocumentResponse_File,
        RefreshDocumentResponse_Text,
        RefreshDocumentResponse_Folder,
    ],
    Field(discriminator="type"),
]
# TypeAdapter for runtime validation of RefreshDocumentResponse
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

RefreshDocumentResponse_adapter: TypeAdapter[Any] = TypeAdapter(RefreshDocumentResponse)
