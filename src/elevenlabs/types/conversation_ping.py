from __future__ import annotations
import typing
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel


class ConversationPingPingEvent(BaseModel):
    """ConversationPingPingEvent

    :param event_id: event_id
    :type event_id: int
    :param ping_ms: ping_ms, defaults to None
    :type ping_ms: int, optional
    """

    event_id: int
    ping_ms: Optional[int] = Field(default=None)


ConversationPingType = typing.Union[typing.Literal["ping"], typing.Any]


class ConversationPing(BaseModel):
    """ConversationPing

    :param ping_event: ping_event
    :type ping_event: ConversationPingPingEvent
    :param type: type, defaults to None
    :type type: ConversationPingType, optional
    """

    ping_event: ConversationPingPingEvent
    type: Optional[ConversationPingType] = Field(default=None)
