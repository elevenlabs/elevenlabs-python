from __future__ import annotations
import typing
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel

TicketRequesterAuthorRequestType = typing.Union[typing.Literal["requester"], typing.Any]


class TicketRequesterAuthorRequest(BaseModel):
    """TicketRequesterAuthorRequest

    :param type: type, defaults to None
    :type type: TicketRequesterAuthorRequestType, optional
    """

    type: Optional[TicketRequesterAuthorRequestType] = Field(default=None)
