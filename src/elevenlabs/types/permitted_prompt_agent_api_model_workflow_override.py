from __future__ import annotations
from typing import Union
from typing import List
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Annotated
from pydantic import TypeAdapter
from typing import Literal
from .utils.base_model import BaseModel
from .withheld import Withheld
from .llm import Llm
from .llm_reasoning_effort import LlmReasoningEffort
from .llm_service_tier import LlmServiceTier
from .permitted_built_in_tools_workflow_override import (
    PermittedBuiltInToolsWorkflowOverride,
)
from .knowledge_base_locator import KnowledgeBaseLocator
from .custom_llm import CustomLlm
from .permitted_rag_config_workflow_override import PermittedRagConfigWorkflowOverride
from .backup_llm_default import BackupLlmDefault
from .backup_llm_disabled import BackupLlmDisabled
from .backup_llm_override import BackupLlmOverride
from .permitted_webhook_tool_config import PermittedWebhookToolConfig
from .permitted_client_tool_config import PermittedClientToolConfig
from .permitted_system_tool_config import PermittedSystemToolConfig
from .mcp_tool_config_output import McpToolConfigOutput
from .permitted_api_integration_webhook_tool_config import (
    PermittedApiIntegrationWebhookToolConfig,
)
from .smb_tool_config import SmbToolConfig

# Union type for PermittedPromptAgentApiModelWorkflowOverridePrompt
# Pydantic will attempt to validate against each type in order
PermittedPromptAgentApiModelWorkflowOverridePrompt = Union[str, Withheld]
# TypeAdapter for runtime validation of PermittedPromptAgentApiModelWorkflowOverridePrompt
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

PermittedPromptAgentApiModelWorkflowOverridePrompt_adapter: TypeAdapter[Any] = (
    TypeAdapter(PermittedPromptAgentApiModelWorkflowOverridePrompt)
)


# Union type for PermittedPromptAgentApiModelWorkflowOverrideLlm
# Pydantic will attempt to validate against each type in order
PermittedPromptAgentApiModelWorkflowOverrideLlm = Union[str, Withheld]
# TypeAdapter for runtime validation of PermittedPromptAgentApiModelWorkflowOverrideLlm
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

PermittedPromptAgentApiModelWorkflowOverrideLlm_adapter: TypeAdapter[Any] = TypeAdapter(
    PermittedPromptAgentApiModelWorkflowOverrideLlm
)


# Union type for PermittedPromptAgentApiModelWorkflowOverrideReasoningEffort
# Pydantic will attempt to validate against each type in order
PermittedPromptAgentApiModelWorkflowOverrideReasoningEffort = Union[str, Withheld]
# TypeAdapter for runtime validation of PermittedPromptAgentApiModelWorkflowOverrideReasoningEffort
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

PermittedPromptAgentApiModelWorkflowOverrideReasoningEffort_adapter: TypeAdapter[
    Any
] = TypeAdapter(PermittedPromptAgentApiModelWorkflowOverrideReasoningEffort)


# Union type for PermittedPromptAgentApiModelWorkflowOverrideServiceTier
# Pydantic will attempt to validate against each type in order
PermittedPromptAgentApiModelWorkflowOverrideServiceTier = Union[str, Withheld]
# TypeAdapter for runtime validation of PermittedPromptAgentApiModelWorkflowOverrideServiceTier
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

PermittedPromptAgentApiModelWorkflowOverrideServiceTier_adapter: TypeAdapter[Any] = (
    TypeAdapter(PermittedPromptAgentApiModelWorkflowOverrideServiceTier)
)


# Union type for PermittedPromptAgentApiModelWorkflowOverrideThinkingBudget
# Pydantic will attempt to validate against each type in order
PermittedPromptAgentApiModelWorkflowOverrideThinkingBudget = Union[int, Withheld]
# TypeAdapter for runtime validation of PermittedPromptAgentApiModelWorkflowOverrideThinkingBudget
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

