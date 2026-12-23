from __future__ import annotations
import typing
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel


class ConversationUserTranscriptUserTranscriptionEvent(BaseModel):
    """ConversationUserTranscriptUserTranscriptionEvent

    :param user_transcript: user_transcript
    :type user_transcript: str
    :param event_id: event_id
    :type event_id: int
    """

    user_transcript: str
    event_id: int


ConversationUserTranscriptType = typing.Union[
    typing.Literal["user_transcript"], typing.Any
]


class ConversationUserTranscript(BaseModel):
    """ConversationUserTranscript

    :param user_transcription_event: user_transcription_event
    :type user_transcription_event: ConversationUserTranscriptUserTranscriptionEvent
    :param type: type, defaults to None
    :type type: ConversationUserTranscriptType, optional
    """

    user_transcription_event: ConversationUserTranscriptUserTranscriptionEvent
    type: Optional[ConversationUserTranscriptType] = Field(default=None)
