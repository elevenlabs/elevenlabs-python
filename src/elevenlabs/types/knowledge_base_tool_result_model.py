from __future__ import annotations
import typing
from typing import Union
from typing import List
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Annotated
from pydantic import TypeAdapter
from typing import Literal
from .utils.base_model import BaseModel
from .knowledge_base_tool_status import KnowledgeBaseToolStatus
from .knowledge_base_document_entry import KnowledgeBaseDocumentEntry
from .knowledge_base_chunk_entry import KnowledgeBaseChunkEntry

KnowledgeBaseToolResultModelResultType = typing.Union[
    typing.Literal["knowledge_base_success"], typing.Any
]


# fernMode variant type for a shared-component member of KnowledgeBaseToolResultModelEntriesItem
class KnowledgeBaseToolResultModelEntriesItem_Document(KnowledgeBaseDocumentEntry):
    type: Literal["document"] = Field(default="document")


# fernMode variant type for a shared-component member of KnowledgeBaseToolResultModelEntriesItem
class KnowledgeBaseToolResultModelEntriesItem_Chunk(KnowledgeBaseChunkEntry):
    type: Literal["chunk"] = Field(default="chunk")


# Union type for KnowledgeBaseToolResultModelEntriesItem
# Pydantic selects the member by the value of its "type" field
KnowledgeBaseToolResultModelEntriesItem = Annotated[
    Union[
        KnowledgeBaseToolResultModelEntriesItem_Document,
        KnowledgeBaseToolResultModelEntriesItem_Chunk,
    ],
    Field(discriminator="type"),
]
# TypeAdapter for runtime validation of KnowledgeBaseToolResultModelEntriesItem
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

KnowledgeBaseToolResultModelEntriesItem_adapter: TypeAdapter[Any] = TypeAdapter(
    KnowledgeBaseToolResultModelEntriesItem
)


class KnowledgeBaseToolResultModel(BaseModel):
    """KnowledgeBaseToolResultModel

    :param result_type: result_type, defaults to None
    :type result_type: KnowledgeBaseToolResultModelResultType, optional
    :param status: status, defaults to None
    :type status: KnowledgeBaseToolStatus, optional
    :param chunk_count: chunk_count, defaults to None
    :type chunk_count: int, optional
    :param message: message, defaults to None
    :type message: str, optional
    :param entries: Document content returned by the cat and keyword strategies., defaults to None
    :type entries: List[KnowledgeBaseToolResultModelEntriesItem], optional
    """

    result_type: Optional[KnowledgeBaseToolResultModelResultType] = Field(default=None)
    status: Optional[KnowledgeBaseToolStatus] = Field(default=None)
    chunk_count: Optional[int] = Field(default=None)
    message: Optional[str] = Field(default=None)
    entries: Optional[List[KnowledgeBaseToolResultModelEntriesItem]] = Field(
        default=None,
        description="Document content returned by the cat and keyword strategies.",
    )
