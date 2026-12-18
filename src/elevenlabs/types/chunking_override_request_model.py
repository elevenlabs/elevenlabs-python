from __future__ import annotations
from typing import List
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Union
from .utils.base_model import BaseModel


class ChunkingOverrideRequestModel(BaseModel):
    """ChunkingOverrideRequestModel

    :param max_chunk_size: Maximum chunk size in tokens. Null inherits from ancestors or the embedding model default., defaults to None
    :type max_chunk_size: int, optional
    :param overlap_percentage: Chunk overlap as a percentage of the final chunk size, applied after the chunk size is clamped to the embedding model. Null inherits from ancestors or the embedding model default., defaults to None
    :type overlap_percentage: int, optional
    :param custom_separators: Custom text separators used when splitting. Null inherits from ancestors; an empty list clears inherited separators., defaults to None
    :type custom_separators: List[str], optional
    """

    max_chunk_size: Optional[int] = Field(
        default=None,
        description="Maximum chunk size in tokens. Null inherits from ancestors or the embedding model default.",
    )
    overlap_percentage: Optional[int] = Field(
        default=None,
        description="Chunk overlap as a percentage of the final chunk size, applied after the chunk size is clamped to the embedding model. Null inherits from ancestors or the embedding model default.",
    )
    custom_separators: Optional[List[str]] = Field(
        default=None,
        description="Custom text separators used when splitting. Null inherits from ancestors; an empty list clears inherited separators.",
    )
