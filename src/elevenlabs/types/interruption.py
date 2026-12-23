from __future__ import annotations
import typing
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel


class InterruptionInterruptionEvent(BaseModel):
    """InterruptionInterruptionEvent

    :param event_id: event_id
    :type event_id: int
    """

    event_id: int


InterruptionType = typing.Union[typing.Literal["interruption"], typing.Any]


class Interruption(BaseModel):
    """Interruption

    :param interruption_event: interruption_event
    :type interruption_event: InterruptionInterruptionEvent
    :param type: type, defaults to None
    :type type: InterruptionType, optional
    """

    interruption_event: InterruptionInterruptionEvent
    type: Optional[InterruptionType] = Field(default=None)
