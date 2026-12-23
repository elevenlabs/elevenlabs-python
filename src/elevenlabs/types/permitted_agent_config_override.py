from __future__ import annotations
from typing import Union
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Annotated
from pydantic import TypeAdapter
from .utils.base_model import BaseModel
from .permitted_prompt_agent_api_model_override import (
    PermittedPromptAgentApiModelOverride,
)
from .withheld import Withheld

# Union type for PermittedAgentConfigOverrideFirstMessage
# Pydantic will attempt to validate against each type in order
PermittedAgentConfigOverrideFirstMessage = Union[str, Withheld]
# TypeAdapter for runtime validation of PermittedAgentConfigOverrideFirstMessage
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

PermittedAgentConfigOverrideFirstMessage_adapter: TypeAdapter[Any] = TypeAdapter(
    PermittedAgentConfigOverrideFirstMessage
)


# Union type for PermittedAgentConfigOverrideLanguage
# Pydantic will attempt to validate against each type in order
PermittedAgentConfigOverrideLanguage = Union[str, Withheld]
# TypeAdapter for runtime validation of PermittedAgentConfigOverrideLanguage
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

PermittedAgentConfigOverrideLanguage_adapter: TypeAdapter[Any] = TypeAdapter(
    PermittedAgentConfigOverrideLanguage
)


# Union type for PermittedAgentConfigOverrideMaxConversationDurationMessage
# Pydantic will attempt to validate against each type in order
PermittedAgentConfigOverrideMaxConversationDurationMessage = Union[str, Withheld]
# TypeAdapter for runtime validation of PermittedAgentConfigOverrideMaxConversationDurationMessage
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

PermittedAgentConfigOverrideMaxConversationDurationMessage_adapter: TypeAdapter[Any] = (
    TypeAdapter(PermittedAgentConfigOverrideMaxConversationDurationMessage)
)


class PermittedAgentConfigOverride(BaseModel):
    """PermittedAgentConfigOverride

    :param first_message: If non-empty, the first message the agent will say. If empty, the agent waits for the user to start the discussion., defaults to None
    :type first_message: PermittedAgentConfigOverrideFirstMessage, optional
    :param language: Language of the agent - used for ASR and TTS, defaults to None
    :type language: PermittedAgentConfigOverrideLanguage, optional
    :param max_conversation_duration_message: If non-empty, the message the agent will send when max conversation duration is reached., defaults to None
    :type max_conversation_duration_message: PermittedAgentConfigOverrideMaxConversationDurationMessage, optional
    :param prompt: The prompt for the agent, defaults to None
    :type prompt: PermittedPromptAgentApiModelOverride, optional
    """

    first_message: Optional[PermittedAgentConfigOverrideFirstMessage] = Field(
        default=None,
        description="If non-empty, the first message the agent will say. If empty, the agent waits for the user to start the discussion.",
    )
    language: Optional[PermittedAgentConfigOverrideLanguage] = Field(
        default=None, description="Language of the agent - used for ASR and TTS"
    )
    max_conversation_duration_message: Optional[
        PermittedAgentConfigOverrideMaxConversationDurationMessage
    ] = Field(
        default=None,
        description="If non-empty, the message the agent will send when max conversation duration is reached.",
    )
    prompt: Optional[PermittedPromptAgentApiModelOverride] = Field(
        default=None, description="The prompt for the agent"
    )
