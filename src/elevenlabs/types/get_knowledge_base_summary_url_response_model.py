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
from .knowledge_base_document_metadata_response_model import (
    KnowledgeBaseDocumentMetadataResponseModel,
)
from .document_usage_mode_enum import DocumentUsageModeEnum
from .resource_access_info import ResourceAccessInfo
from .chunking_override import ChunkingOverride
from .knowledge_base_folder_path_segment_summary_response_model import (
    KnowledgeBaseFolderPathSegmentSummaryResponseModel,
)
from .auto_sync_info import AutoSyncInfo
from .dependent_available_agent_identifier import DependentAvailableAgentIdentifier
from .dependent_unknown_agent_identifier import DependentUnknownAgentIdentifier


# fernMode variant type for a shared-component member of GetKnowledgeBaseSummaryUrlResponseModelDependentAgentsItem
class GetKnowledgeBaseSummaryUrlResponseModelDependentAgentsItem_Available(
    DependentAvailableAgentIdentifier
):
    type: Literal["available"] = Field(default="available")


# fernMode variant type for a shared-component member of GetKnowledgeBaseSummaryUrlResponseModelDependentAgentsItem
class GetKnowledgeBaseSummaryUrlResponseModelDependentAgentsItem_Unknown(
    DependentUnknownAgentIdentifier
):
    type: Literal["unknown"] = Field(default="unknown")


# Union type for GetKnowledgeBaseSummaryUrlResponseModelDependentAgentsItem
# Pydantic selects the member by the value of its "type" field
GetKnowledgeBaseSummaryUrlResponseModelDependentAgentsItem = Annotated[
    Union[
        GetKnowledgeBaseSummaryUrlResponseModelDependentAgentsItem_Available,
        GetKnowledgeBaseSummaryUrlResponseModelDependentAgentsItem_Unknown,
    ],
    Field(discriminator="type"),
]
# TypeAdapter for runtime validation of GetKnowledgeBaseSummaryUrlResponseModelDependentAgentsItem
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

GetKnowledgeBaseSummaryUrlResponseModelDependentAgentsItem_adapter: TypeAdapter[Any] = (
    TypeAdapter(GetKnowledgeBaseSummaryUrlResponseModelDependentAgentsItem)
)


GetKnowledgeBaseSummaryUrlResponseModelType = typing.Union[
    typing.Literal["url"], typing.Any
]


class GetKnowledgeBaseSummaryUrlResponseModel(BaseModel):
    """GetKnowledgeBaseSummaryUrlResponseModel

    :param id: id
    :type id: str
    :param name: name
    :type name: str
    :param metadata: metadata
    :type metadata: KnowledgeBaseDocumentMetadataResponseModel
    :param supported_usages: supported_usages
    :type supported_usages: List[DocumentUsageModeEnum]
    :param access_info: access_info
    :type access_info: ResourceAccessInfo
    :param folder_parent_id: The ID of the parent folder, or null if the document is at the root level., defaults to None
    :type folder_parent_id: str, optional
    :param chunking_override: Per-entity RAG chunking override. Null means inherit from ancestors or the embedding model default., defaults to None
    :type chunking_override: ChunkingOverride, optional
    :param folder_path: The folder path segments leading to this entity, from root to parent folder., defaults to None
    :type folder_path: List[KnowledgeBaseFolderPathSegmentSummaryResponseModel], optional
    :param dependent_agents: This field is deprecated, always empty, and will be removed in the future. Use the separate endpoint to get dependent agents instead.
    :type dependent_agents: List[GetKnowledgeBaseSummaryUrlResponseModelDependentAgentsItem]
    :param type: type
    :type type: GetKnowledgeBaseSummaryUrlResponseModelType
    :param url: url
    :type url: str
    :param auto_sync_info: auto_sync_info, defaults to None
    :type auto_sync_info: AutoSyncInfo, optional
    """

    id: str
    name: str
    metadata: KnowledgeBaseDocumentMetadataResponseModel
    supported_usages: List[DocumentUsageModeEnum]
    access_info: ResourceAccessInfo
    folder_parent_id: Optional[str] = Field(
        default=None,
        description="The ID of the parent folder, or null if the document is at the root level.",
    )
    chunking_override: Optional[ChunkingOverride] = Field(
        default=None,
        description="Per-entity RAG chunking override. Null means inherit from ancestors or the embedding model default.",
    )
    folder_path: Optional[List[KnowledgeBaseFolderPathSegmentSummaryResponseModel]] = (
        Field(
            default=None,
            description="The folder path segments leading to this entity, from root to parent folder.",
        )
    )
    dependent_agents: List[
        GetKnowledgeBaseSummaryUrlResponseModelDependentAgentsItem
    ] = Field(
        description="This field is deprecated, always empty, and will be removed in the future. Use the separate endpoint to get dependent agents instead."
    )
    type: GetKnowledgeBaseSummaryUrlResponseModelType = Field(default="url")
    url: str
    auto_sync_info: Optional[AutoSyncInfo] = Field(default=None)
