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

# Union type for PermittedTtsConversationalConfigWorkflowOverrideModelId
# Pydantic will attempt to validate against each type in order
PermittedTtsConversationalConfigWorkflowOverrideModelId = Union[str, Withheld]
# TypeAdapter for runtime validation of PermittedTtsConversationalConfigWorkflowOverrideModelId
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

PermittedTtsConversationalConfigWorkflowOverrideModelId_adapter: TypeAdapter[Any] = (
    TypeAdapter(PermittedTtsConversationalConfigWorkflowOverrideModelId)
)


# Union type for PermittedTtsConversationalConfigWorkflowOverrideVoiceId
# Pydantic will attempt to validate against each type in order
PermittedTtsConversationalConfigWorkflowOverrideVoiceId = Union[str, Withheld]
# TypeAdapter for runtime validation of PermittedTtsConversationalConfigWorkflowOverrideVoiceId
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

PermittedTtsConversationalConfigWorkflowOverrideVoiceId_adapter: TypeAdapter[Any] = (
    TypeAdapter(PermittedTtsConversationalConfigWorkflowOverrideVoiceId)
)


# Union type for PermittedTtsConversationalConfigWorkflowOverrideSupportedVoices
# Pydantic will attempt to validate against each type in order
PermittedTtsConversationalConfigWorkflowOverrideSupportedVoices = Union[
    List[SupportedVoice], Withheld
]
# TypeAdapter for runtime validation of PermittedTtsConversationalConfigWorkflowOverrideSupportedVoices
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

PermittedTtsConversationalConfigWorkflowOverrideSupportedVoices_adapter: TypeAdapter[
    Any
] = TypeAdapter(PermittedTtsConversationalConfigWorkflowOverrideSupportedVoices)


# Union type for PermittedTtsConversationalConfigWorkflowOverrideExpressiveMode
# Pydantic will attempt to validate against each type in order
PermittedTtsConversationalConfigWorkflowOverrideExpressiveMode = Union[bool, Withheld]
# TypeAdapter for runtime validation of PermittedTtsConversationalConfigWorkflowOverrideExpressiveMode
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

PermittedTtsConversationalConfigWorkflowOverrideExpressiveMode_adapter: TypeAdapter[
    Any
] = TypeAdapter(PermittedTtsConversationalConfigWorkflowOverrideExpressiveMode)


# Union type for PermittedTtsConversationalConfigWorkflowOverrideSuggestedAudioTags
# Pydantic will attempt to validate against each type in order
PermittedTtsConversationalConfigWorkflowOverrideSuggestedAudioTags = Union[
    List[SuggestedAudioTag], Withheld
]
# TypeAdapter for runtime validation of PermittedTtsConversationalConfigWorkflowOverrideSuggestedAudioTags
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

PermittedTtsConversationalConfigWorkflowOverrideSuggestedAudioTags_adapter: TypeAdapter[
    Any
] = TypeAdapter(PermittedTtsConversationalConfigWorkflowOverrideSuggestedAudioTags)


# Union type for PermittedTtsConversationalConfigWorkflowOverrideAgentOutputAudioFormat
# Pydantic will attempt to validate against each type in order
PermittedTtsConversationalConfigWorkflowOverrideAgentOutputAudioFormat = Union[
    str, Withheld
]
# TypeAdapter for runtime validation of PermittedTtsConversationalConfigWorkflowOverrideAgentOutputAudioFormat
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

PermittedTtsConversationalConfigWorkflowOverrideAgentOutputAudioFormat_adapter: TypeAdapter[
    Any
] = TypeAdapter(PermittedTtsConversationalConfigWorkflowOverrideAgentOutputAudioFormat)


# Union type for PermittedTtsConversationalConfigWorkflowOverrideOptimizeStreamingLatency
# Pydantic will attempt to validate against each type in order
PermittedTtsConversationalConfigWorkflowOverrideOptimizeStreamingLatency = Union[
    int, Withheld
]
# TypeAdapter for runtime validation of PermittedTtsConversationalConfigWorkflowOverrideOptimizeStreamingLatency
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

PermittedTtsConversationalConfigWorkflowOverrideOptimizeStreamingLatency_adapter: TypeAdapter[
    Any
] = TypeAdapter(
    PermittedTtsConversationalConfigWorkflowOverrideOptimizeStreamingLatency
)


