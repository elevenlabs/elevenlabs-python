from __future__ import annotations
from typing import List
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Union
from .utils.base_model import BaseModel
from .agent_response_type import AgentResponseType
from .agent_response_attachment import AgentResponseAttachment


class AgentResponseClientEventData(BaseModel):
    """AgentResponseClientEventData

    :param agent_response: agent_response
    :type agent_response: str
    :param event_id: event_id
    :type event_id: int
    :param response_id: response_id
    :type response_id: str
    :param in_response_to_ids: in_response_to_ids, defaults to None
    :type in_response_to_ids: List[str], optional
    :param response_type: response_type, defaults to None
    :type response_type: AgentResponseType, optional
    :param attachments: attachments, defaults to None
    :type attachments: List[AgentResponseAttachment], optional
    """

    agent_response: str
    event_id: int
    response_id: str
    in_response_to_ids: Optional[List[str]] = Field(default=None)
    response_type: Optional[AgentResponseType] = Field(default=None)
    attachments: Optional[List[AgentResponseAttachment]] = Field(default=None)