PermittedPromptAgentApiModelWorkflowOverrideThinkingBudget_adapter: TypeAdapter[Any] = (
    TypeAdapter(PermittedPromptAgentApiModelWorkflowOverrideThinkingBudget)
)


# Union type for PermittedPromptAgentApiModelWorkflowOverrideEnableReasoningSummary
# Pydantic will attempt to validate against each type in order
PermittedPromptAgentApiModelWorkflowOverrideEnableReasoningSummary = Union[
    bool, Withheld
]
# TypeAdapter for runtime validation of PermittedPromptAgentApiModelWorkflowOverrideEnableReasoningSummary
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

PermittedPromptAgentApiModelWorkflowOverrideEnableReasoningSummary_adapter: TypeAdapter[
    Any
] = TypeAdapter(PermittedPromptAgentApiModelWorkflowOverrideEnableReasoningSummary)


# Union type for PermittedPromptAgentApiModelWorkflowOverrideTemperature
# Pydantic will attempt to validate against each type in order
PermittedPromptAgentApiModelWorkflowOverrideTemperature = Union[float, Withheld]
# TypeAdapter for runtime validation of PermittedPromptAgentApiModelWorkflowOverrideTemperature
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

PermittedPromptAgentApiModelWorkflowOverrideTemperature_adapter: TypeAdapter[Any] = (
    TypeAdapter(PermittedPromptAgentApiModelWorkflowOverrideTemperature)
)


# Union type for PermittedPromptAgentApiModelWorkflowOverrideMaxTokens
# Pydantic will attempt to validate against each type in order
PermittedPromptAgentApiModelWorkflowOverrideMaxTokens = Union[int, Withheld]
# TypeAdapter for runtime validation of PermittedPromptAgentApiModelWorkflowOverrideMaxTokens
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

PermittedPromptAgentApiModelWorkflowOverrideMaxTokens_adapter: TypeAdapter[Any] = (
    TypeAdapter(PermittedPromptAgentApiModelWorkflowOverrideMaxTokens)
)


# Union type for PermittedPromptAgentApiModelWorkflowOverrideToolIds
# Pydantic will attempt to validate against each type in order
PermittedPromptAgentApiModelWorkflowOverrideToolIds = Union[List[str], Withheld]
# TypeAdapter for runtime validation of PermittedPromptAgentApiModelWorkflowOverrideToolIds
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

PermittedPromptAgentApiModelWorkflowOverrideToolIds_adapter: TypeAdapter[Any] = (
    TypeAdapter(PermittedPromptAgentApiModelWorkflowOverrideToolIds)
)


# Union type for PermittedPromptAgentApiModelWorkflowOverrideToolIdsStrict
# Pydantic will attempt to validate against each type in order
PermittedPromptAgentApiModelWorkflowOverrideToolIdsStrict = Union[bool, Withheld]
# TypeAdapter for runtime validation of PermittedPromptAgentApiModelWorkflowOverrideToolIdsStrict
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

PermittedPromptAgentApiModelWorkflowOverrideToolIdsStrict_adapter: TypeAdapter[Any] = (
    TypeAdapter(PermittedPromptAgentApiModelWorkflowOverrideToolIdsStrict)
)


# Union type for PermittedPromptAgentApiModelWorkflowOverrideBuiltInTools
# Pydantic will attempt to validate against each type in order
PermittedPromptAgentApiModelWorkflowOverrideBuiltInTools = Union[
    PermittedBuiltInToolsWorkflowOverride, Withheld
]
# TypeAdapter for runtime validation of PermittedPromptAgentApiModelWorkflowOverrideBuiltInTools
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

PermittedPromptAgentApiModelWorkflowOverrideBuiltInTools_adapter: TypeAdapter[Any] = (
    TypeAdapter(PermittedPromptAgentApiModelWorkflowOverrideBuiltInTools)
)


