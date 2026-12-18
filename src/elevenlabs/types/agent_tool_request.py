from __future__ import annotations
import typing
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel


class AgentToolRequestAgentToolRequest(BaseModel):
    """AgentToolRequestAgentToolRequest

    :param tool_name: tool_name
    :type tool_name: str
    :param tool_call_id: tool_call_id
    :type tool_call_id: str
    :param tool_type: tool_type
    :type tool_type: str
    :param event_id: event_id
    :type event_id: int
    :param expects_response: expects_response
    :type expects_response: bool
    :param disable_interruptions: disable_interruptions
    :type disable_interruptions: bool
    :param response_timeout_secs: response_timeout_secs
    :type response_timeout_secs: int
    :param execution_mode: execution_mode
    :type execution_mode: str
    """

    tool_name: str
    tool_call_id: str
    tool_type: str
    event_id: int
    expects_response: bool
    disable_interruptions: bool
    response_timeout_secs: int
    execution_mode: str


AgentToolRequestType = typing.Union[typing.Literal["agent_tool_request"], typing.Any]


class AgentToolRequest(BaseModel):
    """AgentToolRequest

    :param agent_tool_request: agent_tool_request
    :type agent_tool_request: AgentToolRequestAgentToolRequest
    :param type: type, defaults to None
    :type type: AgentToolRequestType, optional
    """

    agent_tool_request: AgentToolRequestAgentToolRequest
    type: Optional[AgentToolRequestType] = Field(default=None)
