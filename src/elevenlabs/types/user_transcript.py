from __future__ import annotations
import typing
from typing import List
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel

UserTranscriptType = typing.Union[typing.Literal["user_transcript"], typing.Any]


class UserTranscriptUserTranscriptItem(BaseModel):
    """UserTranscriptUserTranscriptItem

    :param role: role
    :type role: str
    :param content: content
    :type content: str
    """

    role: str
    content: str


class UserTranscript(BaseModel):
    """UserTranscript

    :param type: type
    :type type: UserTranscriptType
    :param event_id: event_id
    :type event_id: int
    :param user_transcript: user_transcript
    :type user_transcript: List[UserTranscriptUserTranscriptItem]
    """

    type: UserTranscriptType = Field(default="user_transcript")
    event_id: int
    user_transcript: List[UserTranscriptUserTranscriptItem]
