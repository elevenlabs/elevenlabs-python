from __future__ import annotations
import typing
from typing import List
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel

McpConnectionStatusMcpConnectionStatusIntegrationsItemIntegrationType = typing.Union[
    typing.Literal["mcp_server", "mcp_integration"], typing.Any
]


class McpConnectionStatusMcpConnectionStatusIntegrationsItem(BaseModel):
    """Status of a single MCP integration/server.

    :param integration_id: integration_id
    :type integration_id: str
    :param integration_type: integration_type
    :type integration_type: McpConnectionStatusMcpConnectionStatusIntegrationsItemIntegrationType
    :param is_connected: is_connected
    :type is_connected: bool
    :param tool_count: tool_count, defaults to None
    :type tool_count: int, optional
    """

    integration_id: str
    integration_type: (
        McpConnectionStatusMcpConnectionStatusIntegrationsItemIntegrationType
    )
    is_connected: bool
    tool_count: Optional[int] = Field(default=None)


class McpConnectionStatusMcpConnectionStatus(BaseModel):
    """MCP connection status with array of integration statuses.

    :param integrations: integrations, defaults to None
    :type integrations: List[McpConnectionStatusMcpConnectionStatusIntegrationsItem], optional
    """

    integrations: Optional[
        List[McpConnectionStatusMcpConnectionStatusIntegrationsItem]
    ] = Field(default=None)


McpConnectionStatusType = typing.Union[
    typing.Literal["mcp_connection_status"], typing.Any
]


class McpConnectionStatus(BaseModel):
    """McpConnectionStatus

    :param mcp_connection_status: MCP connection status with array of integration statuses.
    :type mcp_connection_status: McpConnectionStatusMcpConnectionStatus
    :param type: type, defaults to None
    :type type: McpConnectionStatusType, optional
    """

    mcp_connection_status: McpConnectionStatusMcpConnectionStatus = Field(
        description="MCP connection status with array of integration statuses."
    )
    type: Optional[McpConnectionStatusType] = Field(default=None)
