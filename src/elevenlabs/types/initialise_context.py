from __future__ import annotations
from typing import List
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel


class InitialiseContextVoiceSettings(BaseModel):
    """InitialiseContextVoiceSettings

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


class InitialiseContextGenerationConfig(BaseModel):
    """InitialiseContextGenerationConfig

    :param chunk_length_schedule: chunk_length_schedule, defaults to None
    :type chunk_length_schedule: List[int], optional
    """

    chunk_length_schedule: Optional[List[int]] = Field(default=None)


class InitialiseContextPronunciationDictionaryLocatorsItem(BaseModel):
    """InitialiseContextPronunciationDictionaryLocatorsItem

    :param pronunciation_dictionary_id: pronunciation_dictionary_id
    :type pronunciation_dictionary_id: str
    :param version_id: version_id
    :type version_id: str
    """

    pronunciation_dictionary_id: str
    version_id: str


class InitialiseContext(BaseModel):
    """InitialiseContext

    :param text: text
    :type text: str
    :param voice_settings: voice_settings, defaults to None
    :type voice_settings: InitialiseContextVoiceSettings, optional
    :param generation_config: generation_config, defaults to None
    :type generation_config: InitialiseContextGenerationConfig, optional
    :param pronunciation_dictionary_locators: pronunciation_dictionary_locators, defaults to None
    :type pronunciation_dictionary_locators: List[InitialiseContextPronunciationDictionaryLocatorsItem], optional
    :param xi_api_key: xi_api_key, defaults to None
    :type xi_api_key: str, optional
    :param authorization: authorization, defaults to None
    :type authorization: str, optional
    :param context_id: context_id, defaults to None
    :type context_id: str, optional
    """

    text: str
    voice_settings: Optional[InitialiseContextVoiceSettings] = Field(default=None)
    generation_config: Optional[InitialiseContextGenerationConfig] = Field(default=None)
    pronunciation_dictionary_locators: Optional[
        List[InitialiseContextPronunciationDictionaryLocatorsItem]
    ] = Field(default=None)
    xi_api_key: Optional[str] = Field(default=None)
    authorization: Optional[str] = Field(default=None)
    context_id: Optional[str] = Field(default=None)
