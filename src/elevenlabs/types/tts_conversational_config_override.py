from __future__ import annotations
from typing import List
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Union
from .utils.base_model import BaseModel
from .tts_conversational_model import TtsConversationalModel
from .supported_voice import SupportedVoice
from .pydantic_pronunciation_dictionary_version_locator import (
    PydanticPronunciationDictionaryVersionLocator,
)


class TtsConversationalConfigOverride(BaseModel):
    """TtsConversationalConfigOverride

    :param model_id: The model to use for TTS, defaults to None
    :type model_id: TtsConversationalModel, optional
    :param voice_id: The voice ID to use for TTS, defaults to None
    :type voice_id: str, optional
    :param supported_voices: Additional supported voices for the agent, defaults to None
    :type supported_voices: List[SupportedVoice], optional
    :param stability: The stability of generated speech, defaults to None
    :type stability: float, optional
    :param speed: The speed of generated speech, defaults to None
    :type speed: float, optional
    :param similarity_boost: The similarity boost for generated speech, defaults to None
    :type similarity_boost: float, optional
    :param clone_strength: The clone strength for generated speech, defaults to None
    :type clone_strength: float, optional
    :param gain_db: The gain in dB for generated speech, defaults to None
    :type gain_db: float, optional
    :param pronunciation_dictionary_locators: The pronunciation dictionary locators, defaults to None
    :type pronunciation_dictionary_locators: List[PydanticPronunciationDictionaryVersionLocator], optional
    """

    model_id: Optional[TtsConversationalModel] = Field(
        default=None, description="The model to use for TTS"
    )
    voice_id: Optional[str] = Field(
        default=None, description="The voice ID to use for TTS"
    )
    supported_voices: Optional[List[SupportedVoice]] = Field(
        default=None, description="Additional supported voices for the agent"
    )
    stability: Optional[float] = Field(
        default=None, description="The stability of generated speech"
    )
    speed: Optional[float] = Field(
        default=None, description="The speed of generated speech"
    )
    similarity_boost: Optional[float] = Field(
        default=None, description="The similarity boost for generated speech"
    )
    clone_strength: Optional[float] = Field(
        default=None, description="The clone strength for generated speech"
    )
    gain_db: Optional[float] = Field(
        default=None, description="The gain in dB for generated speech"
    )
    pronunciation_dictionary_locators: Optional[
        List[PydanticPronunciationDictionaryVersionLocator]
    ] = Field(default=None, description="The pronunciation dictionary locators")
