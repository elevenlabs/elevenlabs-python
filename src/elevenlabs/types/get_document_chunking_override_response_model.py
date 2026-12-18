from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Union
from .utils.base_model import BaseModel
from .chunking_override import ChunkingOverride


class GetDocumentChunkingOverrideResponseModel(BaseModel):
    """GetDocumentChunkingOverrideResponseModel

    :param id: ID of the document or folder whose chunking settings were read.
    :type id: str
    :param chunking_override: Override stored directly on this entity. Null means every setting is inherited.
    :type chunking_override: ChunkingOverride
    :param effective_chunking_override: effective_chunking_override
    :type effective_chunking_override: ChunkingOverride
    :param inherited_chunking_override: inherited_chunking_override
    :type inherited_chunking_override: ChunkingOverride
    """

    id: str = Field(
        description="ID of the document or folder whose chunking settings were read."
    )
    chunking_override: ChunkingOverride = Field(
        description="Override stored directly on this entity. Null means every setting is inherited."
    )
    effective_chunking_override: ChunkingOverride
    inherited_chunking_override: ChunkingOverride
