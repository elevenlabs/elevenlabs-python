from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Union
from typing import Dict
from .utils.base_model import BaseModel


class McpApprovedToolDefinition(BaseModel):
    """Snapshot of the MCP tool definition that was approved.

    :param description: The MCP server-provided tool description at approval time, defaults to None
    :type description: str, optional
    :param input_schema: The MCP server-provided JSON input schema at approval time, defaults to None
    :type input_schema: Dict[str, Any], optional
    """

    description: Optional[str] = Field(
        default=None,
        description="The MCP server-provided tool description at approval time",
    )
    input_schema: Optional[Dict[str, Any]] = Field(
        default=None,
        description="The MCP server-provided JSON input schema at approval time",
    )
