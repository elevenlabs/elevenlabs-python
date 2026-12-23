from __future__ import annotations
from typing import Union
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Annotated
from pydantic import TypeAdapter
from typing import Dict
from .utils.base_model import BaseModel
from .permitted_tts_conversational_config import PermittedTtsConversationalConfig
from .permitted_conversation_config import PermittedConversationConfig
from .permitted_agent_config_api_model import PermittedAgentConfigApiModel
from .asr_conversational_config import AsrConversationalConfig
from .withheld import Withheld
from .permitted_turn_config import PermittedTurnConfig
from .permitted_language_preset import PermittedLanguagePreset
from .vad_config import VadConfig

# Union type for PermittedConversationalConfigApiModelAsr
# Pydantic will attempt to validate against each type in order
PermittedConversationalConfigApiModelAsr = Union[AsrConversationalConfig, Withheld]
# TypeAdapter for runtime validation of PermittedConversationalConfigApiModelAsr
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

PermittedConversationalConfigApiModelAsr_adapter: TypeAdapter[Any] = TypeAdapter(
    PermittedConversationalConfigApiModelAsr
)


# Union type for PermittedConversationalConfigApiModelTurn
# Pydantic will attempt to validate against each type in order
PermittedConversationalConfigApiModelTurn = Union[PermittedTurnConfig, Withheld]
# TypeAdapter for runtime validation of PermittedConversationalConfigApiModelTurn
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

PermittedConversationalConfigApiModelTurn_adapter: TypeAdapter[Any] = TypeAdapter(
    PermittedConversationalConfigApiModelTurn
)


# Union type for PermittedConversationalConfigApiModelLanguagePresets
# Pydantic will attempt to validate against each type in order
PermittedConversationalConfigApiModelLanguagePresets = Union[
    Dict[str, PermittedLanguagePreset], Withheld
]
# TypeAdapter for runtime validation of PermittedConversationalConfigApiModelLanguagePresets
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

PermittedConversationalConfigApiModelLanguagePresets_adapter: TypeAdapter[Any] = (
    TypeAdapter(PermittedConversationalConfigApiModelLanguagePresets)
)


# Union type for PermittedConversationalConfigApiModelVad
# Pydantic will attempt to validate against each type in order
PermittedConversationalConfigApiModelVad = Union[VadConfig, Withheld]
# TypeAdapter for runtime validation of PermittedConversationalConfigApiModelVad
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

PermittedConversationalConfigApiModelVad_adapter: TypeAdapter[Any] = TypeAdapter(
    PermittedConversationalConfigApiModelVad
)


class PermittedConversationalConfigApiModel(BaseModel):
    """PermittedConversationalConfigApiModel

    :param asr: Configuration for conversational transcription, defaults to None
    :type asr: PermittedConversationalConfigApiModelAsr, optional
    :param turn: Configuration for turn detection, defaults to None
    :type turn: PermittedConversationalConfigApiModelTurn, optional
    :param tts: tts, defaults to None
    :type tts: PermittedTtsConversationalConfig, optional
    :param conversation: conversation, defaults to None
    :type conversation: PermittedConversationConfig, optional
    :param language_presets: Language presets for conversations, defaults to None
    :type language_presets: PermittedConversationalConfigApiModelLanguagePresets, optional
    :param vad: Configuration for voice activity detection, defaults to None
    :type vad: PermittedConversationalConfigApiModelVad, optional
    :param agent: agent, defaults to None
    :type agent: PermittedAgentConfigApiModel, optional
    """

    asr: Optional[PermittedConversationalConfigApiModelAsr] = Field(
        default=None, description="Configuration for conversational transcription"
    )
    turn: Optional[PermittedConversationalConfigApiModelTurn] = Field(
        default=None, description="Configuration for turn detection"
    )
    tts: Optional[PermittedTtsConversationalConfig] = Field(default=None)
    conversation: Optional[PermittedConversationConfig] = Field(default=None)
    language_presets: Optional[PermittedConversationalConfigApiModelLanguagePresets] = (
        Field(default=None, description="Language presets for conversations")
    )
    vad: Optional[PermittedConversationalConfigApiModelVad] = Field(
        default=None, description="Configuration for voice activity detection"
    )
    agent: Optional[PermittedAgentConfigApiModel] = Field(default=None)
