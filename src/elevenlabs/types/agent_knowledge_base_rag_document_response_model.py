from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Union
from .utils.base_model import BaseModel
from .content_format import ContentFormat
from .knowledge_base_document_type import KnowledgeBaseDocumentType


class AgentKnowledgeBaseRagDocumentResponseModel(BaseModel):
    """AgentKnowledgeBaseRagDocumentResponseModel

    :param document_id: ID of the knowledge base document.
    :type document_id: str
    :param document_name: Name of the knowledge base document.
    :type document_name: str
    :param source_url: Tracked source URL for URL documents, or null for other document types.
    :type source_url: str
    :param content: Content the agent would read, cut to the maximum documents length. Empty when the document has no extractable content.
    :type content: str
    :param truncated: Whether the content was cut to the maximum documents length.
    :type truncated: bool
    :param content_format: Canonical representation of a knowledge base document's stored content. HTML is the legacy default; documents created before this field existed are interpreted as HTML.
    :type content_format: ContentFormat
    :param document_type: document_type
    :type document_type: KnowledgeBaseDocumentType
    """

    document_id: str = Field(description="ID of the knowledge base document.")
    document_name: str = Field(description="Name of the knowledge base document.")
    source_url: Optional[str] = Field(
        description="Tracked source URL for URL documents, or null for other document types."
    )
    content: str = Field(
        description="Content the agent would read, cut to the maximum documents length. Empty when the document has no extractable content."
    )
    truncated: bool = Field(
        description="Whether the content was cut to the maximum documents length."
    )
    content_format: ContentFormat = Field(
        description="Canonical representation of a knowledge base document's stored content. HTML is the legacy default; documents created before this field existed are interpreted as HTML."
    )
    document_type: KnowledgeBaseDocumentType
