from __future__ import annotations
import typing
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel

UserMessageType = typing.Union[typing.Literal["user_message"], typing.Any]

UserMessageSourceMedium = typing.Union[
    typing.Literal["audio", "dtmf", "text", "image", "file"], typing.Any
]


class UserMessage(BaseModel):
    """UserMessage

    :param id: id, defaults to None
    :type id: str, optional
    :param type: type, defaults to None
    :type type: UserMessageType, optional
    :param text: text, defaults to None
    :type text: str, optional
    :param user_identifier: user_identifier, defaults to None
    :type user_identifier: str, optional
    :param source_medium: source_medium, defaults to None
    :type source_medium: UserMessageSourceMedium, optional
    """

    id: Optional[str] = Field(default=None)
    type: Optional[UserMessageType] = Field(default=None)
    text: Optional[str] = Field(default=None)
    user_identifier: Optional[str] = Field(default=None)
    source_medium: Optional[UserMessageSourceMedium] = Field(default=None)
