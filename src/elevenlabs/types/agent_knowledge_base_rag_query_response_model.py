from __future__ import annotations
from typing import List
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Union
from .utils.base_model import BaseModel
from .search_strategy import SearchStrategy
from .agent_knowledge_base_rag_chunk_response_model import (
    AgentKnowledgeBaseRagChunkResponseModel,
)
from .agent_knowledge_base_rag_document_response_model import (
    AgentKnowledgeBaseRagDocumentResponseModel,
)
from .agent_knowledge_base_rag_listing_response_model import (
    AgentKnowledgeBaseRagListingResponseModel,
)


class AgentKnowledgeBaseRagQueryResponseModel(BaseModel):
    """AgentKnowledgeBaseRagQueryResponseModel

    :param strategy: strategy
    :type strategy: SearchStrategy
    :param retrieval_query: Raw query used for retrieval (echoes the request query), or null for the cat and ls strategies.
    :type retrieval_query: str
    :param chunks: Ranked chunks the agent would retrieve with semantic or keyword search, after distance and length filtering. Empty for the cat and ls strategies.
    :type chunks: List[AgentKnowledgeBaseRagChunkResponseModel]
    :param document: Document read by the cat strategy, or null when the reference matched no document or another strategy ran., defaults to None
    :type document: AgentKnowledgeBaseRagDocumentResponseModel, optional
    :param listing: Entries listed by the ls strategy, or null when the reference matched nothing or another strategy ran., defaults to None
    :type listing: AgentKnowledgeBaseRagListingResponseModel, optional
    """

    strategy: SearchStrategy
    retrieval_query: Optional[str] = Field(
        description="Raw query used for retrieval (echoes the request query), or null for the cat and ls strategies."
    )
    chunks: List[AgentKnowledgeBaseRagChunkResponseModel] = Field(
        description="Ranked chunks the agent would retrieve with semantic or keyword search, after distance and length filtering. Empty for the cat and ls strategies."
    )
    document: Optional[AgentKnowledgeBaseRagDocumentResponseModel] = Field(
        default=None,
        description="Document read by the cat strategy, or null when the reference matched no document or another strategy ran.",
    )
    listing: Optional[AgentKnowledgeBaseRagListingResponseModel] = Field(
        default=None,
        description="Entries listed by the ls strategy, or null when the reference matched nothing or another strategy ran.",
    )
