from __future__ import annotations
from typing import Union
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Annotated
from pydantic import TypeAdapter
from .utils.base_model import BaseModel
from .permitted_tts_conversational_config_override import (
    PermittedTtsConversationalConfigOverride,
)
from .permitted_agent_config_override import PermittedAgentConfigOverride
from .asr_conversational_config_override import AsrConversationalConfigOverride
from .withheld import Withheld
from .turn_config_override import TurnConfigOverride
from .conversation_config_override import ConversationConfigOverride

# Union type for PermittedConversationConfigClientOverrideAsr
# Pydantic will attempt to validate against each type in order
PermittedConversationConfigClientOverrideAsr = Union[
    AsrConversationalConfigOverride, Withheld
]
# TypeAdapter for runtime validation of PermittedConversationConfigClientOverrideAsr
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

PermittedConversationConfigClientOverrideAsr_adapter: TypeAdapter[Any] = TypeAdapter(
    PermittedConversationConfigClientOverrideAsr
)


# Union type for PermittedConversationConfigClientOverrideTurn
# Pydantic will attempt to validate against each type in order
PermittedConversationConfigClientOverrideTurn = Union[TurnConfigOverride, Withheld]
# TypeAdapter for runtime validation of PermittedConversationConfigClientOverrideTurn
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

PermittedConversationConfigClientOverrideTurn_adapter: TypeAdapter[Any] = TypeAdapter(
    PermittedConversationConfigClientOverrideTurn
)


# Union type for PermittedConversationConfigClientOverrideConversation
# Pydantic will attempt to validate against each type in order
PermittedConversationConfigClientOverrideConversation = Union[
    ConversationConfigOverride, Withheld
]
# TypeAdapter for runtime validation of PermittedConversationConfigClientOverrideConversation
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

PermittedConversationConfigClientOverrideConversation_adapter: TypeAdapter[Any] = (
    TypeAdapter(PermittedConversationConfigClientOverrideConversation)
)


class PermittedConversationConfigClientOverride(BaseModel):
    """PermittedConversationConfigClientOverride

    :param asr: Configuration for conversational transcription, defaults to None
    :type asr: PermittedConversationConfigClientOverrideAsr, optional
    :param turn: Configuration for turn detection, defaults to None
    :type turn: PermittedConversationConfigClientOverrideTurn, optional
    :param tts: Configuration for conversational text to speech, defaults to None
    :type tts: PermittedTtsConversationalConfigOverride, optional
    :param conversation: Configuration for conversational events, defaults to None
    :type conversation: PermittedConversationConfigClientOverrideConversation, optional
    :param agent: Agent specific configuration, defaults to None
    :type agent: PermittedAgentConfigOverride, optional
    """

    asr: Optional[PermittedConversationConfigClientOverrideAsr] = Field(
        default=None, description="Configuration for conversational transcription"
    )
    turn: Optional[PermittedConversationConfigClientOverrideTurn] = Field(
        default=None, description="Configuration for turn detection"
    )
    tts: Optional[PermittedTtsConversationalConfigOverride] = Field(
        default=None, description="Configuration for conversational text to speech"
    )
    conversation: Optional[PermittedConversationConfigClientOverrideConversation] = (
        Field(default=None, description="Configuration for conversational events")
    )
    agent: Optional[PermittedAgentConfigOverride] = Field(
        default=None, description="Agent specific configuration"
    )
