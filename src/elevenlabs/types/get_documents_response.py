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


# fernMode variant type for a shared-component member of GetDocumentsResponse
class GetDocumentsResponse_Url(GetKnowledgeBaseUrlResponseModel):
    type: Literal["url"] = Field(default="url")


# fernMode variant type for a shared-component member of GetDocumentsResponse
class GetDocumentsResponse_File(GetKnowledgeBaseFileResponseModel):
    type: Literal["file"] = Field(default="file")


# fernMode variant type for a shared-component member of GetDocumentsResponse
class GetDocumentsResponse_Text(GetKnowledgeBaseTextResponseModel):
    type: Literal["text"] = Field(default="text")


# fernMode variant type for a shared-component member of GetDocumentsResponse
class GetDocumentsResponse_Folder(GetKnowledgeBaseFolderResponseModel):
    type: Literal["folder"] = Field(default="folder")


# Union type for GetDocumentsResponse
# Pydantic selects the member by the value of its "type" field
GetDocumentsResponse = Annotated[
    Union[
        GetDocumentsResponse_Url,
        GetDocumentsResponse_File,
        GetDocumentsResponse_Text,
        GetDocumentsResponse_Folder,
    ],
    Field(discriminator="type"),
]
# TypeAdapter for runtime validation of GetDocumentsResponse
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

GetDocumentsResponse_adapter: TypeAdapter[Any] = TypeAdapter(GetDocumentsResponse)
