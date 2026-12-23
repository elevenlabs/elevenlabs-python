from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Union
from .utils.base_model import BaseModel


class AudioEffectsEnvironmentResponseModel(BaseModel):
    """AudioEffectsEnvironmentResponseModel

    :param environment_id: Value for `audio_effects.environment_id`.
    :type environment_id: str
    :param name: Display name.
    :type name: str
    :param description: What the space sounds like.
    :type description: str
    """

    environment_id: str = Field(description="Value for `audio_effects.environment_id`.")
    name: str = Field(description="Display name.")
    description: Optional[str] = Field(description="What the space sounds like.")
