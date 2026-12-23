from __future__ import annotations
from typing import Union
from typing import List
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Annotated
from pydantic import TypeAdapter
from .utils.base_model import BaseModel
from .withheld import Withheld

# Union type for PermittedSoftTimeoutConfigWorkflowOverrideTimeoutSeconds
# Pydantic will attempt to validate against each type in order
PermittedSoftTimeoutConfigWorkflowOverrideTimeoutSeconds = Union[float, Withheld]
# TypeAdapter for runtime validation of PermittedSoftTimeoutConfigWorkflowOverrideTimeoutSeconds
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

PermittedSoftTimeoutConfigWorkflowOverrideTimeoutSeconds_adapter: TypeAdapter[Any] = (
    TypeAdapter(PermittedSoftTimeoutConfigWorkflowOverrideTimeoutSeconds)
)


# Union type for PermittedSoftTimeoutConfigWorkflowOverrideMessage
# Pydantic will attempt to validate against each type in order
PermittedSoftTimeoutConfigWorkflowOverrideMessage = Union[str, Withheld]
# TypeAdapter for runtime validation of PermittedSoftTimeoutConfigWorkflowOverrideMessage
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

PermittedSoftTimeoutConfigWorkflowOverrideMessage_adapter: TypeAdapter[Any] = (
    TypeAdapter(PermittedSoftTimeoutConfigWorkflowOverrideMessage)
)


# Union type for PermittedSoftTimeoutConfigWorkflowOverrideAdditionalSoftTimeoutMessages
# Pydantic will attempt to validate against each type in order
PermittedSoftTimeoutConfigWorkflowOverrideAdditionalSoftTimeoutMessages = Union[
    List[str], Withheld
]
# TypeAdapter for runtime validation of PermittedSoftTimeoutConfigWorkflowOverrideAdditionalSoftTimeoutMessages
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

PermittedSoftTimeoutConfigWorkflowOverrideAdditionalSoftTimeoutMessages_adapter: TypeAdapter[
    Any
] = TypeAdapter(PermittedSoftTimeoutConfigWorkflowOverrideAdditionalSoftTimeoutMessages)


# Union type for PermittedSoftTimeoutConfigWorkflowOverrideUseLlmGeneratedMessage
# Pydantic will attempt to validate against each type in order
PermittedSoftTimeoutConfigWorkflowOverrideUseLlmGeneratedMessage = Union[bool, Withheld]
# TypeAdapter for runtime validation of PermittedSoftTimeoutConfigWorkflowOverrideUseLlmGeneratedMessage
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

PermittedSoftTimeoutConfigWorkflowOverrideUseLlmGeneratedMessage_adapter: TypeAdapter[
    Any
] = TypeAdapter(PermittedSoftTimeoutConfigWorkflowOverrideUseLlmGeneratedMessage)


# Union type for PermittedSoftTimeoutConfigWorkflowOverrideRandomizeFillers
# Pydantic will attempt to validate against each type in order
PermittedSoftTimeoutConfigWorkflowOverrideRandomizeFillers = Union[bool, Withheld]
# TypeAdapter for runtime validation of PermittedSoftTimeoutConfigWorkflowOverrideRandomizeFillers
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

PermittedSoftTimeoutConfigWorkflowOverrideRandomizeFillers_adapter: TypeAdapter[Any] = (
    TypeAdapter(PermittedSoftTimeoutConfigWorkflowOverrideRandomizeFillers)
)


# Union type for PermittedSoftTimeoutConfigWorkflowOverrideMaxSoftTimeoutsPerGeneration
# Pydantic will attempt to validate against each type in order
PermittedSoftTimeoutConfigWorkflowOverrideMaxSoftTimeoutsPerGeneration = Union[
    int, Withheld
]
# TypeAdapter for runtime validation of PermittedSoftTimeoutConfigWorkflowOverrideMaxSoftTimeoutsPerGeneration
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

PermittedSoftTimeoutConfigWorkflowOverrideMaxSoftTimeoutsPerGeneration_adapter: TypeAdapter[
    Any
] = TypeAdapter(PermittedSoftTimeoutConfigWorkflowOverrideMaxSoftTimeoutsPerGeneration)


