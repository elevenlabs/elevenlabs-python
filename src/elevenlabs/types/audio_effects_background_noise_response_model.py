from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Union
from .utils.base_model import BaseModel


class AudioEffectsBackgroundNoiseResponseModel(BaseModel):
    """AudioEffectsBackgroundNoiseResponseModel

    :param background_noise_id: Value for `audio_effects.background_noise_id`.
    :type background_noise_id: str
    :param name: Display name.
    :type name: str
    :param description: What the noise bed sounds like.
    :type description: str
    """

    background_noise_id: str = Field(
        description="Value for `audio_effects.background_noise_id`."
    )
    name: str = Field(description="Display name.")
    description: Optional[str] = Field(description="What the noise bed sounds like.")
