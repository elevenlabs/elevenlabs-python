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
from .suggested_audio_tag import SuggestedAudioTag
from .tts_output_format import TtsOutputFormat
from .tts_optimize_streaming_latency import TtsOptimizeStreamingLatency
from .text_normalisation_type import TextNormalisationType
from .pydantic_pronunciation_dictionary_version_locator import (
    PydanticPronunciationDictionaryVersionLocator,
)
from .effects_spec_output import EffectsSpecOutput

# Union type for PermittedTtsConversationalConfigModelId
# Pydantic will attempt to validate against each type in order
PermittedTtsConversationalConfigModelId = Union[str, Withheld]
# TypeAdapter for runtime validation of PermittedTtsConversationalConfigModelId
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

PermittedTtsConversationalConfigModelId_adapter: TypeAdapter[Any] = TypeAdapter(
    PermittedTtsConversationalConfigModelId
)


# Union type for PermittedTtsConversationalConfigVoiceId
# Pydantic will attempt to validate against each type in order
PermittedTtsConversationalConfigVoiceId = Union[str, Withheld]
# TypeAdapter for runtime validation of PermittedTtsConversationalConfigVoiceId
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

PermittedTtsConversationalConfigVoiceId_adapter: TypeAdapter[Any] = TypeAdapter(
    PermittedTtsConversationalConfigVoiceId
)


# Union type for PermittedTtsConversationalConfigSupportedVoices
# Pydantic will attempt to validate against each type in order
PermittedTtsConversationalConfigSupportedVoices = Union[List[SupportedVoice], Withheld]
# TypeAdapter for runtime validation of PermittedTtsConversationalConfigSupportedVoices
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

PermittedTtsConversationalConfigSupportedVoices_adapter: TypeAdapter[Any] = TypeAdapter(
    PermittedTtsConversationalConfigSupportedVoices
)


# Union type for PermittedTtsConversationalConfigExpressiveMode
# Pydantic will attempt to validate against each type in order
PermittedTtsConversationalConfigExpressiveMode = Union[bool, Withheld]
# TypeAdapter for runtime validation of PermittedTtsConversationalConfigExpressiveMode
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

PermittedTtsConversationalConfigExpressiveMode_adapter: TypeAdapter[Any] = TypeAdapter(
    PermittedTtsConversationalConfigExpressiveMode
)


# Union type for PermittedTtsConversationalConfigSuggestedAudioTags
# Pydantic will attempt to validate against each type in order
PermittedTtsConversationalConfigSuggestedAudioTags = Union[
    List[SuggestedAudioTag], Withheld
]
# TypeAdapter for runtime validation of PermittedTtsConversationalConfigSuggestedAudioTags
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

PermittedTtsConversationalConfigSuggestedAudioTags_adapter: TypeAdapter[Any] = (
    TypeAdapter(PermittedTtsConversationalConfigSuggestedAudioTags)
)


# Union type for PermittedTtsConversationalConfigAgentOutputAudioFormat
# Pydantic will attempt to validate against each type in order
PermittedTtsConversationalConfigAgentOutputAudioFormat = Union[str, Withheld]
# TypeAdapter for runtime validation of PermittedTtsConversationalConfigAgentOutputAudioFormat
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

PermittedTtsConversationalConfigAgentOutputAudioFormat_adapter: TypeAdapter[Any] = (
    TypeAdapter(PermittedTtsConversationalConfigAgentOutputAudioFormat)
)


# Union type for PermittedTtsConversationalConfigOptimizeStreamingLatency
# Pydantic will attempt to validate against each type in order
PermittedTtsConversationalConfigOptimizeStreamingLatency = Union[int, Withheld]
# TypeAdapter for runtime validation of PermittedTtsConversationalConfigOptimizeStreamingLatency
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

PermittedTtsConversationalConfigOptimizeStreamingLatency_adapter: TypeAdapter[Any] = (
    TypeAdapter(PermittedTtsConversationalConfigOptimizeStreamingLatency)
)


# Union type for PermittedTtsConversationalConfigStability
# Pydantic will attempt to validate against each type in order
PermittedTtsConversationalConfigStability = Union[float, Withheld]
# TypeAdapter for runtime validation of PermittedTtsConversationalConfigStability
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

PermittedTtsConversationalConfigStability_adapter: TypeAdapter[Any] = TypeAdapter(
    PermittedTtsConversationalConfigStability
)


# Union type for PermittedTtsConversationalConfigSpeed
# Pydantic will attempt to validate against each type in order
PermittedTtsConversationalConfigSpeed = Union[float, Withheld]
# TypeAdapter for runtime validation of PermittedTtsConversationalConfigSpeed
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

PermittedTtsConversationalConfigSpeed_adapter: TypeAdapter[Any] = TypeAdapter(
    PermittedTtsConversationalConfigSpeed
)


