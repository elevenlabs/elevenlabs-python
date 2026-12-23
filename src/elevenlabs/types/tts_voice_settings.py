from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Union
from .utils.base_model import BaseModel


class TtsVoiceSettings(BaseModel):
    """Overrides for the voice's saved settings, applied to one generation.

    :param stability: How consistent the voice stays across generations. Lower values give more expressive, varied speech., defaults to None
    :type stability: float, optional
    :param similarity_boost: How closely the output adheres to the original voice., defaults to None
    :type similarity_boost: float, optional
    :param style: How strongly the speaking style is exaggerated., defaults to None
    :type style: float, optional
    :param use_speaker_boost: Whether to boost similarity to the original speaker, at some latency cost., defaults to None
    :type use_speaker_boost: bool, optional
    :param speed: The speed of the generated speech, where 1.0 is the voice's natural pace., defaults to None
    :type speed: float, optional
    """

    stability: Optional[float] = Field(
        default=None,
        description="How consistent the voice stays across generations. Lower values give more expressive, varied speech.",
    )
    similarity_boost: Optional[float] = Field(
        default=None,
        description="How closely the output adheres to the original voice.",
    )
    style: Optional[float] = Field(
        default=None, description="How strongly the speaking style is exaggerated."
    )
    use_speaker_boost: Optional[bool] = Field(
        default=None,
        description="Whether to boost similarity to the original speaker, at some latency cost.",
    )
    speed: Optional[float] = Field(
        default=None,
        description="The speed of the generated speech, where 1.0 is the voice's natural pace.",
    )
