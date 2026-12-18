from __future__ import annotations
import typing
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel


class ClientToolCallClientToolCall(BaseModel):
    """ClientToolCallClientToolCall

    :param tool_name: tool_name
    :type tool_name: str
    :param tool_call_id: tool_call_id
    :type tool_call_id: str
    :param parameters: parameters
    :type parameters: dict
    :param event_id: event_id
    :type event_id: int
    :param expects_response: Whether the server expects a ClientToolResult response.
    :type expects_response: bool
    """

    tool_name: str
    tool_call_id: str
    parameters: dict
    event_id: int
    expects_response: bool = Field(
        description="Whether the server expects a ClientToolResult response."
    )


ClientToolCallType = typing.Union[typing.Literal["client_tool_call"], typing.Any]


class ClientToolCall(BaseModel):
    """ClientToolCall

    :param client_tool_call: client_tool_call
    :type client_tool_call: ClientToolCallClientToolCall
    :param type: type, defaults to None
    :type type: ClientToolCallType, optional
    """

    client_tool_call: ClientToolCallClientToolCall
    type: Optional[ClientToolCallType] = Field(default=None)
