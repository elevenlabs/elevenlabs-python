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

# Union type for PermittedSoftTimeoutConfigTimeoutSeconds
# Pydantic will attempt to validate against each type in order
PermittedSoftTimeoutConfigTimeoutSeconds = Union[float, Withheld]
# TypeAdapter for runtime validation of PermittedSoftTimeoutConfigTimeoutSeconds
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

PermittedSoftTimeoutConfigTimeoutSeconds_adapter: TypeAdapter[Any] = TypeAdapter(
    PermittedSoftTimeoutConfigTimeoutSeconds
)


# Union type for PermittedSoftTimeoutConfigMessage
# Pydantic will attempt to validate against each type in order
PermittedSoftTimeoutConfigMessage = Union[str, Withheld]
# TypeAdapter for runtime validation of PermittedSoftTimeoutConfigMessage
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

PermittedSoftTimeoutConfigMessage_adapter: TypeAdapter[Any] = TypeAdapter(
    PermittedSoftTimeoutConfigMessage
)


# Union type for PermittedSoftTimeoutConfigAdditionalSoftTimeoutMessages
# Pydantic will attempt to validate against each type in order
PermittedSoftTimeoutConfigAdditionalSoftTimeoutMessages = Union[List[str], Withheld]
# TypeAdapter for runtime validation of PermittedSoftTimeoutConfigAdditionalSoftTimeoutMessages
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

PermittedSoftTimeoutConfigAdditionalSoftTimeoutMessages_adapter: TypeAdapter[Any] = (
    TypeAdapter(PermittedSoftTimeoutConfigAdditionalSoftTimeoutMessages)
)


# Union type for PermittedSoftTimeoutConfigUseLlmGeneratedMessage
# Pydantic will attempt to validate against each type in order
PermittedSoftTimeoutConfigUseLlmGeneratedMessage = Union[bool, Withheld]
# TypeAdapter for runtime validation of PermittedSoftTimeoutConfigUseLlmGeneratedMessage
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

PermittedSoftTimeoutConfigUseLlmGeneratedMessage_adapter: TypeAdapter[Any] = (
    TypeAdapter(PermittedSoftTimeoutConfigUseLlmGeneratedMessage)
)


# Union type for PermittedSoftTimeoutConfigRandomizeFillers
# Pydantic will attempt to validate against each type in order
PermittedSoftTimeoutConfigRandomizeFillers = Union[bool, Withheld]
# TypeAdapter for runtime validation of PermittedSoftTimeoutConfigRandomizeFillers
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

PermittedSoftTimeoutConfigRandomizeFillers_adapter: TypeAdapter[Any] = TypeAdapter(
    PermittedSoftTimeoutConfigRandomizeFillers
)


# Union type for PermittedSoftTimeoutConfigMaxSoftTimeoutsPerGeneration
# Pydantic will attempt to validate against each type in order
PermittedSoftTimeoutConfigMaxSoftTimeoutsPerGeneration = Union[int, Withheld]
# TypeAdapter for runtime validation of PermittedSoftTimeoutConfigMaxSoftTimeoutsPerGeneration
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

PermittedSoftTimeoutConfigMaxSoftTimeoutsPerGeneration_adapter: TypeAdapter[Any] = (
    TypeAdapter(PermittedSoftTimeoutConfigMaxSoftTimeoutsPerGeneration)
)


# Union type for PermittedSoftTimeoutConfigPauseAfterFiller
# Pydantic will attempt to validate against each type in order
PermittedSoftTimeoutConfigPauseAfterFiller = Union[bool, Withheld]
# TypeAdapter for runtime validation of PermittedSoftTimeoutConfigPauseAfterFiller
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

PermittedSoftTimeoutConfigPauseAfterFiller_adapter: TypeAdapter[Any] = TypeAdapter(
    PermittedSoftTimeoutConfigPauseAfterFiller
)


# Union type for PermittedSoftTimeoutConfigLlmGeneratedMessagePromptOverride
# Pydantic will attempt to validate against each type in order
PermittedSoftTimeoutConfigLlmGeneratedMessagePromptOverride = Union[str, Withheld]
# TypeAdapter for runtime validation of PermittedSoftTimeoutConfigLlmGeneratedMessagePromptOverride
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

PermittedSoftTimeoutConfigLlmGeneratedMessagePromptOverride_adapter: TypeAdapter[
    Any
] = TypeAdapter(PermittedSoftTimeoutConfigLlmGeneratedMessagePromptOverride)


# Union type for PermittedSoftTimeoutConfigDisableUntilFirstUserMessage
# Pydantic will attempt to validate against each type in order
PermittedSoftTimeoutConfigDisableUntilFirstUserMessage = Union[bool, Withheld]
# TypeAdapter for runtime validation of PermittedSoftTimeoutConfigDisableUntilFirstUserMessage
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

PermittedSoftTimeoutConfigDisableUntilFirstUserMessage_adapter: TypeAdapter[Any] = (
    TypeAdapter(PermittedSoftTimeoutConfigDisableUntilFirstUserMessage)
)


