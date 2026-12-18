from __future__ import annotations
import typing
from typing import List
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Union
from typing import Dict
from .utils.base_model import BaseModel

McpToolCallClientEventSuccessDataState = typing.Union[
    typing.Literal["success"], typing.Any
]


class McpToolCallClientEventSuccessData(BaseModel):
    """McpToolCallClientEventSuccessData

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
    :type state: McpToolCallClientEventSuccessDataState
    :param result: result
    :type result: List[Dict[str, Any]]
    """

    service_id: str
    tool_call_id: str
    tool_name: str
    tool_description: Optional[str] = Field(default=None)
    parameters: Dict[str, Any]
    timestamp: Optional[str] = Field(default=None)
    state: McpToolCallClientEventSuccessDataState = Field(default="success")
    result: List[Dict[str, Any]]
