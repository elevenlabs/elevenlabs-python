from __future__ import annotations
from typing import List
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel
from .agent_knowledge_base_rag_listing_entry_response_model import (
    AgentKnowledgeBaseRagListingEntryResponseModel,
)


class AgentKnowledgeBaseRagListingResponseModel(BaseModel):
    """AgentKnowledgeBaseRagListingResponseModel

    :param entries: Entries the agent would be shown, folders first and then by name. Large folders are cut to the number of entries the agent is shown.
    :type entries: List[AgentKnowledgeBaseRagListingEntryResponseModel]
    :param total_count: Number of entries in the listed folder, including any not returned.
    :type total_count: int
    """

    entries: List[AgentKnowledgeBaseRagListingEntryResponseModel] = Field(
        description="Entries the agent would be shown, folders first and then by name. Large folders are cut to the number of entries the agent is shown."
    )
    total_count: int = Field(
        description="Number of entries in the listed folder, including any not returned."
    )