class PermittedSoftTimeoutConfig(BaseModel):
    """PermittedSoftTimeoutConfig

    :param timeout_seconds: Time in seconds before showing the predefined message while waiting for LLM response. Set to -1 to disable., defaults to None
    :type timeout_seconds: PermittedSoftTimeoutConfigTimeoutSeconds, optional
    :param message: Message to show when the first soft timeout is reached while waiting for LLM response. Supports dynamic variables (e.g., {{system__time}}, {{custom_variable}})., defaults to None
    :type message: PermittedSoftTimeoutConfigMessage, optional
    :param additional_soft_timeout_messages: Extra static filler messages for subsequent soft timeouts in the same LLM generation. The first timeout uses `message`. If fewer messages are configured than `max_soft_timeouts_per_generation`, the last configured message is repeated; otherwise a built-in filler is used., defaults to None
    :type additional_soft_timeout_messages: PermittedSoftTimeoutConfigAdditionalSoftTimeoutMessages, optional
    :param use_llm_generated_message: If enabled, the soft timeout message will be generated dynamically instead of using the static message., defaults to None
    :type use_llm_generated_message: PermittedSoftTimeoutConfigUseLlmGeneratedMessage, optional
    :param randomize_fillers: If enabled, shuffle the order of static soft timeout messages once at the start of each turn. Only applies when use_llm_generated_message is false., defaults to None
    :type randomize_fillers: PermittedSoftTimeoutConfigRandomizeFillers, optional
    :param max_soft_timeouts_per_generation: Maximum filler messages while waiting for a single LLM response. Fires every timeout_seconds until the LLM streams content or this limit is reached., defaults to None
    :type max_soft_timeouts_per_generation: PermittedSoftTimeoutConfigMaxSoftTimeoutsPerGeneration, optional
    :param pause_after_filler: If enabled, leave a short pause after a filler message before the agent's response, so the two do not run together., defaults to None
    :type pause_after_filler: PermittedSoftTimeoutConfigPauseAfterFiller, optional
    :param llm_generated_message_prompt_override: Custom prompt for generating the soft timeout filler message when use_llm_generated_message is enabled. Recent conversation context is provided as a separate user message. If not set, the default prompt will be used. Supports dynamic variables (e.g., {{system__time}}, {{custom_variable}})., defaults to None
    :type llm_generated_message_prompt_override: PermittedSoftTimeoutConfigLlmGeneratedMessagePromptOverride, optional
    :param disable_until_first_user_message: When true, soft timeout fillers are suppressed until the conversation has at least one real user message. Prevents fillers during the agent's opening turn (e.g. workflow generate-immediately / tool calls before the user speaks)., defaults to None
    :type disable_until_first_user_message: PermittedSoftTimeoutConfigDisableUntilFirstUserMessage, optional
    """

    timeout_seconds: Optional[PermittedSoftTimeoutConfigTimeoutSeconds] = Field(
        default=None,
        description="Time in seconds before showing the predefined message while waiting for LLM response. Set to -1 to disable.",
    )
    message: Optional[PermittedSoftTimeoutConfigMessage] = Field(
        default=None,
        description="Message to show when the first soft timeout is reached while waiting for LLM response. Supports dynamic variables (e.g., {{system__time}}, {{custom_variable}}).",
    )
    additional_soft_timeout_messages: Optional[
        PermittedSoftTimeoutConfigAdditionalSoftTimeoutMessages
    ] = Field(
        default=None,
        description="Extra static filler messages for subsequent soft timeouts in the same LLM generation. The first timeout uses `message`. If fewer messages are configured than `max_soft_timeouts_per_generation`, the last configured message is repeated; otherwise a built-in filler is used.",
    )
    use_llm_generated_message: Optional[
        PermittedSoftTimeoutConfigUseLlmGeneratedMessage
    ] = Field(
        default=None,
        description="If enabled, the soft timeout message will be generated dynamically instead of using the static message.",
    )
    randomize_fillers: Optional[PermittedSoftTimeoutConfigRandomizeFillers] = Field(
        default=None,
        description="If enabled, shuffle the order of static soft timeout messages once at the start of each turn. Only applies when use_llm_generated_message is false.",
    )
    max_soft_timeouts_per_generation: Optional[
        PermittedSoftTimeoutConfigMaxSoftTimeoutsPerGeneration
    ] = Field(
        default=None,
        description="Maximum filler messages while waiting for a single LLM response. Fires every timeout_seconds until the LLM streams content or this limit is reached.",
    )
    pause_after_filler: Optional[PermittedSoftTimeoutConfigPauseAfterFiller] = Field(
        default=None,
        description="If enabled, leave a short pause after a filler message before the agent's response, so the two do not run together.",
    )
    llm_generated_message_prompt_override: Optional[
        PermittedSoftTimeoutConfigLlmGeneratedMessagePromptOverride
    ] = Field(
        default=None,
        description="Custom prompt for generating the soft timeout filler message when use_llm_generated_message is enabled. Recent conversation context is provided as a separate user message. If not set, the default prompt will be used. Supports dynamic variables (e.g., {{system__time}}, {{custom_variable}}).",
    )
    disable_until_first_user_message: Optional[
        PermittedSoftTimeoutConfigDisableUntilFirstUserMessage
    ] = Field(
        default=None,
        description="When true, soft timeout fillers are suppressed until the conversation has at least one real user message. Prevents fillers during the agent's opening turn (e.g. workflow generate-immediately / tool calls before the user speaks).",
    )
