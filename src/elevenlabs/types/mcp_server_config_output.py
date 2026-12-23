from __future__ import annotations
from typing import Union
from typing import List
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Annotated
from pydantic import TypeAdapter
from typing import Dict
from .utils.base_model import BaseModel
from .mcp_approval_policy import McpApprovalPolicy
from .mcp_tool_approval_hash import McpToolApprovalHash
from .mcp_server_transport import McpServerTransport
from .pre_tool_speech_mode import PreToolSpeechMode
from .tool_interruption_mode import ToolInterruptionMode
from .tool_call_sound_type import ToolCallSoundType
from .tool_call_sound_behavior import ToolCallSoundBehavior
from .tool_execution_mode import ToolExecutionMode
from .large_result_handling import LargeResultHandling
from .mcp_tool_config_override_output import McpToolConfigOverrideOutput
from .conv_ai_secret_locator import ConvAiSecretLocator
from .conv_ai_user_secret_db_model import ConvAiUserSecretDbModel
from .conv_ai_dynamic_variable import ConvAiDynamicVariable
from .conv_ai_env_var_locator import ConvAiEnvVarLocator
from .auth_connection_locator import AuthConnectionLocator
from .environment_auth_connection_locator import EnvironmentAuthConnectionLocator

# Union type for McpServerConfigOutputUrl
# Pydantic will attempt to validate against each type in order
McpServerConfigOutputUrl = Union[str, ConvAiSecretLocator]
# TypeAdapter for runtime validation of McpServerConfigOutputUrl
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

McpServerConfigOutputUrl_adapter: TypeAdapter[Any] = TypeAdapter(
    McpServerConfigOutputUrl
)


# Union type for McpServerConfigOutputSecretToken
# Pydantic will attempt to validate against each type in order
McpServerConfigOutputSecretToken = Union[ConvAiSecretLocator, ConvAiUserSecretDbModel]
# TypeAdapter for runtime validation of McpServerConfigOutputSecretToken
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

McpServerConfigOutputSecretToken_adapter: TypeAdapter[Any] = TypeAdapter(
    McpServerConfigOutputSecretToken
)


# Union type for McpServerConfigOutputRequestHeadersValue
# Pydantic will attempt to validate against each type in order
McpServerConfigOutputRequestHeadersValue = Union[
    str, ConvAiSecretLocator, ConvAiDynamicVariable, ConvAiEnvVarLocator
]
# TypeAdapter for runtime validation of McpServerConfigOutputRequestHeadersValue
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

McpServerConfigOutputRequestHeadersValue_adapter: TypeAdapter[Any] = TypeAdapter(
    McpServerConfigOutputRequestHeadersValue
)


# Union type for McpServerConfigOutputRequestMetaValue
# Pydantic will attempt to validate against each type in order
McpServerConfigOutputRequestMetaValue = Union[
    str,
    int,
    float,
    bool,
    ConvAiSecretLocator,
    ConvAiDynamicVariable,
    ConvAiEnvVarLocator,
]
# TypeAdapter for runtime validation of McpServerConfigOutputRequestMetaValue
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

McpServerConfigOutputRequestMetaValue_adapter: TypeAdapter[Any] = TypeAdapter(
    McpServerConfigOutputRequestMetaValue
)


# Union type for McpServerConfigOutputAuthConnection
# Pydantic will attempt to validate against each type in order
McpServerConfigOutputAuthConnection = Union[
    AuthConnectionLocator, EnvironmentAuthConnectionLocator
]
# TypeAdapter for runtime validation of McpServerConfigOutputAuthConnection
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

McpServerConfigOutputAuthConnection_adapter: TypeAdapter[Any] = TypeAdapter(
    McpServerConfigOutputAuthConnection
)


