from __future__ import annotations
import typing
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel

AgentToolResponseFullPayloadAgentToolResponseFullPayloadStatus = typing.Union[
    typing.Literal["success", "error", "blocked", "skipped"], typing.Any
]


class AgentToolResponseFullPayloadAgentToolResponseFullPayload(BaseModel):
    """AgentToolResponseFullPayloadAgentToolResponseFullPayload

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
    :param full_tool_result: full_tool_result
    :type full_tool_result: str
    :param truncated: truncated, defaults to None
    :type truncated: bool, optional
    :param status: Tool call status derived from execution flags., defaults to None
    :type status: AgentToolResponseFullPayloadAgentToolResponseFullPayloadStatus, optional
    """

    tool_name: str
    tool_call_id: str
    tool_type: str
    is_error: bool
    is_blocked: Optional[bool] = Field(default=None)
    event_id: int
    is_called: bool
    full_tool_result: str
    truncated: Optional[bool] = Field(default=None)
    status: Optional[AgentToolResponseFullPayloadAgentToolResponseFullPayloadStatus] = (
        Field(
            default=None, description="Tool call status derived from execution flags."
        )
    )


AgentToolResponseFullPayloadType = typing.Union[
    typing.Literal["agent_tool_response_full_payload"], typing.Any
]


class AgentToolResponseFullPayload(BaseModel):
    """AgentToolResponseFullPayload

    :param agent_tool_response_full_payload: agent_tool_response_full_payload
    :type agent_tool_response_full_payload: AgentToolResponseFullPayloadAgentToolResponseFullPayload
    :param type: type, defaults to None
    :type type: AgentToolResponseFullPayloadType, optional
    """

    agent_tool_response_full_payload: (
        AgentToolResponseFullPayloadAgentToolResponseFullPayload
    )
    type: Optional[AgentToolResponseFullPayloadType] = Field(default=None)
