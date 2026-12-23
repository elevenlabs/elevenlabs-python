from __future__ import annotations
from typing import List
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel


class SendTextVoiceSettings(BaseModel):
    """SendTextVoiceSettings

    :param stability: stability, defaults to None
    :type stability: float, optional
    :param similarity_boost: similarity_boost, defaults to None
    :type similarity_boost: float, optional
    :param style: style, defaults to None
    :type style: float, optional
    :param use_speaker_boost: use_speaker_boost, defaults to None
    :type use_speaker_boost: bool, optional
    :param speed: speed, defaults to None
    :type speed: float, optional
    """

    stability: Optional[float] = Field(default=None)
    similarity_boost: Optional[float] = Field(default=None)
    style: Optional[float] = Field(default=None)
    use_speaker_boost: Optional[bool] = Field(default=None)
    speed: Optional[float] = Field(default=None)


class SendTextGenerationConfig(BaseModel):
    """SendTextGenerationConfig

    :param chunk_length_schedule: chunk_length_schedule, defaults to None
    :type chunk_length_schedule: List[int], optional
    """

    chunk_length_schedule: Optional[List[int]] = Field(default=None)


class SendText(BaseModel):
    """SendText

    :param text: text
    :type text: str
    :param try_trigger_generation: try_trigger_generation, defaults to None
    :type try_trigger_generation: bool, optional
    :param voice_settings: voice_settings, defaults to None
    :type voice_settings: SendTextVoiceSettings, optional
    :param generation_config: generation_config, defaults to None
    :type generation_config: SendTextGenerationConfig, optional
    :param flush: flush, defaults to None
    :type flush: bool, optional
    """

    text: str
    try_trigger_generation: Optional[bool] = Field(default=None)
    voice_settings: Optional[SendTextVoiceSettings] = Field(default=None)
    generation_config: Optional[SendTextGenerationConfig] = Field(default=None)
    flush: Optional[bool] = Field(default=None)