# Union type for PermittedPromptAgentApiModelWorkflowOverrideEnableParallelToolCalls
# Pydantic will attempt to validate against each type in order
PermittedPromptAgentApiModelWorkflowOverrideEnableParallelToolCalls = Union[
    bool, Withheld
]
# TypeAdapter for runtime validation of PermittedPromptAgentApiModelWorkflowOverrideEnableParallelToolCalls
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

PermittedPromptAgentApiModelWorkflowOverrideEnableParallelToolCalls_adapter: TypeAdapter[
    Any
] = TypeAdapter(PermittedPromptAgentApiModelWorkflowOverrideEnableParallelToolCalls)


# Union type for PermittedPromptAgentApiModelWorkflowOverrideMcpServerIds
# Pydantic will attempt to validate against each type in order
PermittedPromptAgentApiModelWorkflowOverrideMcpServerIds = Union[List[str], Withheld]
# TypeAdapter for runtime validation of PermittedPromptAgentApiModelWorkflowOverrideMcpServerIds
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

PermittedPromptAgentApiModelWorkflowOverrideMcpServerIds_adapter: TypeAdapter[Any] = (
    TypeAdapter(PermittedPromptAgentApiModelWorkflowOverrideMcpServerIds)
)


# Union type for PermittedPromptAgentApiModelWorkflowOverrideNativeMcpServerIds
# Pydantic will attempt to validate against each type in order
PermittedPromptAgentApiModelWorkflowOverrideNativeMcpServerIds = Union[
    List[str], Withheld
]
# TypeAdapter for runtime validation of PermittedPromptAgentApiModelWorkflowOverrideNativeMcpServerIds
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

PermittedPromptAgentApiModelWorkflowOverrideNativeMcpServerIds_adapter: TypeAdapter[
    Any
] = TypeAdapter(PermittedPromptAgentApiModelWorkflowOverrideNativeMcpServerIds)


# Union type for PermittedPromptAgentApiModelWorkflowOverrideKnowledgeBase
# Pydantic will attempt to validate against each type in order
PermittedPromptAgentApiModelWorkflowOverrideKnowledgeBase = Union[
    List[KnowledgeBaseLocator], Withheld
]
# TypeAdapter for runtime validation of PermittedPromptAgentApiModelWorkflowOverrideKnowledgeBase
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

PermittedPromptAgentApiModelWorkflowOverrideKnowledgeBase_adapter: TypeAdapter[Any] = (
    TypeAdapter(PermittedPromptAgentApiModelWorkflowOverrideKnowledgeBase)
)


# Union type for PermittedPromptAgentApiModelWorkflowOverrideCustomLlm
# Pydantic will attempt to validate against each type in order
PermittedPromptAgentApiModelWorkflowOverrideCustomLlm = Union[CustomLlm, Withheld]
# TypeAdapter for runtime validation of PermittedPromptAgentApiModelWorkflowOverrideCustomLlm
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

PermittedPromptAgentApiModelWorkflowOverrideCustomLlm_adapter: TypeAdapter[Any] = (
    TypeAdapter(PermittedPromptAgentApiModelWorkflowOverrideCustomLlm)
)


# Union type for PermittedPromptAgentApiModelWorkflowOverrideIgnoreDefaultPersonality
# Pydantic will attempt to validate against each type in order
PermittedPromptAgentApiModelWorkflowOverrideIgnoreDefaultPersonality = Union[
    bool, Withheld
]
# TypeAdapter for runtime validation of PermittedPromptAgentApiModelWorkflowOverrideIgnoreDefaultPersonality
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

PermittedPromptAgentApiModelWorkflowOverrideIgnoreDefaultPersonality_adapter: TypeAdapter[
    Any
] = TypeAdapter(PermittedPromptAgentApiModelWorkflowOverrideIgnoreDefaultPersonality)