class McpServerConfigOutput(BaseModel):
    """McpServerConfigOutput

    :param approval_policy: Defines the MCP server-level approval policy for tool execution., defaults to None
    :type approval_policy: McpApprovalPolicy, optional
    :param tool_approval_hashes: List of tool approval hashes for per-tool approval when approval_policy is REQUIRE_APPROVAL_PER_TOOL, defaults to None
    :type tool_approval_hashes: List[McpToolApprovalHash], optional
    :param transport: Supported MCP server transport types., defaults to None
    :type transport: McpServerTransport, optional
    :param url: The URL of the MCP server, if this contains a secret please store as a workspace secret, otherwise store as a plain string. Must use https
    :type url: McpServerConfigOutputUrl
    :param secret_token: The secret token (Authorization header) stored as a workspace secret or in-place secret, defaults to None
    :type secret_token: McpServerConfigOutputSecretToken, optional
    :param request_headers: The headers included in the request, defaults to None
    :type request_headers: Dict[str, McpServerConfigOutputRequestHeadersValue], optional
    :param request_meta: Entries sent in the MCP `_meta` field of tools/call requests. Values may be JSON scalars, or references to a workspace secret, dynamic variable, or environment variable resolved per call., defaults to None
    :type request_meta: Dict[str, McpServerConfigOutputRequestMetaValue], optional
    :param auth_connection: Optional auth connection to use for authentication with this MCP server, defaults to None
    :type auth_connection: McpServerConfigOutputAuthConnection, optional
    :param name: name
    :type name: str
    :param description: description, defaults to None
    :type description: str, optional
    :param force_pre_tool_speech: DEPRECATED: use `pre_tool_speech` instead. If true, all tools from this MCP server will require pre-tool execution speech., defaults to None
    :type force_pre_tool_speech: bool, optional
    :param pre_tool_speech: pre_tool_speech, defaults to None
    :type pre_tool_speech: PreToolSpeechMode, optional
    :param disable_interruptions: DEPRECATED: use `interruption_mode` instead. If true, the user will not be able to interrupt the agent while any tool from this MCP server is running., defaults to None
    :type disable_interruptions: bool, optional
    :param interruption_mode: interruption_mode, defaults to None
    :type interruption_mode: ToolInterruptionMode, optional
    :param tool_call_sound: Predefined tool call sound type to play during tool execution for all tools from this MCP server, defaults to None
    :type tool_call_sound: ToolCallSoundType, optional
    :param tool_call_sound_behavior: Determines how the tool call sound should be played., defaults to None
    :type tool_call_sound_behavior: ToolCallSoundBehavior, optional
    :param execution_mode: execution_mode, defaults to None
    :type execution_mode: ToolExecutionMode, optional
    :param large_result_handling: How the agent receives a result too large to keep in the conversation. With enabled true, the agent sees a preview and reads the parts it needs; with enabled false, it always gets the whole result. A new server that leaves this out gets enabled true. Applies to every tool from this MCP server unless overridden per tool., defaults to None
    :type large_result_handling: LargeResultHandling, optional
    :param response_timeout_secs: The maximum time in seconds to wait for each MCP tool call to complete. Must be between 5 and 300 seconds (inclusive)., defaults to None
    :type response_timeout_secs: int, optional
    :param tool_config_overrides: List of per-tool configuration overrides that override the server-level defaults for specific tools, defaults to None
    :type tool_config_overrides: List[McpToolConfigOverrideOutput], optional
    :param disable_compression: Whether to disable HTTP compression for this MCP server. Enable this if the server does not support compressed responses., defaults to None
    :type disable_compression: bool, optional
    """

    approval_policy: Optional[McpApprovalPolicy] = Field(
        default=None,
        description="Defines the MCP server-level approval policy for tool execution.",
    )
    tool_approval_hashes: Optional[List[McpToolApprovalHash]] = Field(
        default=None,
        description="List of tool approval hashes for per-tool approval when approval_policy is REQUIRE_APPROVAL_PER_TOOL",
    )
    transport: Optional[McpServerTransport] = Field(
        default=None, description="Supported MCP server transport types."
    )
    url: McpServerConfigOutputUrl = Field(
        description="The URL of the MCP server, if this contains a secret please store as a workspace secret, otherwise store as a plain string. Must use https"
    )
    secret_token: Optional[McpServerConfigOutputSecretToken] = Field(
        default=None,
        description="The secret token (Authorization header) stored as a workspace secret or in-place secret",
    )
    request_headers: Optional[Dict[str, McpServerConfigOutputRequestHeadersValue]] = (
        Field(default=None, description="The headers included in the request")
    )
    request_meta: Optional[Dict[str, McpServerConfigOutputRequestMetaValue]] = Field(
        default=None,
        description="Entries sent in the MCP `_meta` field of tools/call requests. Values may be JSON scalars, or references to a workspace secret, dynamic variable, or environment variable resolved per call.",
    )
    auth_connection: Optional[McpServerConfigOutputAuthConnection] = Field(
        default=None,
        description="Optional auth connection to use for authentication with this MCP server",
    )
    name: str
    description: Optional[str] = Field(default=None)
    force_pre_tool_speech: Optional[bool] = Field(
        default=None,
        description="DEPRECATED: use `pre_tool_speech` instead. If true, all tools from this MCP server will require pre-tool execution speech.",
    )
    pre_tool_speech: Optional[PreToolSpeechMode] = Field(default=None)
    disable_interruptions: Optional[bool] = Field(
        default=None,
        description="DEPRECATED: use `interruption_mode` instead. If true, the user will not be able to interrupt the agent while any tool from this MCP server is running.",
    )
    interruption_mode: Optional[ToolInterruptionMode] = Field(default=None)
    tool_call_sound: Optional[ToolCallSoundType] = Field(
        default=None,
        description="Predefined tool call sound type to play during tool execution for all tools from this MCP server",
    )
    tool_call_sound_behavior: Optional[ToolCallSoundBehavior] = Field(
        default=None, description="Determines how the tool call sound should be played."
    )
    execution_mode: Optional[ToolExecutionMode] = Field(default=None)
    large_result_handling: Optional[LargeResultHandling] = Field(
        default=None,
        description="How the agent receives a result too large to keep in the conversation. With enabled true, the agent sees a preview and reads the parts it needs; with enabled false, it always gets the whole result. A new server that leaves this out gets enabled true. Applies to every tool from this MCP server unless overridden per tool.",
    )
    response_timeout_secs: Optional[int] = Field(
        default=None,
        description="The maximum time in seconds to wait for each MCP tool call to complete. Must be between 5 and 300 seconds (inclusive).",
    )
    tool_config_overrides: Optional[List[McpToolConfigOverrideOutput]] = Field(
        default=None,
        description="List of per-tool configuration overrides that override the server-level defaults for specific tools",
    )
    disable_compression: Optional[bool] = Field(
        default=None,
        description="Whether to disable HTTP compression for this MCP server. Enable this if the server does not support compressed responses.",
    )
