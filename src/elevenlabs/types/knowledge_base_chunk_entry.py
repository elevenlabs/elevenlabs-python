from __future__ import annotations
import typing
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Union
from .utils.base_model import BaseModel

KnowledgeBaseChunkEntryType = typing.Union[typing.Literal["chunk"], typing.Any]


class KnowledgeBaseChunkEntry(BaseModel):
    """KnowledgeBaseChunkEntry

    :param type: type
    :type type: KnowledgeBaseChunkEntryType
    :param document_id: document_id
    :type document_id: str
    :param content: content
    :type content: str
    :param source_url: source_url, defaults to None
    :type source_url: str, optional
    """

    type: KnowledgeBaseChunkEntryType = Field(default="chunk")
    document_id: str
    content: str
    source_url: Optional[str] = Field(default=None)
