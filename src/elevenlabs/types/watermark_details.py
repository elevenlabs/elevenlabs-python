from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Union
from .utils.base_model import BaseModel


class WatermarkDetails(BaseModel):
    """WatermarkDetails

    :param product: Product that generated the audio, when known., defaults to None
    :type product: str, optional
    :param model: Generating model, when known., defaults to None
    :type model: str, optional
    :param generated_at: Generation time, when known., defaults to None
    :type generated_at: str, optional
    :param unique_id: Identifier of the matched generation record, when known., defaults to None
    :type unique_id: str, optional
    """

    product: Optional[str] = Field(
        default=None, description="Product that generated the audio, when known."
    )
    model: Optional[str] = Field(
        default=None, description="Generating model, when known."
    )
    generated_at: Optional[str] = Field(
        default=None, description="Generation time, when known."
    )
    unique_id: Optional[str] = Field(
        default=None,
        description="Identifier of the matched generation record, when known.",
    )
