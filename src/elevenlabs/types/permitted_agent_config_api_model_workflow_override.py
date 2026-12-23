from __future__ import annotations
from typing import Union
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Annotated
from pydantic import TypeAdapter
from typing import Dict
from .utils.base_model import BaseModel
from .permitted_prompt_agent_api_model_workflow_override import (
    PermittedPromptAgentApiModelWorkflowOverride,
)
from .withheld import Withheld
from .dynamic_variables_config_workflow_override import (
    DynamicVariablesConfigWorkflowOverride,
)
from .behavior_override import BehaviorOverride

# Union type for PermittedAgentConfigApiModelWorkflowOverrideFirstMessage
# Pydantic will attempt to validate against each type in order
PermittedAgentConfigApiModelWorkflowOverrideFirstMessage = Union[str, Withheld]
# TypeAdapter for runtime validation of PermittedAgentConfigApiModelWorkflowOverrideFirstMessage
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

PermittedAgentConfigApiModelWorkflowOverrideFirstMessage_adapter: TypeAdapter[Any] = (
    TypeAdapter(PermittedAgentConfigApiModelWorkflowOverrideFirstMessage)
)


# Union type for PermittedAgentConfigApiModelWorkflowOverrideLanguage
# Pydantic will attempt to validate against each type in order
PermittedAgentConfigApiModelWorkflowOverrideLanguage = Union[str, Withheld]
# TypeAdapter for runtime validation of PermittedAgentConfigApiModelWorkflowOverrideLanguage
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

PermittedAgentConfigApiModelWorkflowOverrideLanguage_adapter: TypeAdapter[Any] = (
    TypeAdapter(PermittedAgentConfigApiModelWorkflowOverrideLanguage)
)


# Union type for PermittedAgentConfigApiModelWorkflowOverrideHinglishMode
# Pydantic will attempt to validate against each type in order
PermittedAgentConfigApiModelWorkflowOverrideHinglishMode = Union[bool, Withheld]
# TypeAdapter for runtime validation of PermittedAgentConfigApiModelWorkflowOverrideHinglishMode
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

PermittedAgentConfigApiModelWorkflowOverrideHinglishMode_adapter: TypeAdapter[Any] = (
    TypeAdapter(PermittedAgentConfigApiModelWorkflowOverrideHinglishMode)
)


# Union type for PermittedAgentConfigApiModelWorkflowOverrideDynamicVariables
# Pydantic will attempt to validate against each type in order
PermittedAgentConfigApiModelWorkflowOverrideDynamicVariables = Union[
    DynamicVariablesConfigWorkflowOverride, Withheld
]
# TypeAdapter for runtime validation of PermittedAgentConfigApiModelWorkflowOverrideDynamicVariables
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

PermittedAgentConfigApiModelWorkflowOverrideDynamicVariables_adapter: TypeAdapter[
    Any
] = TypeAdapter(PermittedAgentConfigApiModelWorkflowOverrideDynamicVariables)


# Union type for PermittedAgentConfigApiModelWorkflowOverrideDisableFirstMessageInterruptions
# Pydantic will attempt to validate against each type in order
PermittedAgentConfigApiModelWorkflowOverrideDisableFirstMessageInterruptions = Union[
    bool, Withheld
]
# TypeAdapter for runtime validation of PermittedAgentConfigApiModelWorkflowOverrideDisableFirstMessageInterruptions
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

PermittedAgentConfigApiModelWorkflowOverrideDisableFirstMessageInterruptions_adapter: TypeAdapter[
    Any
] = TypeAdapter(
    PermittedAgentConfigApiModelWorkflowOverrideDisableFirstMessageInterruptions
)


# Union type for PermittedAgentConfigApiModelWorkflowOverrideMaxConversationDurationMessage
# Pydantic will attempt to validate against each type in order
PermittedAgentConfigApiModelWorkflowOverrideMaxConversationDurationMessage = Union[
    str, Withheld
]
# TypeAdapter for runtime validation of PermittedAgentConfigApiModelWorkflowOverrideMaxConversationDurationMessage
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

PermittedAgentConfigApiModelWorkflowOverrideMaxConversationDurationMessage_adapter: TypeAdapter[
    Any
] = TypeAdapter(
    PermittedAgentConfigApiModelWorkflowOverrideMaxConversationDurationMessage
)


