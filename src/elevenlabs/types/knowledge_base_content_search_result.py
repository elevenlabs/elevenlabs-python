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
from .search_highlight_segment import SearchHighlightSegment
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


# fernMode variant type for a shared-component member of KnowledgeBaseContentSearchResultDocument
class KnowledgeBaseContentSearchResultDocument_Url(
    GetKnowledgeBaseSummaryUrlResponseModel
):
    type: Literal["url"] = Field(default="url")


# fernMode variant type for a shared-component member of KnowledgeBaseContentSearchResultDocument
class KnowledgeBaseContentSearchResultDocument_File(
    GetKnowledgeBaseSummaryFileResponseModel
):
    type: Literal["file"] = Field(default="file")


# fernMode variant type for a shared-component member of KnowledgeBaseContentSearchResultDocument
class KnowledgeBaseContentSearchResultDocument_Text(
    GetKnowledgeBaseSummaryTextResponseModel
):
    type: Literal["text"] = Field(default="text")


# fernMode variant type for a shared-component member of KnowledgeBaseContentSearchResultDocument
class KnowledgeBaseContentSearchResultDocument_Folder(
    GetKnowledgeBaseSummaryFolderResponseModel
):
    type: Literal["folder"] = Field(default="folder")


# Union type for KnowledgeBaseContentSearchResultDocument
# Pydantic selects the member by the value of its "type" field
KnowledgeBaseContentSearchResultDocument = Annotated[
    Union[
        KnowledgeBaseContentSearchResultDocument_Url,
        KnowledgeBaseContentSearchResultDocument_File,
        KnowledgeBaseContentSearchResultDocument_Text,
        KnowledgeBaseContentSearchResultDocument_Folder,
    ],
    Field(discriminator="type"),
]
# TypeAdapter for runtime validation of KnowledgeBaseContentSearchResultDocument
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

KnowledgeBaseContentSearchResultDocument_adapter: TypeAdapter[Any] = TypeAdapter(
    KnowledgeBaseContentSearchResultDocument
)


class KnowledgeBaseContentSearchResult(BaseModel):
    """KnowledgeBaseContentSearchResult

    :param document: document
    :type document: KnowledgeBaseContentSearchResultDocument
    :param search_snippet: search_snippet, defaults to None
    :type search_snippet: List[SearchHighlightSegment], optional
    :param score: score
    :type score: float
    """

    document: KnowledgeBaseContentSearchResultDocument
    search_snippet: Optional[List[SearchHighlightSegment]] = Field(default=None)
    score: float
