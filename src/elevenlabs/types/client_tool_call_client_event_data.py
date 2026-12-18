from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Union
from typing import Dict
from .utils.base_model import BaseModel


class ClientToolCallClientEventData(BaseModel):
    """ClientToolCallClientEventData

    :param tool_name: tool_name
    :type tool_name: str
    :param tool_call_id: tool_call_id
    :type tool_call_id: str
    :param parameters: parameters
    :type parameters: Dict[str, Any]
    :param event_id: event_id
    :type event_id: int
    :param expects_response: Whether the server expects a ClientToolResult response.
    :type expects_response: bool
    """

    tool_name: str
    tool_call_id: str
    parameters: Dict[str, Any]
    event_id: int
    expects_response: bool = Field(
        description="Whether the server expects a ClientToolResult response."
    )