# Union type for PermittedAgentConfigApiModelWorkflowOverrideTextBehaviorOverrides
# Pydantic will attempt to validate against each type in order
PermittedAgentConfigApiModelWorkflowOverrideTextBehaviorOverrides = Union[
    Dict[str, BehaviorOverride], Withheld
]
# TypeAdapter for runtime validation of PermittedAgentConfigApiModelWorkflowOverrideTextBehaviorOverrides
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

PermittedAgentConfigApiModelWorkflowOverrideTextBehaviorOverrides_adapter: TypeAdapter[
    Any
] = TypeAdapter(PermittedAgentConfigApiModelWorkflowOverrideTextBehaviorOverrides)


class PermittedAgentConfigApiModelWorkflowOverride(BaseModel):
    """PermittedAgentConfigApiModelWorkflowOverride

    :param first_message: If non-empty, the first message the agent will say. If empty, the agent waits for the user to start the discussion., defaults to None
    :type first_message: PermittedAgentConfigApiModelWorkflowOverrideFirstMessage, optional
    :param language: Language of the agent - used for ASR and TTS, defaults to None
    :type language: PermittedAgentConfigApiModelWorkflowOverrideLanguage, optional
    :param hinglish_mode: When enabled, the agent mixes English words and phrases into responses in Hindi, Malayalam, Telugu, or Kannada., defaults to None
    :type hinglish_mode: PermittedAgentConfigApiModelWorkflowOverrideHinglishMode, optional
    :param dynamic_variables: Configuration for dynamic variables, defaults to None
    :type dynamic_variables: PermittedAgentConfigApiModelWorkflowOverrideDynamicVariables, optional
    :param disable_first_message_interruptions: If true, the user will not be able to interrupt the agent while the first message is being delivered., defaults to None
    :type disable_first_message_interruptions: PermittedAgentConfigApiModelWorkflowOverrideDisableFirstMessageInterruptions, optional
    :param max_conversation_duration_message: If non-empty, the message the agent will send when max conversation duration is reached., defaults to None
    :type max_conversation_duration_message: PermittedAgentConfigApiModelWorkflowOverrideMaxConversationDurationMessage, optional
    :param text_behavior_overrides: Per-channel response behavior overrides for text conversations. Built-in channel defaults apply when unset., defaults to None
    :type text_behavior_overrides: PermittedAgentConfigApiModelWorkflowOverrideTextBehaviorOverrides, optional
    :param prompt: The prompt for the agent, defaults to None
    :type prompt: PermittedPromptAgentApiModelWorkflowOverride, optional
    """

    first_message: Optional[
        PermittedAgentConfigApiModelWorkflowOverrideFirstMessage
    ] = Field(
        default=None,
        description="If non-empty, the first message the agent will say. If empty, the agent waits for the user to start the discussion.",
    )
    language: Optional[PermittedAgentConfigApiModelWorkflowOverrideLanguage] = Field(
        default=None, description="Language of the agent - used for ASR and TTS"
    )
    hinglish_mode: Optional[
        PermittedAgentConfigApiModelWorkflowOverrideHinglishMode
    ] = Field(
        default=None,
        description="When enabled, the agent mixes English words and phrases into responses in Hindi, Malayalam, Telugu, or Kannada.",
    )
    dynamic_variables: Optional[
        PermittedAgentConfigApiModelWorkflowOverrideDynamicVariables
    ] = Field(default=None, description="Configuration for dynamic variables")
    disable_first_message_interruptions: Optional[
        PermittedAgentConfigApiModelWorkflowOverrideDisableFirstMessageInterruptions
    ] = Field(
        default=None,
        description="If true, the user will not be able to interrupt the agent while the first message is being delivered.",
    )
    max_conversation_duration_message: Optional[
        PermittedAgentConfigApiModelWorkflowOverrideMaxConversationDurationMessage
    ] = Field(
        default=None,
        description="If non-empty, the message the agent will send when max conversation duration is reached.",
    )
    text_behavior_overrides: Optional[
        PermittedAgentConfigApiModelWorkflowOverrideTextBehaviorOverrides
    ] = Field(
        default=None,
        description="Per-channel response behavior overrides for text conversations. Built-in channel defaults apply when unset.",
    )
    prompt: Optional[PermittedPromptAgentApiModelWorkflowOverride] = Field(
        default=None, description="The prompt for the agent"
    )
