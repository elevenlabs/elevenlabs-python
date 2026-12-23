from __future__ import annotations
from typing import Union
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Annotated
from pydantic import TypeAdapter
from typing import Dict
from .utils.base_model import BaseModel
from .permitted_tts_conversational_config_workflow_override import (
    PermittedTtsConversationalConfigWorkflowOverride,
)
from .permitted_agent_config_api_model_workflow_override import (
    PermittedAgentConfigApiModelWorkflowOverride,
)
from .asr_conversational_config_workflow_override import (
    AsrConversationalConfigWorkflowOverride,
)
from .withheld import Withheld
from .permitted_turn_config_workflow_override import PermittedTurnConfigWorkflowOverride
from .conversation_config_workflow_override_output import (
    ConversationConfigWorkflowOverrideOutput,
)
from .permitted_language_preset import PermittedLanguagePreset
from .vad_config_workflow_override import VadConfigWorkflowOverride

# Union type for PermittedConversationalConfigApiModelWorkflowOverrideAsr
# Pydantic will attempt to validate against each type in order
PermittedConversationalConfigApiModelWorkflowOverrideAsr = Union[
    AsrConversationalConfigWorkflowOverride, Withheld
]
# TypeAdapter for runtime validation of PermittedConversationalConfigApiModelWorkflowOverrideAsr
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

PermittedConversationalConfigApiModelWorkflowOverrideAsr_adapter: TypeAdapter[Any] = (
    TypeAdapter(PermittedConversationalConfigApiModelWorkflowOverrideAsr)
)


# Union type for PermittedConversationalConfigApiModelWorkflowOverrideTurn
# Pydantic will attempt to validate against each type in order
PermittedConversationalConfigApiModelWorkflowOverrideTurn = Union[
    PermittedTurnConfigWorkflowOverride, Withheld
]
# TypeAdapter for runtime validation of PermittedConversationalConfigApiModelWorkflowOverrideTurn
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

PermittedConversationalConfigApiModelWorkflowOverrideTurn_adapter: TypeAdapter[Any] = (
    TypeAdapter(PermittedConversationalConfigApiModelWorkflowOverrideTurn)
)


# Union type for PermittedConversationalConfigApiModelWorkflowOverrideConversation
# Pydantic will attempt to validate against each type in order
PermittedConversationalConfigApiModelWorkflowOverrideConversation = Union[
    ConversationConfigWorkflowOverrideOutput, Withheld
]
# TypeAdapter for runtime validation of PermittedConversationalConfigApiModelWorkflowOverrideConversation
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

PermittedConversationalConfigApiModelWorkflowOverrideConversation_adapter: TypeAdapter[
    Any
] = TypeAdapter(PermittedConversationalConfigApiModelWorkflowOverrideConversation)


# Union type for PermittedConversationalConfigApiModelWorkflowOverrideLanguagePresets
# Pydantic will attempt to validate against each type in order
PermittedConversationalConfigApiModelWorkflowOverrideLanguagePresets = Union[
    Dict[str, PermittedLanguagePreset], Withheld
]
# TypeAdapter for runtime validation of PermittedConversationalConfigApiModelWorkflowOverrideLanguagePresets
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

PermittedConversationalConfigApiModelWorkflowOverrideLanguagePresets_adapter: TypeAdapter[
    Any
] = TypeAdapter(PermittedConversationalConfigApiModelWorkflowOverrideLanguagePresets)


# Union type for PermittedConversationalConfigApiModelWorkflowOverrideVad
# Pydantic will attempt to validate against each type in order
PermittedConversationalConfigApiModelWorkflowOverrideVad = Union[
    VadConfigWorkflowOverride, Withheld
]
# TypeAdapter for runtime validation of PermittedConversationalConfigApiModelWorkflowOverrideVad
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

PermittedConversationalConfigApiModelWorkflowOverrideVad_adapter: TypeAdapter[Any] = (
    TypeAdapter(PermittedConversationalConfigApiModelWorkflowOverrideVad)
)


class PermittedConversationalConfigApiModelWorkflowOverride(BaseModel):
    """PermittedConversationalConfigApiModelWorkflowOverride

    :param asr: Configuration for conversational transcription, defaults to None
    :type asr: PermittedConversationalConfigApiModelWorkflowOverrideAsr, optional
    :param turn: Configuration for turn detection, defaults to None
    :type turn: PermittedConversationalConfigApiModelWorkflowOverrideTurn, optional
    :param tts: Configuration for conversational text to speech, defaults to None
    :type tts: PermittedTtsConversationalConfigWorkflowOverride, optional
    :param conversation: Configuration for conversational events, defaults to None
    :type conversation: PermittedConversationalConfigApiModelWorkflowOverrideConversation, optional
    :param language_presets: Language presets for conversations, defaults to None
    :type language_presets: PermittedConversationalConfigApiModelWorkflowOverrideLanguagePresets, optional
    :param vad: Configuration for voice activity detection, defaults to None
    :type vad: PermittedConversationalConfigApiModelWorkflowOverrideVad, optional
    :param agent: Agent specific configuration, defaults to None
    :type agent: PermittedAgentConfigApiModelWorkflowOverride, optional
    """

    asr: Optional[PermittedConversationalConfigApiModelWorkflowOverrideAsr] = Field(
        default=None, description="Configuration for conversational transcription"
    )
    turn: Optional[PermittedConversationalConfigApiModelWorkflowOverrideTurn] = Field(
        default=None, description="Configuration for turn detection"
    )
    tts: Optional[PermittedTtsConversationalConfigWorkflowOverride] = Field(
        default=None, description="Configuration for conversational text to speech"
    )
    conversation: Optional[
        PermittedConversationalConfigApiModelWorkflowOverrideConversation
    ] = Field(default=None, description="Configuration for conversational events")
    language_presets: Optional[
        PermittedConversationalConfigApiModelWorkflowOverrideLanguagePresets
    ] = Field(default=None, description="Language presets for conversations")
    vad: Optional[PermittedConversationalConfigApiModelWorkflowOverrideVad] = Field(
        default=None, description="Configuration for voice activity detection"
    )
    agent: Optional[PermittedAgentConfigApiModelWorkflowOverride] = Field(
        default=None, description="Agent specific configuration"
    )