# Union type for PermittedPromptAgentApiModelWorkflowOverrideRag
# Pydantic will attempt to validate against each type in order
PermittedPromptAgentApiModelWorkflowOverrideRag = Union[
    PermittedRagConfigWorkflowOverride, Withheld
]
# TypeAdapter for runtime validation of PermittedPromptAgentApiModelWorkflowOverrideRag
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

PermittedPromptAgentApiModelWorkflowOverrideRag_adapter: TypeAdapter[Any] = TypeAdapter(
    PermittedPromptAgentApiModelWorkflowOverrideRag
)


# Union type for PermittedPromptAgentApiModelWorkflowOverrideTimezone
# Pydantic will attempt to validate against each type in order
PermittedPromptAgentApiModelWorkflowOverrideTimezone = Union[str, Withheld]
# TypeAdapter for runtime validation of PermittedPromptAgentApiModelWorkflowOverrideTimezone
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

PermittedPromptAgentApiModelWorkflowOverrideTimezone_adapter: TypeAdapter[Any] = (
    TypeAdapter(PermittedPromptAgentApiModelWorkflowOverrideTimezone)
)


# Union type for PermittedPromptAgentApiModelWorkflowOverrideBackupLlmConfig
# Pydantic will attempt to validate against each type in order
PermittedPromptAgentApiModelWorkflowOverrideBackupLlmConfig = Union[
    BackupLlmDefault, BackupLlmDisabled, BackupLlmOverride, Withheld
]
# TypeAdapter for runtime validation of PermittedPromptAgentApiModelWorkflowOverrideBackupLlmConfig
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

PermittedPromptAgentApiModelWorkflowOverrideBackupLlmConfig_adapter: TypeAdapter[
    Any
] = TypeAdapter(PermittedPromptAgentApiModelWorkflowOverrideBackupLlmConfig)


# Union type for PermittedPromptAgentApiModelWorkflowOverrideCascadeTimeoutSeconds
# Pydantic will attempt to validate against each type in order
PermittedPromptAgentApiModelWorkflowOverrideCascadeTimeoutSeconds = Union[
    float, Withheld
]
# TypeAdapter for runtime validation of PermittedPromptAgentApiModelWorkflowOverrideCascadeTimeoutSeconds
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

PermittedPromptAgentApiModelWorkflowOverrideCascadeTimeoutSeconds_adapter: TypeAdapter[
    Any
] = TypeAdapter(PermittedPromptAgentApiModelWorkflowOverrideCascadeTimeoutSeconds)


# fernMode variant type for a shared-component member of Tools12
class Tools12_Webhook(PermittedWebhookToolConfig):
    type: Literal["webhook"] = Field(default="webhook", description="The type of tool")


# fernMode variant type for a shared-component member of Tools12
class Tools12_Client(PermittedClientToolConfig):
    type: Literal["client"] = Field(default="client", description="The type of tool")


# fernMode variant type for a shared-component member of Tools12
class Tools12_System(PermittedSystemToolConfig):
    type: Literal["system"] = Field(default="system", description="The type of tool")


# fernMode variant type for a shared-component member of Tools12
class Tools12_Mcp(McpToolConfigOutput):
    type: Literal["mcp"] = Field(default="mcp")


# fernMode variant type for a shared-component member of Tools12
class Tools12_ApiIntegrationWebhook(PermittedApiIntegrationWebhookToolConfig):
    type: Literal["api_integration_webhook"] = Field(default="api_integration_webhook")


# fernMode variant type for a shared-component member of Tools12
class Tools12_Smb(SmbToolConfig):
    type: Literal["smb"] = Field(default="smb", description="Tool type identifier")


# Union type for Tools12
# Pydantic selects the member by the value of its "type" field
Tools12 = Annotated[
    Union[
        Tools12_Webhook,
        Tools12_Client,
        Tools12_System,
        Tools12_Mcp,
        Tools12_ApiIntegrationWebhook,
        Tools12_Smb,
    ],
    Field(discriminator="type"),
]
# TypeAdapter for runtime validation of Tools12
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

