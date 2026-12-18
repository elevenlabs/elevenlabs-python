from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Union
from .utils.base_model import BaseModel


class AudioEffectsFilterPresetResponseModel(BaseModel):
    """AudioEffectsFilterPresetResponseModel

    :param filter_preset_id: Value for `audio_effects.filter_preset_id`.
    :type filter_preset_id: str
    :param name: Display name.
    :type name: str
    :param description: What the preset sounds like.
    :type description: str
    """

    filter_preset_id: str = Field(
        description="Value for `audio_effects.filter_preset_id`."
    )
    name: str = Field(description="Display name.")
    description: Optional[str] = Field(description="What the preset sounds like.")
