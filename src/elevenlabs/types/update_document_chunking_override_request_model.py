from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Union
from .utils.base_model import BaseModel
from .chunking_override_request_model import ChunkingOverrideRequestModel


class UpdateDocumentChunkingOverrideRequestModel(BaseModel):
    """UpdateDocumentChunkingOverrideRequestModel

    :param chunking_override: RAG chunking override for a document or folder. Null clears the override so ancestors and embedding model defaults apply.
    :type chunking_override: ChunkingOverrideRequestModel
    """

    chunking_override: Optional[ChunkingOverrideRequestModel] = Field(
        description="RAG chunking override for a document or folder. Null clears the override so ancestors and embedding model defaults apply."
    )
