from __future__ import annotations
import typing
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Union
from .utils.base_model import BaseModel

TicketEventHumanAgentAuthorResponseType = typing.Union[
    typing.Literal["human_agent"], typing.Any
]


class TicketEventHumanAgentAuthorResponse(BaseModel):
    """TicketEventHumanAgentAuthorResponse

    :param type: type
    :type type: TicketEventHumanAgentAuthorResponseType
    :param id: id
    :type id: str
    :param name: name
    :type name: str
    :param email: email
    :type email: str
    """

    type: TicketEventHumanAgentAuthorResponseType = Field(default="human_agent")
    id: str
    name: Optional[str]
    email: Optional[str]
