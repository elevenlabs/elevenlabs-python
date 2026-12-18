from __future__ import annotations
import typing
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel

ConversationPongType = typing.Union[typing.Literal["pong"], typing.Any]


class ConversationPong(BaseModel):
    """ConversationPong

    :param type: type, defaults to None
    :type type: ConversationPongType, optional
    :param event_id: ID of the ping event this pong responds to.
    :type event_id: int
    """

    type: Optional[ConversationPongType] = Field(default=None)
    event_id: int = Field(description="ID of the ping event this pong responds to.")
