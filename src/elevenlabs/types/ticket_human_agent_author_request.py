from __future__ import annotations
import typing
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel

TicketHumanAgentAuthorRequestType = typing.Union[
    typing.Literal["human_agent"], typing.Any
]


class TicketHumanAgentAuthorRequest(BaseModel):
    """TicketHumanAgentAuthorRequest

    :param type: type, defaults to None
    :type type: TicketHumanAgentAuthorRequestType, optional
    """

    type: Optional[TicketHumanAgentAuthorRequestType] = Field(default=None)
