from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Union
from .utils.base_model import BaseModel
from .chunking_override import ChunkingOverride


class UpdateDocumentChunkingOverrideResponseModel(BaseModel):
    """UpdateDocumentChunkingOverrideResponseModel

    :param id: ID of the document or folder whose chunking override was updated.
    :type id: str
    :param chunking_override: The resulting chunking override. Null means the entity inherits from ancestors or the embedding model default.
    :type chunking_override: ChunkingOverride
    :param reindex_queued: Whether the effective configuration changed and background reindexing was queued.
    :type reindex_queued: bool
    """

    id: str = Field(
        description="ID of the document or folder whose chunking override was updated."
    )
    chunking_override: ChunkingOverride = Field(
        description="The resulting chunking override. Null means the entity inherits from ancestors or the embedding model default."
    )
    reindex_queued: bool = Field(
        description="Whether the effective configuration changed and background reindexing was queued."
    )
