from __future__ import annotations
import typing
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Union
from .utils.base_model import BaseModel
from .client_tool_call_client_event_data import ClientToolCallClientEventData

ClientToolCallEventType = typing.Union[typing.Literal["client_tool_call"], typing.Any]


class ClientToolCallEvent(BaseModel):
    """`ClientToolCallClientEvent` as a stream event, because its custom `__init__` can't parse its own JSON.

    :param type: type, defaults to None
    :type type: ClientToolCallEventType, optional
    :param client_tool_call: client_tool_call
    :type client_tool_call: ClientToolCallClientEventData
    """

    type: Optional[ClientToolCallEventType] = Field(default=None)
    client_tool_call: ClientToolCallClientEventData
