from __future__ import annotations
import typing
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Union
from typing import Dict
from .utils.base_model import BaseModel

McpToolCallClientEventAwaitingApprovalDataState = typing.Union[
    typing.Literal["awaiting_approval"], typing.Any
]


class McpToolCallClientEventAwaitingApprovalData(BaseModel):
    """McpToolCallClientEventAwaitingApprovalData

    :param service_id: service_id
    :type service_id: str
    :param tool_call_id: tool_call_id
    :type tool_call_id: str
    :param tool_name: tool_name
    :type tool_name: str
    :param tool_description: tool_description, defaults to None
    :type tool_description: str, optional
    :param parameters: parameters
    :type parameters: Dict[str, Any]
    :param timestamp: timestamp, defaults to None
    :type timestamp: str, optional
    :param state: state
    :type state: McpToolCallClientEventAwaitingApprovalDataState
    :param approval_timeout_secs: Timeout in seconds for user approval, defaults to None
    :type approval_timeout_secs: int, optional
    """

    service_id: str
    tool_call_id: str
    tool_name: str
    tool_description: Optional[str] = Field(default=None)
    parameters: Dict[str, Any]
    timestamp: Optional[str] = Field(default=None)
    state: McpToolCallClientEventAwaitingApprovalDataState = Field(
        default="awaiting_approval"
    )
    approval_timeout_secs: Optional[int] = Field(
        default=None, description="Timeout in seconds for user approval"
    )
