from __future__ import annotations
from typing import Union
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Annotated
from pydantic import TypeAdapter
from .utils.base_model import BaseModel
from .withheld import Withheld
from .embedding_model_enum import EmbeddingModelEnum
from .knowledge_base_tool_info import KnowledgeBaseToolInfo

# Union type for PermittedRagConfigWorkflowOverrideEnabled
# Pydantic will attempt to validate against each type in order
PermittedRagConfigWorkflowOverrideEnabled = Union[bool, Withheld]
# TypeAdapter for runtime validation of PermittedRagConfigWorkflowOverrideEnabled
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

PermittedRagConfigWorkflowOverrideEnabled_adapter: TypeAdapter[Any] = TypeAdapter(
    PermittedRagConfigWorkflowOverrideEnabled
)


# Union type for PermittedRagConfigWorkflowOverrideEmbeddingModel
# Pydantic will attempt to validate against each type in order
PermittedRagConfigWorkflowOverrideEmbeddingModel = Union[str, Withheld]
# TypeAdapter for runtime validation of PermittedRagConfigWorkflowOverrideEmbeddingModel
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

PermittedRagConfigWorkflowOverrideEmbeddingModel_adapter: TypeAdapter[Any] = (
    TypeAdapter(PermittedRagConfigWorkflowOverrideEmbeddingModel)
)


# Union type for PermittedRagConfigWorkflowOverrideMaxVectorDistance
# Pydantic will attempt to validate against each type in order
PermittedRagConfigWorkflowOverrideMaxVectorDistance = Union[float, Withheld]
# TypeAdapter for runtime validation of PermittedRagConfigWorkflowOverrideMaxVectorDistance
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

PermittedRagConfigWorkflowOverrideMaxVectorDistance_adapter: TypeAdapter[Any] = (
    TypeAdapter(PermittedRagConfigWorkflowOverrideMaxVectorDistance)
)


# Union type for PermittedRagConfigWorkflowOverrideMaxDocumentsLength
# Pydantic will attempt to validate against each type in order
PermittedRagConfigWorkflowOverrideMaxDocumentsLength = Union[int, Withheld]
# TypeAdapter for runtime validation of PermittedRagConfigWorkflowOverrideMaxDocumentsLength
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

PermittedRagConfigWorkflowOverrideMaxDocumentsLength_adapter: TypeAdapter[Any] = (
    TypeAdapter(PermittedRagConfigWorkflowOverrideMaxDocumentsLength)
)


# Union type for PermittedRagConfigWorkflowOverrideMaxRetrievedRagChunksCount
# Pydantic will attempt to validate against each type in order
PermittedRagConfigWorkflowOverrideMaxRetrievedRagChunksCount = Union[int, Withheld]
# TypeAdapter for runtime validation of PermittedRagConfigWorkflowOverrideMaxRetrievedRagChunksCount
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

PermittedRagConfigWorkflowOverrideMaxRetrievedRagChunksCount_adapter: TypeAdapter[
    Any
] = TypeAdapter(PermittedRagConfigWorkflowOverrideMaxRetrievedRagChunksCount)


# Union type for PermittedRagConfigWorkflowOverrideNumCandidates
# Pydantic will attempt to validate against each type in order
PermittedRagConfigWorkflowOverrideNumCandidates = Union[int, Withheld]
# TypeAdapter for runtime validation of PermittedRagConfigWorkflowOverrideNumCandidates
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

PermittedRagConfigWorkflowOverrideNumCandidates_adapter: TypeAdapter[Any] = TypeAdapter(
    PermittedRagConfigWorkflowOverrideNumCandidates
)


# Union type for PermittedRagConfigWorkflowOverrideQueryRewritePromptOverride
# Pydantic will attempt to validate against each type in order
PermittedRagConfigWorkflowOverrideQueryRewritePromptOverride = Union[str, Withheld]
# TypeAdapter for runtime validation of PermittedRagConfigWorkflowOverrideQueryRewritePromptOverride
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

PermittedRagConfigWorkflowOverrideQueryRewritePromptOverride_adapter: TypeAdapter[
    Any
] = TypeAdapter(PermittedRagConfigWorkflowOverrideQueryRewritePromptOverride)


# Union type for PermittedRagConfigWorkflowOverrideKnowledgeBaseToolInfo
# Pydantic will attempt to validate against each type in order
PermittedRagConfigWorkflowOverrideKnowledgeBaseToolInfo = Union[
    KnowledgeBaseToolInfo, Withheld
]
# TypeAdapter for runtime validation of PermittedRagConfigWorkflowOverrideKnowledgeBaseToolInfo
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

PermittedRagConfigWorkflowOverrideKnowledgeBaseToolInfo_adapter: TypeAdapter[Any] = (
    TypeAdapter(PermittedRagConfigWorkflowOverrideKnowledgeBaseToolInfo)
)


