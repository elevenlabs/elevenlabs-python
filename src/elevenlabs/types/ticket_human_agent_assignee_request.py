from __future__ import annotations
import typing
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel

TicketHumanAgentAssigneeRequestType = typing.Union[
    typing.Literal["human_agent"], typing.Any
]


class TicketHumanAgentAssigneeRequest(BaseModel):
    """TicketHumanAgentAssigneeRequest

    :param type: type, defaults to None
    :type type: TicketHumanAgentAssigneeRequestType, optional
    :param id: id
    :type id: str
    """

    type: Optional[TicketHumanAgentAssigneeRequestType] = Field(default=None)
    id: str
