from __future__ import annotations
import typing
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel

ConversationInitiationMetadataConversationInitiationMetadataEventAgentOutputAudioFormat = typing.Union[
    typing.Literal[
        "pcm_8000",
        "pcm_16000",
        "pcm_22050",
        "pcm_24000",
        "pcm_44100",
        "pcm_48000",
        "ulaw_8000",
    ],
    typing.Any,
]

ConversationInitiationMetadataConversationInitiationMetadataEventUserInputAudioFormat = typing.Union[
    typing.Literal[
        "pcm_8000",
        "pcm_16000",
        "pcm_22050",
        "pcm_24000",
        "pcm_44100",
        "pcm_48000",
        "ulaw_8000",
    ],
    typing.Any,
]


class ConversationInitiationMetadataConversationInitiationMetadataEvent(BaseModel):
    """ConversationInitiationMetadataConversationInitiationMetadataEvent

    :param conversation_id: conversation_id
    :type conversation_id: str
    :param agent_output_audio_format: Audio format specification for agent's speech output.
    :type agent_output_audio_format: ConversationInitiationMetadataConversationInitiationMetadataEventAgentOutputAudioFormat
    :param user_input_audio_format: Audio format specification for user's speech input.
    :type user_input_audio_format: ConversationInitiationMetadataConversationInitiationMetadataEventUserInputAudioFormat
    """

    conversation_id: str
    agent_output_audio_format: ConversationInitiationMetadataConversationInitiationMetadataEventAgentOutputAudioFormat = Field(
        description="Audio format specification for agent's speech output."
    )
    user_input_audio_format: ConversationInitiationMetadataConversationInitiationMetadataEventUserInputAudioFormat = Field(
        description="Audio format specification for user's speech input."
    )


ConversationInitiationMetadataType = typing.Union[
    typing.Literal["conversation_initiation_metadata"], typing.Any
]


class ConversationInitiationMetadata(BaseModel):
    """ConversationInitiationMetadata

    :param conversation_initiation_metadata_event: conversation_initiation_metadata_event
    :type conversation_initiation_metadata_event: ConversationInitiationMetadataConversationInitiationMetadataEvent
    :param type: type, defaults to None
    :type type: ConversationInitiationMetadataType, optional
    """

    conversation_initiation_metadata_event: (
        ConversationInitiationMetadataConversationInitiationMetadataEvent
    )
    type: Optional[ConversationInitiationMetadataType] = Field(default=None)