# Union type for PermittedSoftTimeoutConfigWorkflowOverridePauseAfterFiller
# Pydantic will attempt to validate against each type in order
PermittedSoftTimeoutConfigWorkflowOverridePauseAfterFiller = Union[bool, Withheld]
# TypeAdapter for runtime validation of PermittedSoftTimeoutConfigWorkflowOverridePauseAfterFiller
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

PermittedSoftTimeoutConfigWorkflowOverridePauseAfterFiller_adapter: TypeAdapter[Any] = (
    TypeAdapter(PermittedSoftTimeoutConfigWorkflowOverridePauseAfterFiller)
)


# Union type for PermittedSoftTimeoutConfigWorkflowOverrideLlmGeneratedMessagePromptOverride
# Pydantic will attempt to validate against each type in order
PermittedSoftTimeoutConfigWorkflowOverrideLlmGeneratedMessagePromptOverride = Union[
    str, Withheld
]
# TypeAdapter for runtime validation of PermittedSoftTimeoutConfigWorkflowOverrideLlmGeneratedMessagePromptOverride
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

PermittedSoftTimeoutConfigWorkflowOverrideLlmGeneratedMessagePromptOverride_adapter: TypeAdapter[
    Any
] = TypeAdapter(
    PermittedSoftTimeoutConfigWorkflowOverrideLlmGeneratedMessagePromptOverride
)


# Union type for PermittedSoftTimeoutConfigWorkflowOverrideDisableUntilFirstUserMessage
# Pydantic will attempt to validate against each type in order
PermittedSoftTimeoutConfigWorkflowOverrideDisableUntilFirstUserMessage = Union[
    bool, Withheld
]
# TypeAdapter for runtime validation of PermittedSoftTimeoutConfigWorkflowOverrideDisableUntilFirstUserMessage
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

PermittedSoftTimeoutConfigWorkflowOverrideDisableUntilFirstUserMessage_adapter: TypeAdapter[
    Any
] = TypeAdapter(PermittedSoftTimeoutConfigWorkflowOverrideDisableUntilFirstUserMessage)


