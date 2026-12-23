from __future__ import annotations
import typing
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel

AgentToolResponseAgentToolResponseStatus = typing.Union[
    typing.Literal["success", "error", "blocked", "skipped"], typing.Any
]


class AgentToolResponseAgentToolResponse(BaseModel):
    """AgentToolResponseAgentToolResponse

    :param tool_name: tool_name
    :type tool_name: str
    :param tool_call_id: tool_call_id
    :type tool_call_id: str
    :param tool_type: tool_type
    :type tool_type: str
    :param is_error: is_error
    :type is_error: bool
    :param is_blocked: is_blocked, defaults to None
    :type is_blocked: bool, optional
    :param event_id: event_id
    :type event_id: int
    :param is_called: is_called
    :type is_called: bool
    :param status: Tool call status derived from execution flags., defaults to None
    :type status: AgentToolResponseAgentToolResponseStatus, optional
    """

    tool_name: str
    tool_call_id: str
    tool_type: str
    is_error: bool
    is_blocked: Optional[bool] = Field(default=None)
    event_id: int
    is_called: bool
    status: Optional[AgentToolResponseAgentToolResponseStatus] = Field(
        default=None, description="Tool call status derived from execution flags."
    )


AgentToolResponseType = typing.Union[typing.Literal["agent_tool_response"], typing.Any]


class AgentToolResponse(BaseModel):
    """AgentToolResponse

    :param agent_tool_response: agent_tool_response
    :type agent_tool_response: AgentToolResponseAgentToolResponse
    :param type: type, defaults to None
    :type type: AgentToolResponseType, optional
    """

    agent_tool_response: AgentToolResponseAgentToolResponse
    type: Optional[AgentToolResponseType] = Field(default=None)
