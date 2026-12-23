from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Union
from .utils.base_model import BaseModel
from .mcp_tool_approval_state import McpToolApprovalState
from .mcp_tool_approval_policy import McpToolApprovalPolicy
from .mcp_approved_tool_definition import McpApprovedToolDefinition


class McpToolApprovalStatus(BaseModel):
    """Derived approval state for a currently discovered MCP tool.

    :param tool_id: Canonical MCP tool identifier in the form mcp:<server_id>:<tool_name>
    :type tool_id: str
    :param state: Whether a discovered MCP tool has an approval and whether it still matches.
    :type state: McpToolApprovalState
    :param approval_policy: Stored execution policy. Set when the tool has an approval., defaults to None
    :type approval_policy: McpToolApprovalPolicy, optional
    :param approved_definition: Previously approved definition, included when the tool needs review and a snapshot exists., defaults to None
    :type approved_definition: McpApprovedToolDefinition, optional
    """

    tool_id: str = Field(
        description="Canonical MCP tool identifier in the form mcp:<server_id>:<tool_name>"
    )
    state: McpToolApprovalState = Field(
        description="Whether a discovered MCP tool has an approval and whether it still matches."
    )
    approval_policy: Optional[McpToolApprovalPolicy] = Field(
        default=None,
        description="Stored execution policy. Set when the tool has an approval.",
    )
    approved_definition: Optional[McpApprovedToolDefinition] = Field(
        default=None,
        description="Previously approved definition, included when the tool needs review and a snapshot exists.",
    )
