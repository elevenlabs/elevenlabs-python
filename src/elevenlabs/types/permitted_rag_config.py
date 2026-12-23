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

# Union type for PermittedRagConfigEnabled
# Pydantic will attempt to validate against each type in order
PermittedRagConfigEnabled = Union[bool, Withheld]
# TypeAdapter for runtime validation of PermittedRagConfigEnabled
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

PermittedRagConfigEnabled_adapter: TypeAdapter[Any] = TypeAdapter(
    PermittedRagConfigEnabled
)


# Union type for PermittedRagConfigEmbeddingModel
# Pydantic will attempt to validate against each type in order
PermittedRagConfigEmbeddingModel = Union[str, Withheld]
# TypeAdapter for runtime validation of PermittedRagConfigEmbeddingModel
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

PermittedRagConfigEmbeddingModel_adapter: TypeAdapter[Any] = TypeAdapter(
    PermittedRagConfigEmbeddingModel
)


# Union type for PermittedRagConfigMaxVectorDistance
# Pydantic will attempt to validate against each type in order
PermittedRagConfigMaxVectorDistance = Union[float, Withheld]
# TypeAdapter for runtime validation of PermittedRagConfigMaxVectorDistance
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

PermittedRagConfigMaxVectorDistance_adapter: TypeAdapter[Any] = TypeAdapter(
    PermittedRagConfigMaxVectorDistance
)


# Union type for PermittedRagConfigMaxDocumentsLength
# Pydantic will attempt to validate against each type in order
PermittedRagConfigMaxDocumentsLength = Union[int, Withheld]
# TypeAdapter for runtime validation of PermittedRagConfigMaxDocumentsLength
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

PermittedRagConfigMaxDocumentsLength_adapter: TypeAdapter[Any] = TypeAdapter(
    PermittedRagConfigMaxDocumentsLength
)


# Union type for PermittedRagConfigMaxRetrievedRagChunksCount
# Pydantic will attempt to validate against each type in order
PermittedRagConfigMaxRetrievedRagChunksCount = Union[int, Withheld]
# TypeAdapter for runtime validation of PermittedRagConfigMaxRetrievedRagChunksCount
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

PermittedRagConfigMaxRetrievedRagChunksCount_adapter: TypeAdapter[Any] = TypeAdapter(
    PermittedRagConfigMaxRetrievedRagChunksCount
)


# Union type for PermittedRagConfigNumCandidates
# Pydantic will attempt to validate against each type in order
PermittedRagConfigNumCandidates = Union[int, Withheld]
# TypeAdapter for runtime validation of PermittedRagConfigNumCandidates
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

PermittedRagConfigNumCandidates_adapter: TypeAdapter[Any] = TypeAdapter(
    PermittedRagConfigNumCandidates
)


# Union type for PermittedRagConfigQueryRewritePromptOverride
# Pydantic will attempt to validate against each type in order
PermittedRagConfigQueryRewritePromptOverride = Union[str, Withheld]
# TypeAdapter for runtime validation of PermittedRagConfigQueryRewritePromptOverride
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

PermittedRagConfigQueryRewritePromptOverride_adapter: TypeAdapter[Any] = TypeAdapter(
    PermittedRagConfigQueryRewritePromptOverride
)


# Union type for PermittedRagConfigKnowledgeBaseToolInfo
# Pydantic will attempt to validate against each type in order
PermittedRagConfigKnowledgeBaseToolInfo = Union[KnowledgeBaseToolInfo, Withheld]
# TypeAdapter for runtime validation of PermittedRagConfigKnowledgeBaseToolInfo
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

PermittedRagConfigKnowledgeBaseToolInfo_adapter: TypeAdapter[Any] = TypeAdapter(
    PermittedRagConfigKnowledgeBaseToolInfo
)


# Union type for PermittedRagConfigIncludeSourceUrls
# Pydantic will attempt to validate against each type in order
PermittedRagConfigIncludeSourceUrls = Union[bool, Withheld]
# TypeAdapter for runtime validation of PermittedRagConfigIncludeSourceUrls
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

