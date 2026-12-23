from __future__ import annotations
from typing import List
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Union
from .utils.base_model import BaseModel
from .search_strategy import SearchStrategy


class AgentKnowledgeBaseRagQueryRequestModel(BaseModel):
    """AgentKnowledgeBaseRagQueryRequestModel

    :param strategy: strategy, defaults to None
    :type strategy: SearchStrategy, optional
    :param query: Query to search the knowledge base for. Required for the semantic and keyword strategies., defaults to None
    :type query: str, optional
    :param documents: IDs or names of knowledge base documents or folders. Semantic and keyword search only search these entries; cat reads the single document given; ls lists the single folder given, or the top level of the knowledge base when omitted., defaults to None
    :type documents: List[str], optional
    :param use_agent_defaults: When true (the default), retrieval uses the agent's own RAG settings, reproducing exactly what the agent would retrieve. Set to false to retrieve with neutral default RAG settings instead (the agent's embedding model is always kept, since it determines which vector index exists). Useful for auditing the knowledge base independently of how a particular agent is tuned., defaults to None
    :type use_agent_defaults: bool, optional
    :param max_documents_length: Optional maximum total character length of document chunks returned. Overrides the selected RAG settings for this query only., defaults to None
    :type max_documents_length: int, optional
    :param max_retrieved_rag_chunks_count: Optional maximum number of document chunks retrieved. Overrides the selected RAG settings for this query only., defaults to None
    :type max_retrieved_rag_chunks_count: int, optional
    """

    strategy: Optional[SearchStrategy] = Field(default=None)
    query: Optional[str] = Field(
        default=None,
        description="Query to search the knowledge base for. Required for the semantic and keyword strategies.",
    )
    documents: Optional[List[str]] = Field(
        default=None,
        description="IDs or names of knowledge base documents or folders. Semantic and keyword search only search these entries; cat reads the single document given; ls lists the single folder given, or the top level of the knowledge base when omitted.",
    )
    use_agent_defaults: Optional[bool] = Field(
        default=None,
        description="When true (the default), retrieval uses the agent's own RAG settings, reproducing exactly what the agent would retrieve. Set to false to retrieve with neutral default RAG settings instead (the agent's embedding model is always kept, since it determines which vector index exists). Useful for auditing the knowledge base independently of how a particular agent is tuned.",
    )
    max_documents_length: Optional[int] = Field(
        default=None,
        description="Optional maximum total character length of document chunks returned. Overrides the selected RAG settings for this query only.",
    )
    max_retrieved_rag_chunks_count: Optional[int] = Field(
        default=None,
        description="Optional maximum number of document chunks retrieved. Overrides the selected RAG settings for this query only.",
    )
