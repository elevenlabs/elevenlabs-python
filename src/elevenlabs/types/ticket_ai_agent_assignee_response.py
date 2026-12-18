from __future__ import annotations
import typing
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Union
from .utils.base_model import BaseModel

TicketAiAgentAssigneeResponseType = typing.Union[typing.Literal["ai_agent"], typing.Any]


class TicketAiAgentAssigneeResponse(BaseModel):
    """TicketAiAgentAssigneeResponse

    :param type: type
    :type type: TicketAiAgentAssigneeResponseType
    :param id: id
    :type id: str
    :param name: name
    :type name: str
    """

    type: TicketAiAgentAssigneeResponseType = Field(default="ai_agent")
    id: str
    name: Optional[str]
