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


# fernMode variant type for a shared-component member of UpdateDocumentsResponse
class UpdateDocumentsResponse_Url(GetKnowledgeBaseUrlResponseModel):
    type: Literal["url"] = Field(default="url")


# fernMode variant type for a shared-component member of UpdateDocumentsResponse
class UpdateDocumentsResponse_File(GetKnowledgeBaseFileResponseModel):
    type: Literal["file"] = Field(default="file")


# fernMode variant type for a shared-component member of UpdateDocumentsResponse
class UpdateDocumentsResponse_Text(GetKnowledgeBaseTextResponseModel):
    type: Literal["text"] = Field(default="text")


# fernMode variant type for a shared-component member of UpdateDocumentsResponse
class UpdateDocumentsResponse_Folder(GetKnowledgeBaseFolderResponseModel):
    type: Literal["folder"] = Field(default="folder")


# Union type for UpdateDocumentsResponse
# Pydantic selects the member by the value of its "type" field
UpdateDocumentsResponse = Annotated[
    Union[
        UpdateDocumentsResponse_Url,
        UpdateDocumentsResponse_File,
        UpdateDocumentsResponse_Text,
        UpdateDocumentsResponse_Folder,
    ],
    Field(discriminator="type"),
]
# TypeAdapter for runtime validation of UpdateDocumentsResponse
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

UpdateDocumentsResponse_adapter: TypeAdapter[Any] = TypeAdapter(UpdateDocumentsResponse)
