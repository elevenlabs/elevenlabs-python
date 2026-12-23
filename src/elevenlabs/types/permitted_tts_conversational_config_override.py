from __future__ import annotations
from typing import Union
from typing import List
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Annotated
from pydantic import TypeAdapter
from .utils.base_model import BaseModel
from .tts_conversational_model import TtsConversationalModel
from .withheld import Withheld
from .supported_voice import SupportedVoice
from .pydantic_pronunciation_dictionary_version_locator import (
    PydanticPronunciationDictionaryVersionLocator,
)

# Union type for PermittedTtsConversationalConfigOverrideModelId
# Pydantic will attempt to validate against each type in order
PermittedTtsConversationalConfigOverrideModelId = Union[str, Withheld]
# TypeAdapter for runtime validation of PermittedTtsConversationalConfigOverrideModelId
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

PermittedTtsConversationalConfigOverrideModelId_adapter: TypeAdapter[Any] = TypeAdapter(
    PermittedTtsConversationalConfigOverrideModelId
)


# Union type for PermittedTtsConversationalConfigOverrideVoiceId
# Pydantic will attempt to validate against each type in order
PermittedTtsConversationalConfigOverrideVoiceId = Union[str, Withheld]
# TypeAdapter for runtime validation of PermittedTtsConversationalConfigOverrideVoiceId
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

PermittedTtsConversationalConfigOverrideVoiceId_adapter: TypeAdapter[Any] = TypeAdapter(
    PermittedTtsConversationalConfigOverrideVoiceId
)


# Union type for PermittedTtsConversationalConfigOverrideSupportedVoices
# Pydantic will attempt to validate against each type in order
PermittedTtsConversationalConfigOverrideSupportedVoices = Union[
    List[SupportedVoice], Withheld
]
# TypeAdapter for runtime validation of PermittedTtsConversationalConfigOverrideSupportedVoices
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

PermittedTtsConversationalConfigOverrideSupportedVoices_adapter: TypeAdapter[Any] = (
    TypeAdapter(PermittedTtsConversationalConfigOverrideSupportedVoices)
)


# Union type for PermittedTtsConversationalConfigOverrideStability
# Pydantic will attempt to validate against each type in order
PermittedTtsConversationalConfigOverrideStability = Union[float, Withheld]
# TypeAdapter for runtime validation of PermittedTtsConversationalConfigOverrideStability
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

PermittedTtsConversationalConfigOverrideStability_adapter: TypeAdapter[Any] = (
    TypeAdapter(PermittedTtsConversationalConfigOverrideStability)
)


# Union type for PermittedTtsConversationalConfigOverrideSpeed
# Pydantic will attempt to validate against each type in order
PermittedTtsConversationalConfigOverrideSpeed = Union[float, Withheld]
# TypeAdapter for runtime validation of PermittedTtsConversationalConfigOverrideSpeed
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

PermittedTtsConversationalConfigOverrideSpeed_adapter: TypeAdapter[Any] = TypeAdapter(
    PermittedTtsConversationalConfigOverrideSpeed
)


# Union type for PermittedTtsConversationalConfigOverrideSimilarityBoost
# Pydantic will attempt to validate against each type in order
PermittedTtsConversationalConfigOverrideSimilarityBoost = Union[float, Withheld]
# TypeAdapter for runtime validation of PermittedTtsConversationalConfigOverrideSimilarityBoost
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

PermittedTtsConversationalConfigOverrideSimilarityBoost_adapter: TypeAdapter[Any] = (
    TypeAdapter(PermittedTtsConversationalConfigOverrideSimilarityBoost)
)


# Union type for PermittedTtsConversationalConfigOverrideCloneStrength
# Pydantic will attempt to validate against each type in order
PermittedTtsConversationalConfigOverrideCloneStrength = Union[float, Withheld]
# TypeAdapter for runtime validation of PermittedTtsConversationalConfigOverrideCloneStrength
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

PermittedTtsConversationalConfigOverrideCloneStrength_adapter: TypeAdapter[Any] = (
    TypeAdapter(PermittedTtsConversationalConfigOverrideCloneStrength)
)


