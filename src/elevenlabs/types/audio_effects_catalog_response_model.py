from __future__ import annotations
from typing import List
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Union
from .utils.base_model import BaseModel
from .audio_effects_filter_preset_response_model import (
    AudioEffectsFilterPresetResponseModel,
)
from .audio_effects_environment_response_model import (
    AudioEffectsEnvironmentResponseModel,
)
from .audio_effects_background_noise_response_model import (
    AudioEffectsBackgroundNoiseResponseModel,
)


class AudioEffectsCatalogResponseModel(BaseModel):
    """AudioEffectsCatalogResponseModel

    :param filter_presets: filter_presets
    :type filter_presets: List[AudioEffectsFilterPresetResponseModel]
    :param environments: environments
    :type environments: List[AudioEffectsEnvironmentResponseModel]
    :param background_noises: background_noises
    :type background_noises: List[AudioEffectsBackgroundNoiseResponseModel]
    """

    filter_presets: List[AudioEffectsFilterPresetResponseModel]
    environments: List[AudioEffectsEnvironmentResponseModel]
    background_noises: List[AudioEffectsBackgroundNoiseResponseModel]