# Union type for PermittedTtsConversationalConfigSimilarityBoost
# Pydantic will attempt to validate against each type in order
PermittedTtsConversationalConfigSimilarityBoost = Union[float, Withheld]
# TypeAdapter for runtime validation of PermittedTtsConversationalConfigSimilarityBoost
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

PermittedTtsConversationalConfigSimilarityBoost_adapter: TypeAdapter[Any] = TypeAdapter(
    PermittedTtsConversationalConfigSimilarityBoost
)


# Union type for PermittedTtsConversationalConfigCloneStrength
# Pydantic will attempt to validate against each type in order
PermittedTtsConversationalConfigCloneStrength = Union[float, Withheld]
# TypeAdapter for runtime validation of PermittedTtsConversationalConfigCloneStrength
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

PermittedTtsConversationalConfigCloneStrength_adapter: TypeAdapter[Any] = TypeAdapter(
    PermittedTtsConversationalConfigCloneStrength
)


# Union type for PermittedTtsConversationalConfigGainDb
# Pydantic will attempt to validate against each type in order
PermittedTtsConversationalConfigGainDb = Union[float, Withheld]
# TypeAdapter for runtime validation of PermittedTtsConversationalConfigGainDb
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

PermittedTtsConversationalConfigGainDb_adapter: TypeAdapter[Any] = TypeAdapter(
    PermittedTtsConversationalConfigGainDb
)


# Union type for PermittedTtsConversationalConfigTextNormalisationType
# Pydantic will attempt to validate against each type in order
PermittedTtsConversationalConfigTextNormalisationType = Union[str, Withheld]
# TypeAdapter for runtime validation of PermittedTtsConversationalConfigTextNormalisationType
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

PermittedTtsConversationalConfigTextNormalisationType_adapter: TypeAdapter[Any] = (
    TypeAdapter(PermittedTtsConversationalConfigTextNormalisationType)
)


# Union type for PermittedTtsConversationalConfigPronunciationDictionaryLocators
# Pydantic will attempt to validate against each type in order
PermittedTtsConversationalConfigPronunciationDictionaryLocators = Union[
    List[PydanticPronunciationDictionaryVersionLocator], Withheld
]
# TypeAdapter for runtime validation of PermittedTtsConversationalConfigPronunciationDictionaryLocators
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

PermittedTtsConversationalConfigPronunciationDictionaryLocators_adapter: TypeAdapter[
    Any
] = TypeAdapter(PermittedTtsConversationalConfigPronunciationDictionaryLocators)


# Union type for PermittedTtsConversationalConfigEnablePhonemeTags
# Pydantic will attempt to validate against each type in order
PermittedTtsConversationalConfigEnablePhonemeTags = Union[bool, Withheld]
# TypeAdapter for runtime validation of PermittedTtsConversationalConfigEnablePhonemeTags
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

PermittedTtsConversationalConfigEnablePhonemeTags_adapter: TypeAdapter[Any] = (
    TypeAdapter(PermittedTtsConversationalConfigEnablePhonemeTags)
)


# Union type for PermittedTtsConversationalConfigAudioEffects
# Pydantic will attempt to validate against each type in order
PermittedTtsConversationalConfigAudioEffects = Union[EffectsSpecOutput, Withheld]
# TypeAdapter for runtime validation of PermittedTtsConversationalConfigAudioEffects
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

PermittedTtsConversationalConfigAudioEffects_adapter: TypeAdapter[Any] = TypeAdapter(
    PermittedTtsConversationalConfigAudioEffects
)


