from __future__ import annotations
import typing
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel

TicketSubscriberRequestType = typing.Union[typing.Literal["human_agent"], typing.Any]


class TicketSubscriberRequest(BaseModel):
    """TicketSubscriberRequest

    :param type: type, defaults to None
    :type type: TicketSubscriberRequestType, optional
    :param id: id
    :type id: str
    """

    type: Optional[TicketSubscriberRequestType] = Field(default=None)
    id: str
