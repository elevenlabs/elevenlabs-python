from __future__ import annotations
import typing
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel

TicketAiAgentAssigneeRequestType = typing.Union[typing.Literal["ai_agent"], typing.Any]


class TicketAiAgentAssigneeRequest(BaseModel):
    """TicketAiAgentAssigneeRequest

    :param type: type, defaults to None
    :type type: TicketAiAgentAssigneeRequestType, optional
    :param id: id
    :type id: str
    """

    type: Optional[TicketAiAgentAssigneeRequestType] = Field(default=None)
    id: str
