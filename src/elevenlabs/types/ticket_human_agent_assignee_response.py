from __future__ import annotations
import typing
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Union
from .utils.base_model import BaseModel

TicketHumanAgentAssigneeResponseType = typing.Union[
    typing.Literal["human_agent"], typing.Any
]


class TicketHumanAgentAssigneeResponse(BaseModel):
    """TicketHumanAgentAssigneeResponse

    :param type: type
    :type type: TicketHumanAgentAssigneeResponseType
    :param id: id
    :type id: str
    :param name: name
    :type name: str
    :param email: email
    :type email: str
    """

    type: TicketHumanAgentAssigneeResponseType = Field(default="human_agent")
    id: str
    name: Optional[str]
    email: Optional[str]
