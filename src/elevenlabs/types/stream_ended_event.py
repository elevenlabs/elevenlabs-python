from __future__ import annotations
import typing
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Union
from .utils.base_model import BaseModel
from .stream_ended_data import StreamEndedData

StreamEndedEventType = typing.Union[typing.Literal["stream_ended"], typing.Any]


class StreamEndedEvent(BaseModel):
    """StreamEndedEvent

    :param type: type, defaults to None
    :type type: StreamEndedEventType, optional
    :param stream_ended_event: stream_ended_event
    :type stream_ended_event: StreamEndedData
    """

    type: Optional[StreamEndedEventType] = Field(default=None)
    stream_ended_event: StreamEndedData
