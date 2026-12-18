from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel


class AttentionResolutionRequest(BaseModel):
    """AttentionResolutionRequest

    :param resolution: How the item was handled.
    :type resolution: str
    """

    resolution: str = Field(description="How the item was handled.")
