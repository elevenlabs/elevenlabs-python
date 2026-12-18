from __future__ import annotations
import typing
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Union
from .utils.base_model import BaseModel

TicketRequesterByEmailRequestType = typing.Union[typing.Literal["email"], typing.Any]


class TicketRequesterByEmailRequest(BaseModel):
    """TicketRequesterByEmailRequest

    :param type: type, defaults to None
    :type type: TicketRequesterByEmailRequestType, optional
    :param value: value
    :type value: str
    :param full_name: full_name, defaults to None
    :type full_name: str, optional
    """

    type: Optional[TicketRequesterByEmailRequestType] = Field(default=None)
    value: str
    full_name: Optional[str] = Field(default=None)