# Union type for PermittedTtsConversationalConfigOverrideGainDb
# Pydantic will attempt to validate against each type in order
PermittedTtsConversationalConfigOverrideGainDb = Union[float, Withheld]
# TypeAdapter for runtime validation of PermittedTtsConversationalConfigOverrideGainDb
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

PermittedTtsConversationalConfigOverrideGainDb_adapter: TypeAdapter[Any] = TypeAdapter(
    PermittedTtsConversationalConfigOverrideGainDb
)


# Union type for PermittedTtsConversationalConfigOverridePronunciationDictionaryLocators
# Pydantic will attempt to validate against each type in order
PermittedTtsConversationalConfigOverridePronunciationDictionaryLocators = Union[
    List[PydanticPronunciationDictionaryVersionLocator], Withheld
]
# TypeAdapter for runtime validation of PermittedTtsConversationalConfigOverridePronunciationDictionaryLocators
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

PermittedTtsConversationalConfigOverridePronunciationDictionaryLocators_adapter: TypeAdapter[
    Any
] = TypeAdapter(PermittedTtsConversationalConfigOverridePronunciationDictionaryLocators)


class PermittedTtsConversationalConfigOverride(BaseModel):
    """PermittedTtsConversationalConfigOverride

    :param model_id: The model to use for TTS, defaults to None
    :type model_id: PermittedTtsConversationalConfigOverrideModelId, optional
    :param voice_id: The voice ID to use for TTS, defaults to None
    :type voice_id: PermittedTtsConversationalConfigOverrideVoiceId, optional
    :param supported_voices: Additional supported voices for the agent, defaults to None
    :type supported_voices: PermittedTtsConversationalConfigOverrideSupportedVoices, optional
    :param stability: The stability of generated speech, defaults to None
    :type stability: PermittedTtsConversationalConfigOverrideStability, optional
    :param speed: The speed of generated speech, defaults to None
    :type speed: PermittedTtsConversationalConfigOverrideSpeed, optional
    :param similarity_boost: The similarity boost for generated speech, defaults to None
    :type similarity_boost: PermittedTtsConversationalConfigOverrideSimilarityBoost, optional
    :param clone_strength: The clone strength for generated speech, defaults to None
    :type clone_strength: PermittedTtsConversationalConfigOverrideCloneStrength, optional
    :param gain_db: The gain in dB for generated speech, defaults to None
    :type gain_db: PermittedTtsConversationalConfigOverrideGainDb, optional
    :param pronunciation_dictionary_locators: The pronunciation dictionary locators, defaults to None
    :type pronunciation_dictionary_locators: PermittedTtsConversationalConfigOverridePronunciationDictionaryLocators, optional
    """

    model_id: Optional[PermittedTtsConversationalConfigOverrideModelId] = Field(
        default=None, description="The model to use for TTS"
    )
    voice_id: Optional[PermittedTtsConversationalConfigOverrideVoiceId] = Field(
        default=None, description="The voice ID to use for TTS"
    )
    supported_voices: Optional[
        PermittedTtsConversationalConfigOverrideSupportedVoices
    ] = Field(default=None, description="Additional supported voices for the agent")
    stability: Optional[PermittedTtsConversationalConfigOverrideStability] = Field(
        default=None, description="The stability of generated speech"
    )
    speed: Optional[PermittedTtsConversationalConfigOverrideSpeed] = Field(
        default=None, description="The speed of generated speech"
    )
    similarity_boost: Optional[
        PermittedTtsConversationalConfigOverrideSimilarityBoost
    ] = Field(default=None, description="The similarity boost for generated speech")
    clone_strength: Optional[PermittedTtsConversationalConfigOverrideCloneStrength] = (
        Field(default=None, description="The clone strength for generated speech")
    )
    gain_db: Optional[PermittedTtsConversationalConfigOverrideGainDb] = Field(
        default=None, description="The gain in dB for generated speech"
    )
    pronunciation_dictionary_locators: Optional[
        PermittedTtsConversationalConfigOverridePronunciationDictionaryLocators
    ] = Field(default=None, description="The pronunciation dictionary locators")
