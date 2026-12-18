from __future__ import annotations
import typing
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Union
from .utils.base_model import BaseModel

TicketSubscriberResponseType = typing.Union[typing.Literal["human_agent"], typing.Any]


class TicketSubscriberResponse(BaseModel):
    """TicketSubscriberResponse

    :param type: type
    :type type: TicketSubscriberResponseType
    :param id: id
    :type id: str
    :param name: name
    :type name: str
    :param email: email
    :type email: str
    """

    type: TicketSubscriberResponseType = Field(default="human_agent")
    id: str
    name: Optional[str]
    email: Optional[str]
