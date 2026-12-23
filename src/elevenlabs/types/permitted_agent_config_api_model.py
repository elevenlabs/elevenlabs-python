from __future__ import annotations
from typing import Union
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Annotated
from pydantic import TypeAdapter
from typing import Dict
from .utils.base_model import BaseModel
from .permitted_dynamic_variables_config import PermittedDynamicVariablesConfig
from .permitted_prompt_agent_api_model import PermittedPromptAgentApiModel
from .withheld import Withheld
from .behavior_override import BehaviorOverride
from .subagent_config_output import SubagentConfigOutput

# Union type for PermittedAgentConfigApiModelFirstMessage
# Pydantic will attempt to validate against each type in order
PermittedAgentConfigApiModelFirstMessage = Union[str, Withheld]
# TypeAdapter for runtime validation of PermittedAgentConfigApiModelFirstMessage
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

PermittedAgentConfigApiModelFirstMessage_adapter: TypeAdapter[Any] = TypeAdapter(
    PermittedAgentConfigApiModelFirstMessage
)


# Union type for PermittedAgentConfigApiModelLanguage
# Pydantic will attempt to validate against each type in order
PermittedAgentConfigApiModelLanguage = Union[str, Withheld]
# TypeAdapter for runtime validation of PermittedAgentConfigApiModelLanguage
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

PermittedAgentConfigApiModelLanguage_adapter: TypeAdapter[Any] = TypeAdapter(
    PermittedAgentConfigApiModelLanguage
)


# Union type for PermittedAgentConfigApiModelHinglishMode
# Pydantic will attempt to validate against each type in order
PermittedAgentConfigApiModelHinglishMode = Union[bool, Withheld]
# TypeAdapter for runtime validation of PermittedAgentConfigApiModelHinglishMode
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

PermittedAgentConfigApiModelHinglishMode_adapter: TypeAdapter[Any] = TypeAdapter(
    PermittedAgentConfigApiModelHinglishMode
)


# Union type for PermittedAgentConfigApiModelDisableFirstMessageInterruptions
# Pydantic will attempt to validate against each type in order
PermittedAgentConfigApiModelDisableFirstMessageInterruptions = Union[bool, Withheld]
# TypeAdapter for runtime validation of PermittedAgentConfigApiModelDisableFirstMessageInterruptions
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

PermittedAgentConfigApiModelDisableFirstMessageInterruptions_adapter: TypeAdapter[
    Any
] = TypeAdapter(PermittedAgentConfigApiModelDisableFirstMessageInterruptions)


# Union type for PermittedAgentConfigApiModelMaxConversationDurationMessage
# Pydantic will attempt to validate against each type in order
PermittedAgentConfigApiModelMaxConversationDurationMessage = Union[str, Withheld]
# TypeAdapter for runtime validation of PermittedAgentConfigApiModelMaxConversationDurationMessage
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

PermittedAgentConfigApiModelMaxConversationDurationMessage_adapter: TypeAdapter[Any] = (
    TypeAdapter(PermittedAgentConfigApiModelMaxConversationDurationMessage)
)


# Union type for PermittedAgentConfigApiModelTextBehaviorOverrides
# Pydantic will attempt to validate against each type in order
PermittedAgentConfigApiModelTextBehaviorOverrides = Union[
    Dict[str, BehaviorOverride], Withheld
]
# TypeAdapter for runtime validation of PermittedAgentConfigApiModelTextBehaviorOverrides
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

PermittedAgentConfigApiModelTextBehaviorOverrides_adapter: TypeAdapter[Any] = (
    TypeAdapter(PermittedAgentConfigApiModelTextBehaviorOverrides)
)


# Union type for PermittedAgentConfigApiModelSubagentConfig
# Pydantic will attempt to validate against each type in order
PermittedAgentConfigApiModelSubagentConfig = Union[SubagentConfigOutput, Withheld]
# TypeAdapter for runtime validation of PermittedAgentConfigApiModelSubagentConfig
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

PermittedAgentConfigApiModelSubagentConfig_adapter: TypeAdapter[Any] = TypeAdapter(
    PermittedAgentConfigApiModelSubagentConfig
)


class PermittedAgentConfigApiModel(BaseModel):
    """PermittedAgentConfigApiModel

    :param first_message: If non-empty, the first message the agent will say. If empty, the agent waits for the user to start the discussion., defaults to None
    :type first_message: PermittedAgentConfigApiModelFirstMessage, optional
    :param language: Language of the agent - used for ASR and TTS, defaults to None
    :type language: PermittedAgentConfigApiModelLanguage, optional
    :param hinglish_mode: When enabled, the agent mixes English words and phrases into responses in Hindi, Malayalam, Telugu, or Kannada., defaults to None
    :type hinglish_mode: PermittedAgentConfigApiModelHinglishMode, optional
    :param dynamic_variables: dynamic_variables, defaults to None
    :type dynamic_variables: PermittedDynamicVariablesConfig, optional
    :param disable_first_message_interruptions: If true, the user will not be able to interrupt the agent while the first message is being delivered., defaults to None
    :type disable_first_message_interruptions: PermittedAgentConfigApiModelDisableFirstMessageInterruptions, optional
    :param max_conversation_duration_message: If non-empty, the message the agent will send when max conversation duration is reached., defaults to None
    :type max_conversation_duration_message: PermittedAgentConfigApiModelMaxConversationDurationMessage, optional
    :param text_behavior_overrides: Per-channel response behavior overrides for text conversations. Built-in channel defaults apply when unset., defaults to None
    :type text_behavior_overrides: PermittedAgentConfigApiModelTextBehaviorOverrides, optional
    :param subagent_config: Agents this agent can hand a single turn to. They don't see this conversation., defaults to None
    :type subagent_config: PermittedAgentConfigApiModelSubagentConfig, optional
    :param prompt: prompt, defaults to None
    :type prompt: PermittedPromptAgentApiModel, optional
    """

    first_message: Optional[PermittedAgentConfigApiModelFirstMessage] = Field(
        default=None,
        description="If non-empty, the first message the agent will say. If empty, the agent waits for the user to start the discussion.",
    )
    language: Optional[PermittedAgentConfigApiModelLanguage] = Field(
        default=None, description="Language of the agent - used for ASR and TTS"
    )
    hinglish_mode: Optional[PermittedAgentConfigApiModelHinglishMode] = Field(
        default=None,
        description="When enabled, the agent mixes English words and phrases into responses in Hindi, Malayalam, Telugu, or Kannada.",
    )
    dynamic_variables: Optional[PermittedDynamicVariablesConfig] = Field(default=None)
    disable_first_message_interruptions: Optional[
        PermittedAgentConfigApiModelDisableFirstMessageInterruptions
    ] = Field(
        default=None,
        description="If true, the user will not be able to interrupt the agent while the first message is being delivered.",
    )
    max_conversation_duration_message: Optional[
        PermittedAgentConfigApiModelMaxConversationDurationMessage
    ] = Field(
        default=None,
        description="If non-empty, the message the agent will send when max conversation duration is reached.",
    )
    text_behavior_overrides: Optional[
        PermittedAgentConfigApiModelTextBehaviorOverrides
    ] = Field(
        default=None,
        description="Per-channel response behavior overrides for text conversations. Built-in channel defaults apply when unset.",
    )
    subagent_config: Optional[PermittedAgentConfigApiModelSubagentConfig] = Field(
        default=None,
        description="Agents this agent can hand a single turn to. They don't see this conversation.",
    )
    prompt: Optional[PermittedPromptAgentApiModel] = Field(default=None)
