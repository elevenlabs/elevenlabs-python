from __future__ import annotations
from typing import Union
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Annotated
from pydantic import TypeAdapter
from .utils.base_model import BaseModel
from .withheld import Withheld
from .conversation_history_redaction_config import ConversationHistoryRedactionConfig
from .user_memory_settings_output import UserMemorySettingsOutput

# Union type for PermittedPrivacyConfigRecordVoice
# Pydantic will attempt to validate against each type in order
PermittedPrivacyConfigRecordVoice = Union[bool, Withheld]
# TypeAdapter for runtime validation of PermittedPrivacyConfigRecordVoice
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

PermittedPrivacyConfigRecordVoice_adapter: TypeAdapter[Any] = TypeAdapter(
    PermittedPrivacyConfigRecordVoice
)


# Union type for PermittedPrivacyConfigRetentionDays
# Pydantic will attempt to validate against each type in order
PermittedPrivacyConfigRetentionDays = Union[int, Withheld]
# TypeAdapter for runtime validation of PermittedPrivacyConfigRetentionDays
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

PermittedPrivacyConfigRetentionDays_adapter: TypeAdapter[Any] = TypeAdapter(
    PermittedPrivacyConfigRetentionDays
)


# Union type for PermittedPrivacyConfigDeleteTranscriptAndPii
# Pydantic will attempt to validate against each type in order
PermittedPrivacyConfigDeleteTranscriptAndPii = Union[bool, Withheld]
# TypeAdapter for runtime validation of PermittedPrivacyConfigDeleteTranscriptAndPii
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

PermittedPrivacyConfigDeleteTranscriptAndPii_adapter: TypeAdapter[Any] = TypeAdapter(
    PermittedPrivacyConfigDeleteTranscriptAndPii
)


# Union type for PermittedPrivacyConfigDeleteAudio
# Pydantic will attempt to validate against each type in order
PermittedPrivacyConfigDeleteAudio = Union[bool, Withheld]
# TypeAdapter for runtime validation of PermittedPrivacyConfigDeleteAudio
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

PermittedPrivacyConfigDeleteAudio_adapter: TypeAdapter[Any] = TypeAdapter(
    PermittedPrivacyConfigDeleteAudio
)


# Union type for PermittedPrivacyConfigApplyToExistingConversations
# Pydantic will attempt to validate against each type in order
PermittedPrivacyConfigApplyToExistingConversations = Union[bool, Withheld]
# TypeAdapter for runtime validation of PermittedPrivacyConfigApplyToExistingConversations
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

PermittedPrivacyConfigApplyToExistingConversations_adapter: TypeAdapter[Any] = (
    TypeAdapter(PermittedPrivacyConfigApplyToExistingConversations)
)


# Union type for PermittedPrivacyConfigConversationHistoryRedaction
# Pydantic will attempt to validate against each type in order
PermittedPrivacyConfigConversationHistoryRedaction = Union[
    ConversationHistoryRedactionConfig, Withheld
]
# TypeAdapter for runtime validation of PermittedPrivacyConfigConversationHistoryRedaction
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

PermittedPrivacyConfigConversationHistoryRedaction_adapter: TypeAdapter[Any] = (
    TypeAdapter(PermittedPrivacyConfigConversationHistoryRedaction)
)


# Union type for PermittedPrivacyConfigUserMemory
# Pydantic will attempt to validate against each type in order
PermittedPrivacyConfigUserMemory = Union[UserMemorySettingsOutput, Withheld]
# TypeAdapter for runtime validation of PermittedPrivacyConfigUserMemory
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

PermittedPrivacyConfigUserMemory_adapter: TypeAdapter[Any] = TypeAdapter(
    PermittedPrivacyConfigUserMemory
)


class PermittedPrivacyConfig(BaseModel):
    """PermittedPrivacyConfig

    :param record_voice: Whether to record the conversation, defaults to None
    :type record_voice: PermittedPrivacyConfigRecordVoice, optional
    :param retention_days: The number of days to retain the conversation. -1 indicates there is no retention limit, defaults to None
    :type retention_days: PermittedPrivacyConfigRetentionDays, optional
    :param delete_transcript_and_pii: Whether to delete the transcript and PII, defaults to None
    :type delete_transcript_and_pii: PermittedPrivacyConfigDeleteTranscriptAndPii, optional
    :param delete_audio: Whether to delete the audio, defaults to None
    :type delete_audio: PermittedPrivacyConfigDeleteAudio, optional
    :param apply_to_existing_conversations: Whether to apply the privacy settings to existing conversations, defaults to None
    :type apply_to_existing_conversations: PermittedPrivacyConfigApplyToExistingConversations, optional
    :param zero_retention_mode: Whether to enable zero retention mode - no PII data is stored, defaults to None
    :type zero_retention_mode: bool, optional
    :param conversation_history_redaction: Config for PII redaction in the conversation history, defaults to None
    :type conversation_history_redaction: PermittedPrivacyConfigConversationHistoryRedaction, optional
    :param user_memory: Whether this agent remembers returning end users, and how much. Changing these settings requires permission to edit the agent's memories. Not available in zero retention mode., defaults to None
    :type user_memory: PermittedPrivacyConfigUserMemory, optional
    """

    record_voice: Optional[PermittedPrivacyConfigRecordVoice] = Field(
        default=None, description="Whether to record the conversation"
    )
    retention_days: Optional[PermittedPrivacyConfigRetentionDays] = Field(
        default=None,
        description="The number of days to retain the conversation. -1 indicates there is no retention limit",
    )
    delete_transcript_and_pii: Optional[
        PermittedPrivacyConfigDeleteTranscriptAndPii
    ] = Field(default=None, description="Whether to delete the transcript and PII")
    delete_audio: Optional[PermittedPrivacyConfigDeleteAudio] = Field(
        default=None, description="Whether to delete the audio"
    )
    apply_to_existing_conversations: Optional[
        PermittedPrivacyConfigApplyToExistingConversations
    ] = Field(
        default=None,
        description="Whether to apply the privacy settings to existing conversations",
    )
    zero_retention_mode: Optional[bool] = Field(
        default=None,
        description="Whether to enable zero retention mode - no PII data is stored",
    )
    conversation_history_redaction: Optional[
        PermittedPrivacyConfigConversationHistoryRedaction
    ] = Field(
        default=None, description="Config for PII redaction in the conversation history"
    )
    user_memory: Optional[PermittedPrivacyConfigUserMemory] = Field(
        default=None,
        description="Whether this agent remembers returning end users, and how much. Changing these settings requires permission to edit the agent's memories. Not available in zero retention mode.",
    )