# Union type for PermittedRagConfigWorkflowOverrideIncludeSourceUrls
# Pydantic will attempt to validate against each type in order
PermittedRagConfigWorkflowOverrideIncludeSourceUrls = Union[bool, Withheld]
# TypeAdapter for runtime validation of PermittedRagConfigWorkflowOverrideIncludeSourceUrls
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

PermittedRagConfigWorkflowOverrideIncludeSourceUrls_adapter: TypeAdapter[Any] = (
    TypeAdapter(PermittedRagConfigWorkflowOverrideIncludeSourceUrls)
)


class PermittedRagConfigWorkflowOverride(BaseModel):
    """PermittedRagConfigWorkflowOverride

    :param enabled: enabled, defaults to None
    :type enabled: PermittedRagConfigWorkflowOverrideEnabled, optional
    :param embedding_model: embedding_model, defaults to None
    :type embedding_model: PermittedRagConfigWorkflowOverrideEmbeddingModel, optional
    :param max_vector_distance: Maximum vector distance of retrieved chunks., defaults to None
    :type max_vector_distance: PermittedRagConfigWorkflowOverrideMaxVectorDistance, optional
    :param max_documents_length: Maximum total length of document chunks retrieved from RAG., defaults to None
    :type max_documents_length: PermittedRagConfigWorkflowOverrideMaxDocumentsLength, optional
    :param max_retrieved_rag_chunks_count: Maximum number of RAG document chunks to initially retrieve from the vector store. These are then further filtered by vector distance and total length., defaults to None
    :type max_retrieved_rag_chunks_count: PermittedRagConfigWorkflowOverrideMaxRetrievedRagChunksCount, optional
    :param num_candidates: Number of candidates evaluated in ANN vector search. Higher number means better results, but higher latency. Minimum recommended value is 100. If disabled, the default value is used., defaults to None
    :type num_candidates: PermittedRagConfigWorkflowOverrideNumCandidates, optional
    :param query_rewrite_prompt_override: Custom prompt for rewriting user queries before RAG retrieval. The conversation history will be automatically appended at the end. If not set, the default prompt will be used., defaults to None
    :type query_rewrite_prompt_override: PermittedRagConfigWorkflowOverrideQueryRewritePromptOverride, optional
    :param knowledge_base_tool_info: When set, the agent uses the knowledge_base tool instead of the legacy knowledge_base_rag tool. None means the agent is not opted in., defaults to None
    :type knowledge_base_tool_info: PermittedRagConfigWorkflowOverrideKnowledgeBaseToolInfo, optional
    :param include_source_urls: When true, knowledge base content keeps its markdown links, and retrieved chunks from URL-sourced documents are annotated with the canonical page URL so the agent can cite it. When false, markdown links are replaced by their text., defaults to None
    :type include_source_urls: PermittedRagConfigWorkflowOverrideIncludeSourceUrls, optional
    """

    enabled: Optional[PermittedRagConfigWorkflowOverrideEnabled] = Field(default=None)
    embedding_model: Optional[PermittedRagConfigWorkflowOverrideEmbeddingModel] = Field(
        default=None
    )
    max_vector_distance: Optional[
        PermittedRagConfigWorkflowOverrideMaxVectorDistance
    ] = Field(default=None, description="Maximum vector distance of retrieved chunks.")
    max_documents_length: Optional[
        PermittedRagConfigWorkflowOverrideMaxDocumentsLength
    ] = Field(
        default=None,
        description="Maximum total length of document chunks retrieved from RAG.",
    )
    max_retrieved_rag_chunks_count: Optional[
        PermittedRagConfigWorkflowOverrideMaxRetrievedRagChunksCount
    ] = Field(
        default=None,
        description="Maximum number of RAG document chunks to initially retrieve from the vector store. These are then further filtered by vector distance and total length.",
    )
    num_candidates: Optional[PermittedRagConfigWorkflowOverrideNumCandidates] = Field(
        default=None,
        description="Number of candidates evaluated in ANN vector search. Higher number means better results, but higher latency. Minimum recommended value is 100. If disabled, the default value is used.",
    )
    query_rewrite_prompt_override: Optional[
        PermittedRagConfigWorkflowOverrideQueryRewritePromptOverride
    ] = Field(
        default=None,
        description="Custom prompt for rewriting user queries before RAG retrieval. The conversation history will be automatically appended at the end. If not set, the default prompt will be used.",
    )
    knowledge_base_tool_info: Optional[
        PermittedRagConfigWorkflowOverrideKnowledgeBaseToolInfo
    ] = Field(
        default=None,
        description="When set, the agent uses the knowledge_base tool instead of the legacy knowledge_base_rag tool. None means the agent is not opted in.",
    )
    include_source_urls: Optional[
        PermittedRagConfigWorkflowOverrideIncludeSourceUrls
    ] = Field(
        default=None,
        description="When true, knowledge base content keeps its markdown links, and retrieved chunks from URL-sourced documents are annotated with the canonical page URL so the agent can cite it. When false, markdown links are replaced by their text.",
    )
