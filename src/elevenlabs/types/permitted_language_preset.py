from __future__ import annotations
from typing import Union
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Annotated
from pydantic import TypeAdapter
from .utils.base_model import BaseModel
from .permitted_conversation_config_client_override import (
    PermittedConversationConfigClientOverride,
)
from .permitted_language_preset_translation import PermittedLanguagePresetTranslation
from .withheld import Withheld


class PermittedLanguagePreset(BaseModel):
    """PermittedLanguagePreset

    :param overrides: overrides
    :type overrides: PermittedConversationConfigClientOverride
    :param first_message_translation: The translation of the first message, defaults to None
    :type first_message_translation: PermittedLanguagePresetFirstMessageTranslation, optional
    :param soft_timeout_translation: The translation of the soft timeout message, defaults to None
    :type soft_timeout_translation: PermittedLanguagePresetTranslation, optional
    :param noisy_environment_message_translation: The translation of the noisy environment message, defaults to None
    :type noisy_environment_message_translation: PermittedLanguagePresetTranslation, optional
    """

    overrides: PermittedConversationConfigClientOverride
    first_message_translation: Optional[
        PermittedLanguagePresetFirstMessageTranslation
    ] = Field(default=None, description="The translation of the first message")
    soft_timeout_translation: Optional[PermittedLanguagePresetTranslation] = Field(
        default=None, description="The translation of the soft timeout message"
    )
    noisy_environment_message_translation: Optional[
        PermittedLanguagePresetTranslation
    ] = Field(
        default=None, description="The translation of the noisy environment message"
    )


# Union type for PermittedLanguagePresetFirstMessageTranslation
# Pydantic will attempt to validate against each type in order
PermittedLanguagePresetFirstMessageTranslation = Union[
    PermittedLanguagePresetTranslation, Withheld
]
# TypeAdapter for runtime validation of PermittedLanguagePresetFirstMessageTranslation
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

PermittedLanguagePresetFirstMessageTranslation_adapter: TypeAdapter[Any] = TypeAdapter(
    PermittedLanguagePresetFirstMessageTranslation
)


# Rebuild model to resolve forward references from submodels
PermittedLanguagePreset.model_rebuild()