PermittedRagConfigIncludeSourceUrls_adapter: TypeAdapter[Any] = TypeAdapter(
    PermittedRagConfigIncludeSourceUrls
)


class PermittedRagConfig(BaseModel):
    """PermittedRagConfig

    :param enabled: enabled, defaults to None
    :type enabled: PermittedRagConfigEnabled, optional
    :param embedding_model: embedding_model, defaults to None
    :type embedding_model: PermittedRagConfigEmbeddingModel, optional
    :param max_vector_distance: Maximum vector distance of retrieved chunks., defaults to None
    :type max_vector_distance: PermittedRagConfigMaxVectorDistance, optional
    :param max_documents_length: Maximum total length of document chunks retrieved from RAG., defaults to None
    :type max_documents_length: PermittedRagConfigMaxDocumentsLength, optional
    :param max_retrieved_rag_chunks_count: Maximum number of RAG document chunks to initially retrieve from the vector store. These are then further filtered by vector distance and total length., defaults to None
    :type max_retrieved_rag_chunks_count: PermittedRagConfigMaxRetrievedRagChunksCount, optional
    :param num_candidates: Number of candidates evaluated in ANN vector search. Higher number means better results, but higher latency. Minimum recommended value is 100. If disabled, the default value is used., defaults to None
    :type num_candidates: PermittedRagConfigNumCandidates, optional
    :param query_rewrite_prompt_override: Custom prompt for rewriting user queries before RAG retrieval. The conversation history will be automatically appended at the end. If not set, the default prompt will be used., defaults to None
    :type query_rewrite_prompt_override: PermittedRagConfigQueryRewritePromptOverride, optional
    :param knowledge_base_tool_info: When set, the agent uses the knowledge_base tool instead of the legacy knowledge_base_rag tool. None means the agent is not opted in., defaults to None
    :type knowledge_base_tool_info: PermittedRagConfigKnowledgeBaseToolInfo, optional
    :param include_source_urls: When true, knowledge base content keeps its markdown links, and retrieved chunks from URL-sourced documents are annotated with the canonical page URL so the agent can cite it. When false, markdown links are replaced by their text., defaults to None
    :type include_source_urls: PermittedRagConfigIncludeSourceUrls, optional
    """

    enabled: Optional[PermittedRagConfigEnabled] = Field(default=None)
    embedding_model: Optional[PermittedRagConfigEmbeddingModel] = Field(default=None)
    max_vector_distance: Optional[PermittedRagConfigMaxVectorDistance] = Field(
        default=None, description="Maximum vector distance of retrieved chunks."
    )
    max_documents_length: Optional[PermittedRagConfigMaxDocumentsLength] = Field(
        default=None,
        description="Maximum total length of document chunks retrieved from RAG.",
    )
    max_retrieved_rag_chunks_count: Optional[
        PermittedRagConfigMaxRetrievedRagChunksCount
    ] = Field(
        default=None,
        description="Maximum number of RAG document chunks to initially retrieve from the vector store. These are then further filtered by vector distance and total length.",
    )
    num_candidates: Optional[PermittedRagConfigNumCandidates] = Field(
        default=None,
        description="Number of candidates evaluated in ANN vector search. Higher number means better results, but higher latency. Minimum recommended value is 100. If disabled, the default value is used.",
    )
    query_rewrite_prompt_override: Optional[
        PermittedRagConfigQueryRewritePromptOverride
    ] = Field(
        default=None,
        description="Custom prompt for rewriting user queries before RAG retrieval. The conversation history will be automatically appended at the end. If not set, the default prompt will be used.",
    )
    knowledge_base_tool_info: Optional[PermittedRagConfigKnowledgeBaseToolInfo] = Field(
        default=None,
        description="When set, the agent uses the knowledge_base tool instead of the legacy knowledge_base_rag tool. None means the agent is not opted in.",
    )
    include_source_urls: Optional[PermittedRagConfigIncludeSourceUrls] = Field(
        default=None,
        description="When true, knowledge base content keeps its markdown links, and retrieved chunks from URL-sourced documents are annotated with the canonical page URL so the agent can cite it. When false, markdown links are replaced by their text.",
    )