# Union type for PermittedTtsConversationalConfigWorkflowOverrideStability
# Pydantic will attempt to validate against each type in order
PermittedTtsConversationalConfigWorkflowOverrideStability = Union[float, Withheld]
# TypeAdapter for runtime validation of PermittedTtsConversationalConfigWorkflowOverrideStability
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

PermittedTtsConversationalConfigWorkflowOverrideStability_adapter: TypeAdapter[Any] = (
    TypeAdapter(PermittedTtsConversationalConfigWorkflowOverrideStability)
)


# Union type for PermittedTtsConversationalConfigWorkflowOverrideSpeed
# Pydantic will attempt to validate against each type in order
PermittedTtsConversationalConfigWorkflowOverrideSpeed = Union[float, Withheld]
# TypeAdapter for runtime validation of PermittedTtsConversationalConfigWorkflowOverrideSpeed
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

PermittedTtsConversationalConfigWorkflowOverrideSpeed_adapter: TypeAdapter[Any] = (
    TypeAdapter(PermittedTtsConversationalConfigWorkflowOverrideSpeed)
)


# Union type for PermittedTtsConversationalConfigWorkflowOverrideSimilarityBoost
# Pydantic will attempt to validate against each type in order
PermittedTtsConversationalConfigWorkflowOverrideSimilarityBoost = Union[float, Withheld]
# TypeAdapter for runtime validation of PermittedTtsConversationalConfigWorkflowOverrideSimilarityBoost
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

PermittedTtsConversationalConfigWorkflowOverrideSimilarityBoost_adapter: TypeAdapter[
    Any
] = TypeAdapter(PermittedTtsConversationalConfigWorkflowOverrideSimilarityBoost)


# Union type for PermittedTtsConversationalConfigWorkflowOverrideCloneStrength
# Pydantic will attempt to validate against each type in order
PermittedTtsConversationalConfigWorkflowOverrideCloneStrength = Union[float, Withheld]
# TypeAdapter for runtime validation of PermittedTtsConversationalConfigWorkflowOverrideCloneStrength
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

PermittedTtsConversationalConfigWorkflowOverrideCloneStrength_adapter: TypeAdapter[
    Any
] = TypeAdapter(PermittedTtsConversationalConfigWorkflowOverrideCloneStrength)


# Union type for PermittedTtsConversationalConfigWorkflowOverrideGainDb
# Pydantic will attempt to validate against each type in order
PermittedTtsConversationalConfigWorkflowOverrideGainDb = Union[float, Withheld]
# TypeAdapter for runtime validation of PermittedTtsConversationalConfigWorkflowOverrideGainDb
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

PermittedTtsConversationalConfigWorkflowOverrideGainDb_adapter: TypeAdapter[Any] = (
    TypeAdapter(PermittedTtsConversationalConfigWorkflowOverrideGainDb)
)


# Union type for PermittedTtsConversationalConfigWorkflowOverrideTextNormalisationType
# Pydantic will attempt to validate against each type in order
PermittedTtsConversationalConfigWorkflowOverrideTextNormalisationType = Union[
    str, Withheld
]
# TypeAdapter for runtime validation of PermittedTtsConversationalConfigWorkflowOverrideTextNormalisationType
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

PermittedTtsConversationalConfigWorkflowOverrideTextNormalisationType_adapter: TypeAdapter[
    Any
] = TypeAdapter(PermittedTtsConversationalConfigWorkflowOverrideTextNormalisationType)


# Union type for PermittedTtsConversationalConfigWorkflowOverridePronunciationDictionaryLocators
# Pydantic will attempt to validate against each type in order
PermittedTtsConversationalConfigWorkflowOverridePronunciationDictionaryLocators = Union[
    List[PydanticPronunciationDictionaryVersionLocator], Withheld
]
# TypeAdapter for runtime validation of PermittedTtsConversationalConfigWorkflowOverridePronunciationDictionaryLocators
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

PermittedTtsConversationalConfigWorkflowOverridePronunciationDictionaryLocators_adapter: TypeAdapter[
    Any
] = TypeAdapter(
    PermittedTtsConversationalConfigWorkflowOverridePronunciationDictionaryLocators
)


