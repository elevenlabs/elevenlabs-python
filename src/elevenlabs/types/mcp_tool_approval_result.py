from __future__ import annotations
import typing
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel

McpToolApprovalResultType = typing.Union[
    typing.Literal["mcp_tool_approval_result"], typing.Any
]


class McpToolApprovalResult(BaseModel):
    """McpToolApprovalResult

    :param type: type, defaults to None
    :type type: McpToolApprovalResultType, optional
    :param tool_call_id: The ID of the tool call this approval responds to.
    :type tool_call_id: str
    :param is_approved: Whether the user approved the tool call.
    :type is_approved: bool
    """

    type: Optional[McpToolApprovalResultType] = Field(default=None)
    tool_call_id: str = Field(
        description="The ID of the tool call this approval responds to."
    )
    is_approved: bool = Field(description="Whether the user approved the tool call.")