class PermittedTtsConversationalConfig(BaseModel):
    """PermittedTtsConversationalConfig

    :param model_id: The model to use for TTS, defaults to None
    :type model_id: PermittedTtsConversationalConfigModelId, optional
    :param voice_id: The voice ID to use for TTS, defaults to None
    :type voice_id: PermittedTtsConversationalConfigVoiceId, optional
    :param supported_voices: Additional supported voices for the agent, defaults to None
    :type supported_voices: PermittedTtsConversationalConfigSupportedVoices, optional
    :param expressive_mode: When enabled, applies expressive audio tags prompt. Automatically disabled for non-v3 models., defaults to None
    :type expressive_mode: PermittedTtsConversationalConfigExpressiveMode, optional
    :param suggested_audio_tags: Suggested audio tags to boost expressive speech (for eleven_v3 and eleven_v3_conversational models). The agent can still use other tags not listed here., defaults to None
    :type suggested_audio_tags: PermittedTtsConversationalConfigSuggestedAudioTags, optional
    :param agent_output_audio_format: The audio format to use for TTS, defaults to None
    :type agent_output_audio_format: PermittedTtsConversationalConfigAgentOutputAudioFormat, optional
    :param optimize_streaming_latency: Deprecated: this field is a no-op and is ignored., defaults to None
    :type optimize_streaming_latency: PermittedTtsConversationalConfigOptimizeStreamingLatency, optional
    :param stability: The stability of generated speech, defaults to None
    :type stability: PermittedTtsConversationalConfigStability, optional
    :param speed: The speed of generated speech, defaults to None
    :type speed: PermittedTtsConversationalConfigSpeed, optional
    :param similarity_boost: The similarity boost for generated speech, defaults to None
    :type similarity_boost: PermittedTtsConversationalConfigSimilarityBoost, optional
    :param clone_strength: The clone strength for generated speech, defaults to None
    :type clone_strength: PermittedTtsConversationalConfigCloneStrength, optional
    :param gain_db: The gain in dB for generated speech, defaults to None
    :type gain_db: PermittedTtsConversationalConfigGainDb, optional
    :param text_normalisation_type: Method for converting numbers to words before converting text to speech. If set to SYSTEM_PROMPT, the system prompt will be updated to include normalization instructions. If set to ELEVENLABS, the text will be normalized after generation, incurring slight additional latency., defaults to None
    :type text_normalisation_type: PermittedTtsConversationalConfigTextNormalisationType, optional
    :param pronunciation_dictionary_locators: The pronunciation dictionary locators, defaults to None
    :type pronunciation_dictionary_locators: PermittedTtsConversationalConfigPronunciationDictionaryLocators, optional
    :param enable_phoneme_tags: Opt-in to SSML phoneme tag handling for V3 models. When enabled, phoneme tags (inline and from pronunciation dictionaries) are parsed into inline IPA before being sent to the model., defaults to None
    :type enable_phoneme_tags: PermittedTtsConversationalConfigEnablePhonemeTags, optional
    :param audio_effects: Optional TTS effects spec: filter preset, distance (proximity EQ), and environment (convolution reverb)., defaults to None
    :type audio_effects: PermittedTtsConversationalConfigAudioEffects, optional
    """

    model_id: Optional[PermittedTtsConversationalConfigModelId] = Field(
        default=None, description="The model to use for TTS"
    )
    voice_id: Optional[PermittedTtsConversationalConfigVoiceId] = Field(
        default=None, description="The voice ID to use for TTS"
    )
    supported_voices: Optional[PermittedTtsConversationalConfigSupportedVoices] = Field(
        default=None, description="Additional supported voices for the agent"
    )
    expressive_mode: Optional[PermittedTtsConversationalConfigExpressiveMode] = Field(
        default=None,
        description="When enabled, applies expressive audio tags prompt. Automatically disabled for non-v3 models.",
    )
    suggested_audio_tags: Optional[
        PermittedTtsConversationalConfigSuggestedAudioTags
    ] = Field(
        default=None,
        description="Suggested audio tags to boost expressive speech (for eleven_v3 and eleven_v3_conversational models). The agent can still use other tags not listed here.",
    )
    agent_output_audio_format: Optional[
        PermittedTtsConversationalConfigAgentOutputAudioFormat
    ] = Field(default=None, description="The audio format to use for TTS")
    optimize_streaming_latency: Optional[
        PermittedTtsConversationalConfigOptimizeStreamingLatency
    ] = Field(
        default=None, description="Deprecated: this field is a no-op and is ignored."
    )
    stability: Optional[PermittedTtsConversationalConfigStability] = Field(
        default=None, description="The stability of generated speech"
    )
    speed: Optional[PermittedTtsConversationalConfigSpeed] = Field(
        default=None, description="The speed of generated speech"
    )
    similarity_boost: Optional[PermittedTtsConversationalConfigSimilarityBoost] = Field(
        default=None, description="The similarity boost for generated speech"
    )
    clone_strength: Optional[PermittedTtsConversationalConfigCloneStrength] = Field(
        default=None, description="The clone strength for generated speech"
    )
    gain_db: Optional[PermittedTtsConversationalConfigGainDb] = Field(
        default=None, description="The gain in dB for generated speech"
    )
    text_normalisation_type: Optional[
        PermittedTtsConversationalConfigTextNormalisationType
    ] = Field(
        default=None,
        description="Method for converting numbers to words before converting text to speech. If set to SYSTEM_PROMPT, the system prompt will be updated to include normalization instructions. If set to ELEVENLABS, the text will be normalized after generation, incurring slight additional latency.",
    )
    pronunciation_dictionary_locators: Optional[
        PermittedTtsConversationalConfigPronunciationDictionaryLocators
    ] = Field(default=None, description="The pronunciation dictionary locators")
    enable_phoneme_tags: Optional[PermittedTtsConversationalConfigEnablePhonemeTags] = (
        Field(
            default=None,
            description="Opt-in to SSML phoneme tag handling for V3 models. When enabled, phoneme tags (inline and from pronunciation dictionaries) are parsed into inline IPA before being sent to the model.",
        )
    )
    audio_effects: Optional[PermittedTtsConversationalConfigAudioEffects] = Field(
        default=None,
        description="Optional TTS effects spec: filter preset, distance (proximity EQ), and environment (convolution reverb).",
    )
