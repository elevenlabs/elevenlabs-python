from __future__ import annotations
from typing import List
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Union
from .utils.base_model import BaseModel


class ChunkingOverride(BaseModel):
    """ChunkingOverride

    :param max_chunk_size: Maximum chunk size in tokens. Null uses the inherited value.
    :type max_chunk_size: int
    :param overlap_percentage: Chunk overlap as a percentage of the chunk size. Null uses the inherited value.
    :type overlap_percentage: int
    :param custom_separators: Custom text separators used when splitting. Null uses the inherited value.
    :type custom_separators: List[str]
    """

    max_chunk_size: Optional[int] = Field(
        description="Maximum chunk size in tokens. Null uses the inherited value."
    )
    overlap_percentage: Optional[int] = Field(
        description="Chunk overlap as a percentage of the chunk size. Null uses the inherited value."
    )
    custom_separators: Optional[List[str]] = Field(
        description="Custom text separators used when splitting. Null uses the inherited value."
    )
