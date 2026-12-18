from __future__ import annotations
import typing
from typing import List
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Union
from .utils.base_model import BaseModel
from .dynamic_variable_update_common_model import DynamicVariableUpdateCommonModel

ConversationHistoryTranscriptApiIntegrationWebhookToolsResultCommonModelInputType = (
    typing.Union[typing.Literal["api_integration_webhook"], typing.Any]
)


class ConversationHistoryTranscriptApiIntegrationWebhookToolsResultCommonModelInput(
    BaseModel
):
    """ConversationHistoryTranscriptApiIntegrationWebhookToolsResultCommonModelInput

    :param request_id: request_id
    :type request_id: str
    :param tool_name: tool_name
    :type tool_name: str
    :param tool_id: ID of the tool that produced this result: a workspace tool ID, 'mcp:<server_id>:<tool_name>' for MCP tools, or '__system_<tool_name>' for system tools. Not set for conversations recorded before tool IDs were tracked., defaults to None
    :type tool_id: str, optional
    :param result_value: result_value
    :type result_value: str
    :param is_error: is_error
    :type is_error: bool
    :param is_blocked: is_blocked, defaults to None
    :type is_blocked: bool, optional
    :param tool_has_been_called: tool_has_been_called
    :type tool_has_been_called: bool
    :param tool_latency_secs: tool_latency_secs, defaults to None
    :type tool_latency_secs: float, optional
    :param error_type: error_type, defaults to None
    :type error_type: str, optional
    :param raw_error_message: raw_error_message, defaults to None
    :type raw_error_message: str, optional
    :param dynamic_variable_updates: dynamic_variable_updates, defaults to None
    :type dynamic_variable_updates: List[DynamicVariableUpdateCommonModel], optional
    :param type: type
    :type type: ConversationHistoryTranscriptApiIntegrationWebhookToolsResultCommonModelInputType
    :param integration_id: integration_id, defaults to None
    :type integration_id: str, optional
    :param credential_id: credential_id, defaults to None
    :type credential_id: str, optional
    :param integration_connection_id: integration_connection_id, defaults to None
    :type integration_connection_id: str, optional
    """

    request_id: str
    tool_name: str
    tool_id: Optional[str] = Field(
        default=None,
        description="ID of the tool that produced this result: a workspace tool ID, 'mcp:<server_id>:<tool_name>' for MCP tools, or '__system_<tool_name>' for system tools. Not set for conversations recorded before tool IDs were tracked.",
    )
    result_value: str
    is_error: bool
    is_blocked: Optional[bool] = Field(default=None)
    tool_has_been_called: bool
    tool_latency_secs: Optional[float] = Field(default=None)
    error_type: Optional[str] = Field(default=None)
    raw_error_message: Optional[str] = Field(default=None)
    dynamic_variable_updates: Optional[List[DynamicVariableUpdateCommonModel]] = Field(
        default=None
    )
    type: ConversationHistoryTranscriptApiIntegrationWebhookToolsResultCommonModelInputType = Field(
        default="api_integration_webhook"
    )
    integration_id: Optional[str] = Field(default=None)
    credential_id: Optional[str] = Field(default=None)
    integration_connection_id: Optional[str] = Field(default=None)
