from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Union
from .utils.base_model import BaseModel
from .content_format import ContentFormat
from .knowledge_base_document_type import KnowledgeBaseDocumentType


class AgentKnowledgeBaseRagChunkResponseModel(BaseModel):
    """AgentKnowledgeBaseRagChunkResponseModel

    :param document_id: ID of the source knowledge base document.
    :type document_id: str
    :param document_name: Name of the source knowledge base document.
    :type document_name: str
    :param source_url: Tracked source URL for URL documents, or null for other document types.
    :type source_url: str
    :param chunk_id: ID of the retrieved chunk.
    :type chunk_id: str
    :param text: Text content of the retrieved chunk.
    :type text: str
    :param vector_distance: Similarity distance when exposed by the retrieval strategy.
    :type vector_distance: float
    :param content_format: Canonical representation of a knowledge base document's stored content. HTML is the legacy default; documents created before this field existed are interpreted as HTML.
    :type content_format: ContentFormat
    :param document_type: document_type
    :type document_type: KnowledgeBaseDocumentType
    """

    document_id: str = Field(description="ID of the source knowledge base document.")
    document_name: str = Field(
        description="Name of the source knowledge base document."
    )
    source_url: Optional[str] = Field(
        description="Tracked source URL for URL documents, or null for other document types."
    )
    chunk_id: str = Field(description="ID of the retrieved chunk.")
    text: str = Field(description="Text content of the retrieved chunk.")
    vector_distance: Optional[float] = Field(
        description="Similarity distance when exposed by the retrieval strategy."
    )
    content_format: ContentFormat = Field(
        description="Canonical representation of a knowledge base document's stored content. HTML is the legacy default; documents created before this field existed are interpreted as HTML."
    )
    document_type: KnowledgeBaseDocumentType