class PermittedSoftTimeoutConfigWorkflowOverride(BaseModel):
    """PermittedSoftTimeoutConfigWorkflowOverride

    :param timeout_seconds: Time in seconds before showing the predefined message while waiting for LLM response. Set to -1 to disable., defaults to None
    :type timeout_seconds: PermittedSoftTimeoutConfigWorkflowOverrideTimeoutSeconds, optional
    :param message: Message to show when the first soft timeout is reached while waiting for LLM response. Supports dynamic variables (e.g., {{system__time}}, {{custom_variable}})., defaults to None
    :type message: PermittedSoftTimeoutConfigWorkflowOverrideMessage, optional
    :param additional_soft_timeout_messages: Extra static filler messages for subsequent soft timeouts in the same LLM generation. The first timeout uses `message`. If fewer messages are configured than `max_soft_timeouts_per_generation`, the last configured message is repeated; otherwise a built-in filler is used., defaults to None
    :type additional_soft_timeout_messages: PermittedSoftTimeoutConfigWorkflowOverrideAdditionalSoftTimeoutMessages, optional
    :param use_llm_generated_message: If enabled, the soft timeout message will be generated dynamically instead of using the static message., defaults to None
    :type use_llm_generated_message: PermittedSoftTimeoutConfigWorkflowOverrideUseLlmGeneratedMessage, optional
    :param randomize_fillers: If enabled, shuffle the order of static soft timeout messages once at the start of each turn. Only applies when use_llm_generated_message is false., defaults to None
    :type randomize_fillers: PermittedSoftTimeoutConfigWorkflowOverrideRandomizeFillers, optional
    :param max_soft_timeouts_per_generation: Maximum filler messages while waiting for a single LLM response. Fires every timeout_seconds until the LLM streams content or this limit is reached., defaults to None
    :type max_soft_timeouts_per_generation: PermittedSoftTimeoutConfigWorkflowOverrideMaxSoftTimeoutsPerGeneration, optional
    :param pause_after_filler: If enabled, leave a short pause after a filler message before the agent's response, so the two do not run together., defaults to None
    :type pause_after_filler: PermittedSoftTimeoutConfigWorkflowOverridePauseAfterFiller, optional
    :param llm_generated_message_prompt_override: Custom prompt for generating the soft timeout filler message when use_llm_generated_message is enabled. Recent conversation context is provided as a separate user message. If not set, the default prompt will be used. Supports dynamic variables (e.g., {{system__time}}, {{custom_variable}})., defaults to None
    :type llm_generated_message_prompt_override: PermittedSoftTimeoutConfigWorkflowOverrideLlmGeneratedMessagePromptOverride, optional
    :param disable_until_first_user_message: When true, soft timeout fillers are suppressed until the conversation has at least one real user message. Prevents fillers during the agent's opening turn (e.g. workflow generate-immediately / tool calls before the user speaks)., defaults to None
    :type disable_until_first_user_message: PermittedSoftTimeoutConfigWorkflowOverrideDisableUntilFirstUserMessage, optional
    """

    timeout_seconds: Optional[
        PermittedSoftTimeoutConfigWorkflowOverrideTimeoutSeconds
    ] = Field(
        default=None,
        description="Time in seconds before showing the predefined message while waiting for LLM response. Set to -1 to disable.",
    )
    message: Optional[PermittedSoftTimeoutConfigWorkflowOverrideMessage] = Field(
        default=None,
        description="Message to show when the first soft timeout is reached while waiting for LLM response. Supports dynamic variables (e.g., {{system__time}}, {{custom_variable}}).",
    )
    additional_soft_timeout_messages: Optional[
        PermittedSoftTimeoutConfigWorkflowOverrideAdditionalSoftTimeoutMessages
    ] = Field(
        default=None,
        description="Extra static filler messages for subsequent soft timeouts in the same LLM generation. The first timeout uses `message`. If fewer messages are configured than `max_soft_timeouts_per_generation`, the last configured message is repeated; otherwise a built-in filler is used.",
    )
    use_llm_generated_message: Optional[
        PermittedSoftTimeoutConfigWorkflowOverrideUseLlmGeneratedMessage
    ] = Field(
        default=None,
        description="If enabled, the soft timeout message will be generated dynamically instead of using the static message.",
    )
    randomize_fillers: Optional[
        PermittedSoftTimeoutConfigWorkflowOverrideRandomizeFillers
    ] = Field(
        default=None,
        description="If enabled, shuffle the order of static soft timeout messages once at the start of each turn. Only applies when use_llm_generated_message is false.",
    )
    max_soft_timeouts_per_generation: Optional[
        PermittedSoftTimeoutConfigWorkflowOverrideMaxSoftTimeoutsPerGeneration
    ] = Field(
        default=None,
        description="Maximum filler messages while waiting for a single LLM response. Fires every timeout_seconds until the LLM streams content or this limit is reached.",
    )
    pause_after_filler: Optional[
        PermittedSoftTimeoutConfigWorkflowOverridePauseAfterFiller
    ] = Field(
        default=None,
        description="If enabled, leave a short pause after a filler message before the agent's response, so the two do not run together.",
    )
    llm_generated_message_prompt_override: Optional[
        PermittedSoftTimeoutConfigWorkflowOverrideLlmGeneratedMessagePromptOverride
    ] = Field(
        default=None,
        description="Custom prompt for generating the soft timeout filler message when use_llm_generated_message is enabled. Recent conversation context is provided as a separate user message. If not set, the default prompt will be used. Supports dynamic variables (e.g., {{system__time}}, {{custom_variable}}).",
    )
    disable_until_first_user_message: Optional[
        PermittedSoftTimeoutConfigWorkflowOverrideDisableUntilFirstUserMessage
    ] = Field(
        default=None,
        description="When true, soft timeout fillers are suppressed until the conversation has at least one real user message. Prevents fillers during the agent's opening turn (e.g. workflow generate-immediately / tool calls before the user speaks).",
    )
