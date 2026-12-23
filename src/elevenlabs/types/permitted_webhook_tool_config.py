from __future__ import annotations
import typing
from typing import List
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Union
from .utils.base_model import BaseModel
from .tool_interruption_mode import ToolInterruptionMode
from .pre_tool_speech_mode import PreToolSpeechMode
from .dynamic_variable_assignment import DynamicVariableAssignment
from .tool_call_sound_type import ToolCallSoundType
from .tool_call_sound_behavior import ToolCallSoundBehavior
from .tool_error_handling_mode import ToolErrorHandlingMode
from .large_result_handling import LargeResultHandling
from .permitted_dynamic_variables_config import PermittedDynamicVariablesConfig
from .tool_execution_mode import ToolExecutionMode
from .webhook_tool_api_schema_config_output import WebhookToolApiSchemaConfigOutput

PermittedWebhookToolConfigType = typing.Union[typing.Literal["webhook"], typing.Any]


class PermittedWebhookToolConfig(BaseModel):
    """PermittedWebhookToolConfig

    :param type: The type of tool, defaults to None
    :type type: PermittedWebhookToolConfigType, optional
    :param name: name
    :type name: str
    :param description: Description of when the tool should be used and what it does.
    :type description: str
    :param response_timeout_secs: The maximum time in seconds to wait for the tool call to complete. Must be between 5 and 300 seconds (inclusive)., defaults to None
    :type response_timeout_secs: int, optional
    :param disable_interruptions: DEPRECATED: use `interruption_mode` instead. If true, the user will not be able to interrupt the agent while this tool is running., defaults to None
    :type disable_interruptions: bool, optional
    :param interruption_mode: interruption_mode, defaults to None
    :type interruption_mode: ToolInterruptionMode, optional
    :param force_pre_tool_speech: DEPRECATED: use `pre_tool_speech` instead. If true, the agent will speak before the tool call., defaults to None
    :type force_pre_tool_speech: bool, optional
    :param pre_tool_speech: pre_tool_speech, defaults to None
    :type pre_tool_speech: PreToolSpeechMode, optional
    :param assignments: Configuration for extracting values from tool responses and assigning them to dynamic variables, defaults to None
    :type assignments: List[DynamicVariableAssignment], optional
    :param tool_call_sound: Predefined tool call sound type to play during tool execution. If not specified, no tool call sound will be played., defaults to None
    :type tool_call_sound: ToolCallSoundType, optional
    :param tool_call_sound_behavior: Determines how the tool call sound should be played., defaults to None
    :type tool_call_sound_behavior: ToolCallSoundBehavior, optional
    :param tool_error_handling_mode: Controls how tool errors are processed before being shared with the agent., defaults to None
    :type tool_error_handling_mode: ToolErrorHandlingMode, optional
    :param large_result_handling: How the agent receives a result too large to keep in the conversation. With enabled true, the agent sees a preview of a large result and reads the parts it needs; webhook and API integration tools then accept responses up to 2 MiB when the conversation has read_tool_result. With enabled false, the agent always gets the whole result, and webhook and API integration responses over 256 KiB fail. When omitted or null, a new tool gets enabled true and an update keeps the stored value. A tool returned with null behaves as enabled false., defaults to None
    :type large_result_handling: LargeResultHandling, optional
    :param dynamic_variables: dynamic_variables, defaults to None
    :type dynamic_variables: PermittedDynamicVariablesConfig, optional
    :param execution_mode: execution_mode, defaults to None
    :type execution_mode: ToolExecutionMode, optional
    :param api_schema: api_schema
    :type api_schema: WebhookToolApiSchemaConfigOutput
    :param follow_redirects: Whether to resolve a redirect from the endpoint and return the final response. One redirect is followed, as a GET without the request body; nothing configured on this tool (headers, authentication, client certificate) is sent to the redirect target. Both the endpoint and the redirect target must use HTTPS. Not supported for API integration tools., defaults to None
    :type follow_redirects: bool, optional
    :param follow_redirects_allowed_domains: Domains a redirect may point at, e.g. 'test.example.com'. Required when following redirects, and a target outside the list is refused., defaults to None
    :type follow_redirects_allowed_domains: List[str], optional
    """

    type: Optional[PermittedWebhookToolConfigType] = Field(
        default=None, description="The type of tool"
    )
    name: str
    description: str = Field(
        description="Description of when the tool should be used and what it does."
    )
    response_timeout_secs: Optional[int] = Field(
        default=None,
        description="The maximum time in seconds to wait for the tool call to complete. Must be between 5 and 300 seconds (inclusive).",
    )
    disable_interruptions: Optional[bool] = Field(
        default=None,
        description="DEPRECATED: use `interruption_mode` instead. If true, the user will not be able to interrupt the agent while this tool is running.",
    )
    interruption_mode: Optional[ToolInterruptionMode] = Field(default=None)
    force_pre_tool_speech: Optional[bool] = Field(
        default=None,
        description="DEPRECATED: use `pre_tool_speech` instead. If true, the agent will speak before the tool call.",
    )
    pre_tool_speech: Optional[PreToolSpeechMode] = Field(default=None)
    assignments: Optional[List[DynamicVariableAssignment]] = Field(
        default=None,
        description="Configuration for extracting values from tool responses and assigning them to dynamic variables",
    )
    tool_call_sound: Optional[ToolCallSoundType] = Field(
        default=None,
        description="Predefined tool call sound type to play during tool execution. If not specified, no tool call sound will be played.",
    )
    tool_call_sound_behavior: Optional[ToolCallSoundBehavior] = Field(
        default=None, description="Determines how the tool call sound should be played."
    )
    tool_error_handling_mode: Optional[ToolErrorHandlingMode] = Field(
        default=None,
        description="Controls how tool errors are processed before being shared with the agent.",
    )
    large_result_handling: Optional[LargeResultHandling] = Field(
        default=None,
        description="How the agent receives a result too large to keep in the conversation. With enabled true, the agent sees a preview of a large result and reads the parts it needs; webhook and API integration tools then accept responses up to 2 MiB when the conversation has read_tool_result. With enabled false, the agent always gets the whole result, and webhook and API integration responses over 256 KiB fail. When omitted or null, a new tool gets enabled true and an update keeps the stored value. A tool returned with null behaves as enabled false.",
    )
    dynamic_variables: Optional[PermittedDynamicVariablesConfig] = Field(default=None)
    execution_mode: Optional[ToolExecutionMode] = Field(default=None)
    api_schema: WebhookToolApiSchemaConfigOutput
    follow_redirects: Optional[bool] = Field(
        default=None,
        description="Whether to resolve a redirect from the endpoint and return the final response. One redirect is followed, as a GET without the request body; nothing configured on this tool (headers, authentication, client certificate) is sent to the redirect target. Both the endpoint and the redirect target must use HTTPS. Not supported for API integration tools.",
    )
    follow_redirects_allowed_domains: Optional[List[str]] = Field(
        default=None,
        description="Domains a redirect may point at, e.g. 'test.example.com'. Required when following redirects, and a target outside the list is refused.",
    )
