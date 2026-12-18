from __future__ import annotations
import typing
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Union
from .utils.base_model import BaseModel

TicketEventAiAgentAuthorResponseType = typing.Union[
    typing.Literal["ai_agent"], typing.Any
]


class TicketEventAiAgentAuthorResponse(BaseModel):
    """TicketEventAiAgentAuthorResponse

    :param type: type
    :type type: TicketEventAiAgentAuthorResponseType
    :param id: id
    :type id: str
    :param name: name
    :type name: str
    """

    type: TicketEventAiAgentAuthorResponseType = Field(default="ai_agent")
    id: str
    name: Optional[str]
