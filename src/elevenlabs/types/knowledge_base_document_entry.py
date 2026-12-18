from __future__ import annotations
import typing
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel

KnowledgeBaseDocumentEntryType = typing.Union[typing.Literal["document"], typing.Any]


class KnowledgeBaseDocumentEntry(BaseModel):
    """KnowledgeBaseDocumentEntry

    :param type: type
    :type type: KnowledgeBaseDocumentEntryType
    :param document_id: document_id
    :type document_id: str
    :param content: content
    :type content: str
    :param truncated: Whether the document was cut to the configured character limit., defaults to None
    :type truncated: bool, optional
    """

    type: KnowledgeBaseDocumentEntryType = Field(default="document")
    document_id: str
    content: str
    truncated: Optional[bool] = Field(
        default=None,
        description="Whether the document was cut to the configured character limit.",
    )
