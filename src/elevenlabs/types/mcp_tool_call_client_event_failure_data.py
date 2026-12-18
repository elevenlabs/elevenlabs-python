from __future__ import annotations
import typing
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Union
from typing import Dict
from .utils.base_model import BaseModel

McpToolCallClientEventFailureDataState = typing.Union[
    typing.Literal["failure"], typing.Any
]


class McpToolCallClientEventFailureData(BaseModel):
    """McpToolCallClientEventFailureData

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
    :type state: McpToolCallClientEventFailureDataState
    :param error_message: error_message
    :type error_message: str
    """

    service_id: str
    tool_call_id: str
    tool_name: str
    tool_description: Optional[str] = Field(default=None)
    parameters: Dict[str, Any]
    timestamp: Optional[str] = Field(default=None)
    state: McpToolCallClientEventFailureDataState = Field(default="failure")
    error_message: str
