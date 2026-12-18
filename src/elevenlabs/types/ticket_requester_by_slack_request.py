from __future__ import annotations
import typing
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Union
from .utils.base_model import BaseModel

TicketRequesterBySlackRequestType = typing.Union[typing.Literal["slack"], typing.Any]


class TicketRequesterBySlackRequest(BaseModel):
    """TicketRequesterBySlackRequest

    :param type: type, defaults to None
    :type type: TicketRequesterBySlackRequestType, optional
    :param team_id: team_id
    :type team_id: str
    :param user_id: user_id
    :type user_id: str
    :param full_name: full_name, defaults to None
    :type full_name: str, optional
    """

    type: Optional[TicketRequesterBySlackRequestType] = Field(default=None)
    team_id: str
    user_id: str
    full_name: Optional[str] = Field(default=None)