Tools12_adapter: TypeAdapter[Any] = TypeAdapter(Tools12)


# Union type for PermittedPromptAgentApiModelWorkflowOverrideTools
# Pydantic will attempt to validate against each type in order
PermittedPromptAgentApiModelWorkflowOverrideTools = Union[List[Tools12], Withheld]
# TypeAdapter for runtime validation of PermittedPromptAgentApiModelWorkflowOverrideTools
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

PermittedPromptAgentApiModelWorkflowOverrideTools_adapter: TypeAdapter[Any] = (
    TypeAdapter(PermittedPromptAgentApiModelWorkflowOverrideTools)
)


class PermittedPromptAgentApiModelWorkflowOverride(BaseModel):
    """PermittedPromptAgentApiModelWorkflowOverride

    :param prompt: The prompt for the agent, defaults to None
    :type prompt: PermittedPromptAgentApiModelWorkflowOverridePrompt, optional
    :param llm: The LLM to query with the prompt and the chat history. If using data residency, the LLM must be supported in the data residency environment, defaults to None
    :type llm: PermittedPromptAgentApiModelWorkflowOverrideLlm, optional
    :param reasoning_effort: Reasoning effort of the model. Only available for some models., defaults to None
    :type reasoning_effort: PermittedPromptAgentApiModelWorkflowOverrideReasoningEffort, optional
    :param service_tier: Service tier of the model, trading a per-token price premium for higher token throughput. Only available for some models., defaults to None
    :type service_tier: PermittedPromptAgentApiModelWorkflowOverrideServiceTier, optional
    :param thinking_budget: Max number of tokens used for thinking. Use 0 to turn off if supported by the model., defaults to None
    :type thinking_budget: PermittedPromptAgentApiModelWorkflowOverrideThinkingBudget, optional
    :param enable_reasoning_summary: Enable model reasoning summaries. When disabled, we do not request summaries from provider if possible for faster TTFB. Not ZRM compatible., defaults to None
    :type enable_reasoning_summary: PermittedPromptAgentApiModelWorkflowOverrideEnableReasoningSummary, optional
    :param temperature: The temperature for the LLM. Defaults to 0. Set to null to omit the parameter from the LLM request entirely (useful for custom LLMs that reject the temperature field)., defaults to None
    :type temperature: PermittedPromptAgentApiModelWorkflowOverrideTemperature, optional
    :param max_tokens: If greater than 0, maximum number of tokens the LLM can predict, defaults to None
    :type max_tokens: PermittedPromptAgentApiModelWorkflowOverrideMaxTokens, optional
    :param tool_ids: A list of IDs of tools used by the agent, defaults to None
    :type tool_ids: PermittedPromptAgentApiModelWorkflowOverrideToolIds, optional
    :param tool_ids_strict: Only applies as a conversation override, allowed whenever tool_ids may be overridden. When true, the overridden tool_ids is the full list of tools allowed in the conversation, including tools on workflow nodes. Ignored when set on the agent., defaults to None
    :type tool_ids_strict: PermittedPromptAgentApiModelWorkflowOverrideToolIdsStrict, optional
    :param built_in_tools: Built-in system tools to be used by the agent, defaults to None
    :type built_in_tools: PermittedPromptAgentApiModelWorkflowOverrideBuiltInTools, optional
    :param enable_parallel_tool_calls: Enable parallel tool calling. When enabled, the agent can execute multiple tools in parallel within a single turn. Not supported by all models., defaults to None
    :type enable_parallel_tool_calls: PermittedPromptAgentApiModelWorkflowOverrideEnableParallelToolCalls, optional
    :param mcp_server_ids: A list of MCP server ids to be used by the agent, defaults to None
    :type mcp_server_ids: PermittedPromptAgentApiModelWorkflowOverrideMcpServerIds, optional
    :param native_mcp_server_ids: A list of Native MCP server ids to be used by the agent, defaults to None
    :type native_mcp_server_ids: PermittedPromptAgentApiModelWorkflowOverrideNativeMcpServerIds, optional
    :param knowledge_base: A list of knowledge bases to be used by the agent, defaults to None
    :type knowledge_base: PermittedPromptAgentApiModelWorkflowOverrideKnowledgeBase, optional
    :param custom_llm: Definition for a custom LLM if LLM field is set to 'CUSTOM_LLM', defaults to None
    :type custom_llm: PermittedPromptAgentApiModelWorkflowOverrideCustomLlm, optional
    :param ignore_default_personality: Whether to remove the default personality lines from the system prompt, defaults to None
    :type ignore_default_personality: PermittedPromptAgentApiModelWorkflowOverrideIgnoreDefaultPersonality, optional
    :param rag: Configuration for RAG, defaults to None
    :type rag: PermittedPromptAgentApiModelWorkflowOverrideRag, optional
    :param timezone: Timezone for displaying current time in system prompt. If set, the current time will be included in the system prompt using this timezone. Must be a valid timezone name (e.g., 'America/New_York', 'Europe/London', 'UTC'). Recommended for accurate time-aware responses; without this, the agent has no knowledge of the current date/time unless you provide it via dynamic variables or tools, which can lead to incorrect or hallucinated time references., defaults to None
    :type timezone: PermittedPromptAgentApiModelWorkflowOverrideTimezone, optional
    :param backup_llm_config: Configuration for backup LLM cascading. Can be disabled, use system defaults, or specify custom order., defaults to None
    :type backup_llm_config: PermittedPromptAgentApiModelWorkflowOverrideBackupLlmConfig, optional
    :param cascade_timeout_seconds: Time in seconds before cascading to backup LLM. Must be between 2 and 15 seconds., defaults to None
    :type cascade_timeout_seconds: PermittedPromptAgentApiModelWorkflowOverrideCascadeTimeoutSeconds, optional
    :param tools: A list of tools that the agent can use over the course of the conversation, use tool_ids instead, defaults to None
    :type tools: PermittedPromptAgentApiModelWorkflowOverrideTools, optional
    """

    prompt: Optional[PermittedPromptAgentApiModelWorkflowOverridePrompt] = Field(
        default=None, description="The prompt for the agent"
    )
    llm: Optional[PermittedPromptAgentApiModelWorkflowOverrideLlm] = Field(
        default=None,
        description="The LLM to query with the prompt and the chat history. If using data residency, the LLM must be supported in the data residency environment",
    )
    reasoning_effort: Optional[
        PermittedPromptAgentApiModelWorkflowOverrideReasoningEffort
    ] = Field(
        default=None,
        description="Reasoning effort of the model. Only available for some models.",
    )
    service_tier: Optional[PermittedPromptAgentApiModelWorkflowOverrideServiceTier] = (
        Field(
            default=None,
            description="Service tier of the model, trading a per-token price premium for higher token throughput. Only available for some models.",
        )
    )
    thinking_budget: Optional[
        PermittedPromptAgentApiModelWorkflowOverrideThinkingBudget
    ] = Field(
        default=None,
        description="Max number of tokens used for thinking. Use 0 to turn off if supported by the model.",
    )
    enable_reasoning_summary: Optional[
        PermittedPromptAgentApiModelWorkflowOverrideEnableReasoningSummary
    ] = Field(
        default=None,
        description="Enable model reasoning summaries. When disabled, we do not request summaries from provider if possible for faster TTFB. Not ZRM compatible.",
    )
    temperature: Optional[PermittedPromptAgentApiModelWorkflowOverrideTemperature] = (
        Field(
            default=None,
            description="The temperature for the LLM. Defaults to 0. Set to null to omit the parameter from the LLM request entirely (useful for custom LLMs that reject the temperature field).",
        )
    )
    max_tokens: Optional[PermittedPromptAgentApiModelWorkflowOverrideMaxTokens] = Field(
        default=None,
        description="If greater than 0, maximum number of tokens the LLM can predict",
    )
    tool_ids: Optional[PermittedPromptAgentApiModelWorkflowOverrideToolIds] = Field(
        default=None, description="A list of IDs of tools used by the agent"
    )
    tool_ids_strict: Optional[
        PermittedPromptAgentApiModelWorkflowOverrideToolIdsStrict
    ] = Field(
        default=None,
        description="Only applies as a conversation override, allowed whenever tool_ids may be overridden. When true, the overridden tool_ids is the full list of tools allowed in the conversation, including tools on workflow nodes. Ignored when set on the agent.",
    )
    built_in_tools: Optional[
        PermittedPromptAgentApiModelWorkflowOverrideBuiltInTools
    ] = Field(default=None, description="Built-in system tools to be used by the agent")
    enable_parallel_tool_calls: Optional[
        PermittedPromptAgentApiModelWorkflowOverrideEnableParallelToolCalls
    ] = Field(
        default=None,
        description="Enable parallel tool calling. When enabled, the agent can execute multiple tools in parallel within a single turn. Not supported by all models.",
    )
    mcp_server_ids: Optional[
        PermittedPromptAgentApiModelWorkflowOverrideMcpServerIds
    ] = Field(
        default=None, description="A list of MCP server ids to be used by the agent"
    )
    native_mcp_server_ids: Optional[
        PermittedPromptAgentApiModelWorkflowOverrideNativeMcpServerIds
    ] = Field(
        default=None,
        description="A list of Native MCP server ids to be used by the agent",
    )
    knowledge_base: Optional[
        PermittedPromptAgentApiModelWorkflowOverrideKnowledgeBase
    ] = Field(
        default=None, description="A list of knowledge bases to be used by the agent"
    )
    custom_llm: Optional[PermittedPromptAgentApiModelWorkflowOverrideCustomLlm] = Field(
        default=None,
        description="Definition for a custom LLM if LLM field is set to 'CUSTOM_LLM'",
    )
    ignore_default_personality: Optional[
        PermittedPromptAgentApiModelWorkflowOverrideIgnoreDefaultPersonality
    ] = Field(
        default=None,
        description="Whether to remove the default personality lines from the system prompt",
    )
    rag: Optional[PermittedPromptAgentApiModelWorkflowOverrideRag] = Field(
        default=None, description="Configuration for RAG"
    )
    timezone: Optional[PermittedPromptAgentApiModelWorkflowOverrideTimezone] = Field(
        default=None,
        description="Timezone for displaying current time in system prompt. If set, the current time will be included in the system prompt using this timezone. Must be a valid timezone name (e.g., 'America/New_York', 'Europe/London', 'UTC'). Recommended for accurate time-aware responses; without this, the agent has no knowledge of the current date/time unless you provide it via dynamic variables or tools, which can lead to incorrect or hallucinated time references.",
    )
    backup_llm_config: Optional[
        PermittedPromptAgentApiModelWorkflowOverrideBackupLlmConfig
    ] = Field(
        default=None,
        description="Configuration for backup LLM cascading. Can be disabled, use system defaults, or specify custom order.",
    )
    cascade_timeout_seconds: Optional[
        PermittedPromptAgentApiModelWorkflowOverrideCascadeTimeoutSeconds
    ] = Field(
        default=None,
        description="Time in seconds before cascading to backup LLM. Must be between 2 and 15 seconds.",
    )
    tools: Optional[PermittedPromptAgentApiModelWorkflowOverrideTools] = Field(
        default=None,
        description="A list of tools that the agent can use over the course of the conversation, use tool_ids instead",
    )
