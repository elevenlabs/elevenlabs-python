from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Union
from .utils.base_model import BaseModel


class ElevenV3VoiceSettings(BaseModel):
    """Overrides for the voice's saved settings, applied to one generation.

    :param stability: How consistent the voice stays across generations. Lower values give more expressive, varied speech., defaults to None
    :type stability: float, optional
    """

    stability: Optional[float] = Field(
        default=None,
        description="How consistent the voice stays across generations. Lower values give more expressive, varied speech.",
    )
