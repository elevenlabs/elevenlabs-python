from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel


class DubbingVoiceSettings(BaseModel):
    """DubbingVoiceSettings

    :param cloning_strength: How strongly the dubbed speakers clone the source voices, 0 to 10., defaults to None
    :type cloning_strength: int, optional
    """

    cloning_strength: Optional[int] = Field(
        default=None,
        description="How strongly the dubbed speakers clone the source voices, 0 to 10.",
    )