# Union type for PermittedTtsConversationalConfigWorkflowOverrideEnablePhonemeTags
# Pydantic will attempt to validate against each type in order
PermittedTtsConversationalConfigWorkflowOverrideEnablePhonemeTags = Union[
    bool, Withheld
]
# TypeAdapter for runtime validation of PermittedTtsConversationalConfigWorkflowOverrideEnablePhonemeTags
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

PermittedTtsConversationalConfigWorkflowOverrideEnablePhonemeTags_adapter: TypeAdapter[
    Any
] = TypeAdapter(PermittedTtsConversationalConfigWorkflowOverrideEnablePhonemeTags)


# Union type for PermittedTtsConversationalConfigWorkflowOverrideAudioEffects
# Pydantic will attempt to validate against each type in order
PermittedTtsConversationalConfigWorkflowOverrideAudioEffects = Union[
    EffectsSpecOutput, Withheld
]
# TypeAdapter for runtime validation of PermittedTtsConversationalConfigWorkflowOverrideAudioEffects
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

PermittedTtsConversationalConfigWorkflowOverrideAudioEffects_adapter: TypeAdapter[
    Any
] = TypeAdapter(PermittedTtsConversationalConfigWorkflowOverrideAudioEffects)


class PermittedTtsConversationalConfigWorkflowOverride(BaseModel):
    """PermittedTtsConversationalConfigWorkflowOverride

    :param model_id: The model to use for TTS, defaults to None
    :type model_id: PermittedTtsConversationalConfigWorkflowOverrideModelId, optional
    :param voice_id: The voice ID to use for TTS, defaults to None
    :type voice_id: PermittedTtsConversationalConfigWorkflowOverrideVoiceId, optional
    :param supported_voices: Additional supported voices for the agent, defaults to None
    :type supported_voices: PermittedTtsConversationalConfigWorkflowOverrideSupportedVoices, optional
    :param expressive_mode: When enabled, applies expressive audio tags prompt. Automatically disabled for non-v3 models., defaults to None
    :type expressive_mode: PermittedTtsConversationalConfigWorkflowOverrideExpressiveMode, optional
    :param suggested_audio_tags: Suggested audio tags to boost expressive speech (for eleven_v3 and eleven_v3_conversational models). The agent can still use other tags not listed here., defaults to None
    :type suggested_audio_tags: PermittedTtsConversationalConfigWorkflowOverrideSuggestedAudioTags, optional
    :param agent_output_audio_format: The audio format to use for TTS, defaults to None
    :type agent_output_audio_format: PermittedTtsConversationalConfigWorkflowOverrideAgentOutputAudioFormat, optional
    :param optimize_streaming_latency: Deprecated: this field is a no-op and is ignored., defaults to None
    :type optimize_streaming_latency: PermittedTtsConversationalConfigWorkflowOverrideOptimizeStreamingLatency, optional
    :param stability: The stability of generated speech, defaults to None
    :type stability: PermittedTtsConversationalConfigWorkflowOverrideStability, optional
    :param speed: The speed of generated speech, defaults to None
    :type speed: PermittedTtsConversationalConfigWorkflowOverrideSpeed, optional
    :param similarity_boost: The similarity boost for generated speech, defaults to None
    :type similarity_boost: PermittedTtsConversationalConfigWorkflowOverrideSimilarityBoost, optional
    :param clone_strength: The clone strength for generated speech, defaults to None
    :type clone_strength: PermittedTtsConversationalConfigWorkflowOverrideCloneStrength, optional
    :param gain_db: The gain in dB for generated speech, defaults to None
    :type gain_db: PermittedTtsConversationalConfigWorkflowOverrideGainDb, optional
    :param text_normalisation_type: Method for converting numbers to words before converting text to speech. If set to SYSTEM_PROMPT, the system prompt will be updated to include normalization instructions. If set to ELEVENLABS, the text will be normalized after generation, incurring slight additional latency., defaults to None
    :type text_normalisation_type: PermittedTtsConversationalConfigWorkflowOverrideTextNormalisationType, optional
    :param pronunciation_dictionary_locators: The pronunciation dictionary locators, defaults to None
    :type pronunciation_dictionary_locators: PermittedTtsConversationalConfigWorkflowOverridePronunciationDictionaryLocators, optional
    :param enable_phoneme_tags: Opt-in to SSML phoneme tag handling for V3 models. When enabled, phoneme tags (inline and from pronunciation dictionaries) are parsed into inline IPA before being sent to the model., defaults to None
    :type enable_phoneme_tags: PermittedTtsConversationalConfigWorkflowOverrideEnablePhonemeTags, optional
    :param audio_effects: Optional TTS effects spec: filter preset, distance (proximity EQ), and environment (convolution reverb)., defaults to None
    :type audio_effects: PermittedTtsConversationalConfigWorkflowOverrideAudioEffects, optional
    """

    model_id: Optional[PermittedTtsConversationalConfigWorkflowOverrideModelId] = Field(
        default=None, description="The model to use for TTS"
    )
    voice_id: Optional[PermittedTtsConversationalConfigWorkflowOverrideVoiceId] = Field(
        default=None, description="The voice ID to use for TTS"
    )
    supported_voices: Optional[
        PermittedTtsConversationalConfigWorkflowOverrideSupportedVoices
    ] = Field(default=None, description="Additional supported voices for the agent")
    expressive_mode: Optional[
        PermittedTtsConversationalConfigWorkflowOverrideExpressiveMode
    ] = Field(
        default=None,
        description="When enabled, applies expressive audio tags prompt. Automatically disabled for non-v3 models.",
    )
    suggested_audio_tags: Optional[
        PermittedTtsConversationalConfigWorkflowOverrideSuggestedAudioTags
    ] = Field(
        default=None,
        description="Suggested audio tags to boost expressive speech (for eleven_v3 and eleven_v3_conversational models). The agent can still use other tags not listed here.",
    )
    agent_output_audio_format: Optional[
        PermittedTtsConversationalConfigWorkflowOverrideAgentOutputAudioFormat
    ] = Field(default=None, description="The audio format to use for TTS")
    optimize_streaming_latency: Optional[
        PermittedTtsConversationalConfigWorkflowOverrideOptimizeStreamingLatency
    ] = Field(
        default=None, description="Deprecated: this field is a no-op and is ignored."
    )
    stability: Optional[PermittedTtsConversationalConfigWorkflowOverrideStability] = (
        Field(default=None, description="The stability of generated speech")
    )
    speed: Optional[PermittedTtsConversationalConfigWorkflowOverrideSpeed] = Field(
        default=None, description="The speed of generated speech"
    )
    similarity_boost: Optional[
        PermittedTtsConversationalConfigWorkflowOverrideSimilarityBoost
    ] = Field(default=None, description="The similarity boost for generated speech")
    clone_strength: Optional[
        PermittedTtsConversationalConfigWorkflowOverrideCloneStrength
    ] = Field(default=None, description="The clone strength for generated speech")
    gain_db: Optional[PermittedTtsConversationalConfigWorkflowOverrideGainDb] = Field(
        default=None, description="The gain in dB for generated speech"
    )
    text_normalisation_type: Optional[
        PermittedTtsConversationalConfigWorkflowOverrideTextNormalisationType
    ] = Field(
        default=None,
        description="Method for converting numbers to words before converting text to speech. If set to SYSTEM_PROMPT, the system prompt will be updated to include normalization instructions. If set to ELEVENLABS, the text will be normalized after generation, incurring slight additional latency.",
    )
    pronunciation_dictionary_locators: Optional[
        PermittedTtsConversationalConfigWorkflowOverridePronunciationDictionaryLocators
    ] = Field(default=None, description="The pronunciation dictionary locators")
    enable_phoneme_tags: Optional[
        PermittedTtsConversationalConfigWorkflowOverrideEnablePhonemeTags
    ] = Field(
        default=None,
        description="Opt-in to SSML phoneme tag handling for V3 models. When enabled, phoneme tags (inline and from pronunciation dictionaries) are parsed into inline IPA before being sent to the model.",
    )
    audio_effects: Optional[
        PermittedTtsConversationalConfigWorkflowOverrideAudioEffects
    ] = Field(
        default=None,
        description="Optional TTS effects spec: filter preset, distance (proximity EQ), and environment (convolution reverb).",
    )
