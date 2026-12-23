from __future__ import annotations
import typing
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel

TicketRequesterByUserIdRequestType = typing.Union[typing.Literal["user_id"], typing.Any]


class TicketRequesterByUserIdRequest(BaseModel):
    """TicketRequesterByUserIdRequest

    :param type: type, defaults to None
    :type type: TicketRequesterByUserIdRequestType, optional
    :param value: value
    :type value: str
    """

    type: Optional[TicketRequesterByUserIdRequestType] = Field(default=None)
    value: str
