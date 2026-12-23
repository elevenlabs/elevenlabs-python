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
from .permitted_built_in_tools import PermittedBuiltInTools
from .knowledge_base_locator import KnowledgeBaseLocator
from .custom_llm import CustomLlm
from .permitted_rag_config import PermittedRagConfig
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

# Union type for PermittedPromptAgentApiModelPrompt
# Pydantic will attempt to validate against each type in order
PermittedPromptAgentApiModelPrompt = Union[str, Withheld]
# TypeAdapter for runtime validation of PermittedPromptAgentApiModelPrompt
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

PermittedPromptAgentApiModelPrompt_adapter: TypeAdapter[Any] = TypeAdapter(
    PermittedPromptAgentApiModelPrompt
)


# Union type for PermittedPromptAgentApiModelLlm
# Pydantic will attempt to validate against each type in order
PermittedPromptAgentApiModelLlm = Union[str, Withheld]
# TypeAdapter for runtime validation of PermittedPromptAgentApiModelLlm
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

PermittedPromptAgentApiModelLlm_adapter: TypeAdapter[Any] = TypeAdapter(
    PermittedPromptAgentApiModelLlm
)


# Union type for PermittedPromptAgentApiModelReasoningEffort
# Pydantic will attempt to validate against each type in order
PermittedPromptAgentApiModelReasoningEffort = Union[str, Withheld]
# TypeAdapter for runtime validation of PermittedPromptAgentApiModelReasoningEffort
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

PermittedPromptAgentApiModelReasoningEffort_adapter: TypeAdapter[Any] = TypeAdapter(
    PermittedPromptAgentApiModelReasoningEffort
)


# Union type for PermittedPromptAgentApiModelServiceTier
# Pydantic will attempt to validate against each type in order
PermittedPromptAgentApiModelServiceTier = Union[str, Withheld]
# TypeAdapter for runtime validation of PermittedPromptAgentApiModelServiceTier
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

PermittedPromptAgentApiModelServiceTier_adapter: TypeAdapter[Any] = TypeAdapter(
    PermittedPromptAgentApiModelServiceTier
)


# Union type for PermittedPromptAgentApiModelThinkingBudget
# Pydantic will attempt to validate against each type in order
PermittedPromptAgentApiModelThinkingBudget = Union[int, Withheld]
# TypeAdapter for runtime validation of PermittedPromptAgentApiModelThinkingBudget
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

PermittedPromptAgentApiModelThinkingBudget_adapter: TypeAdapter[Any] = TypeAdapter(
    PermittedPromptAgentApiModelThinkingBudget
)


# Union type for PermittedPromptAgentApiModelEnableReasoningSummary
# Pydantic will attempt to validate against each type in order
PermittedPromptAgentApiModelEnableReasoningSummary = Union[bool, Withheld]
# TypeAdapter for runtime validation of PermittedPromptAgentApiModelEnableReasoningSummary
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

PermittedPromptAgentApiModelEnableReasoningSummary_adapter: TypeAdapter[Any] = (
    TypeAdapter(PermittedPromptAgentApiModelEnableReasoningSummary)
)


# Union type for PermittedPromptAgentApiModelTemperature
# Pydantic will attempt to validate against each type in order
PermittedPromptAgentApiModelTemperature = Union[float, Withheld]
# TypeAdapter for runtime validation of PermittedPromptAgentApiModelTemperature
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

PermittedPromptAgentApiModelTemperature_adapter: TypeAdapter[Any] = TypeAdapter(
    PermittedPromptAgentApiModelTemperature
)


# Union type for PermittedPromptAgentApiModelMaxTokens
# Pydantic will attempt to validate against each type in order
PermittedPromptAgentApiModelMaxTokens = Union[int, Withheld]
# TypeAdapter for runtime validation of PermittedPromptAgentApiModelMaxTokens
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

PermittedPromptAgentApiModelMaxTokens_adapter: TypeAdapter[Any] = TypeAdapter(
    PermittedPromptAgentApiModelMaxTokens
)


# Union type for PermittedPromptAgentApiModelToolIds
# Pydantic will attempt to validate against each type in order
PermittedPromptAgentApiModelToolIds = Union[List[str], Withheld]
# TypeAdapter for runtime validation of PermittedPromptAgentApiModelToolIds
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

PermittedPromptAgentApiModelToolIds_adapter: TypeAdapter[Any] = TypeAdapter(
    PermittedPromptAgentApiModelToolIds
)


# Union type for PermittedPromptAgentApiModelToolIdsStrict
# Pydantic will attempt to validate against each type in order
PermittedPromptAgentApiModelToolIdsStrict = Union[bool, Withheld]
# TypeAdapter for runtime validation of PermittedPromptAgentApiModelToolIdsStrict
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

PermittedPromptAgentApiModelToolIdsStrict_adapter: TypeAdapter[Any] = TypeAdapter(
    PermittedPromptAgentApiModelToolIdsStrict
)


# Union type for PermittedPromptAgentApiModelBuiltInTools
# Pydantic will attempt to validate against each type in order
PermittedPromptAgentApiModelBuiltInTools = Union[PermittedBuiltInTools, Withheld]
# TypeAdapter for runtime validation of PermittedPromptAgentApiModelBuiltInTools
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

PermittedPromptAgentApiModelBuiltInTools_adapter: TypeAdapter[Any] = TypeAdapter(
    PermittedPromptAgentApiModelBuiltInTools
)


# Union type for PermittedPromptAgentApiModelEnableParallelToolCalls
# Pydantic will attempt to validate against each type in order
PermittedPromptAgentApiModelEnableParallelToolCalls = Union[bool, Withheld]
# TypeAdapter for runtime validation of PermittedPromptAgentApiModelEnableParallelToolCalls
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

PermittedPromptAgentApiModelEnableParallelToolCalls_adapter: TypeAdapter[Any] = (
    TypeAdapter(PermittedPromptAgentApiModelEnableParallelToolCalls)
)


# Union type for PermittedPromptAgentApiModelMcpServerIds
# Pydantic will attempt to validate against each type in order
PermittedPromptAgentApiModelMcpServerIds = Union[List[str], Withheld]
# TypeAdapter for runtime validation of PermittedPromptAgentApiModelMcpServerIds
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

PermittedPromptAgentApiModelMcpServerIds_adapter: TypeAdapter[Any] = TypeAdapter(
    PermittedPromptAgentApiModelMcpServerIds
)


# Union type for PermittedPromptAgentApiModelNativeMcpServerIds
# Pydantic will attempt to validate against each type in order
PermittedPromptAgentApiModelNativeMcpServerIds = Union[List[str], Withheld]
# TypeAdapter for runtime validation of PermittedPromptAgentApiModelNativeMcpServerIds
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

PermittedPromptAgentApiModelNativeMcpServerIds_adapter: TypeAdapter[Any] = TypeAdapter(
    PermittedPromptAgentApiModelNativeMcpServerIds
)


# Union type for PermittedPromptAgentApiModelKnowledgeBase
# Pydantic will attempt to validate against each type in order
PermittedPromptAgentApiModelKnowledgeBase = Union[List[KnowledgeBaseLocator], Withheld]
# TypeAdapter for runtime validation of PermittedPromptAgentApiModelKnowledgeBase
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

PermittedPromptAgentApiModelKnowledgeBase_adapter: TypeAdapter[Any] = TypeAdapter(
    PermittedPromptAgentApiModelKnowledgeBase
)


# Union type for PermittedPromptAgentApiModelCustomLlm
# Pydantic will attempt to validate against each type in order
PermittedPromptAgentApiModelCustomLlm = Union[CustomLlm, Withheld]
# TypeAdapter for runtime validation of PermittedPromptAgentApiModelCustomLlm
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

PermittedPromptAgentApiModelCustomLlm_adapter: TypeAdapter[Any] = TypeAdapter(
    PermittedPromptAgentApiModelCustomLlm
)


# Union type for PermittedPromptAgentApiModelIgnoreDefaultPersonality
# Pydantic will attempt to validate against each type in order
PermittedPromptAgentApiModelIgnoreDefaultPersonality = Union[bool, Withheld]
# TypeAdapter for runtime validation of PermittedPromptAgentApiModelIgnoreDefaultPersonality
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

PermittedPromptAgentApiModelIgnoreDefaultPersonality_adapter: TypeAdapter[Any] = (
    TypeAdapter(PermittedPromptAgentApiModelIgnoreDefaultPersonality)
)


# Union type for PermittedPromptAgentApiModelRag
# Pydantic will attempt to validate against each type in order
PermittedPromptAgentApiModelRag = Union[PermittedRagConfig, Withheld]
# TypeAdapter for runtime validation of PermittedPromptAgentApiModelRag
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

PermittedPromptAgentApiModelRag_adapter: TypeAdapter[Any] = TypeAdapter(
    PermittedPromptAgentApiModelRag
)


# Union type for PermittedPromptAgentApiModelTimezone
# Pydantic will attempt to validate against each type in order
PermittedPromptAgentApiModelTimezone = Union[str, Withheld]
# TypeAdapter for runtime validation of PermittedPromptAgentApiModelTimezone
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

PermittedPromptAgentApiModelTimezone_adapter: TypeAdapter[Any] = TypeAdapter(
    PermittedPromptAgentApiModelTimezone
)


# fernMode variant type for a shared-component member of BackupLlmConfig1
class BackupLlmConfig1_Default(BackupLlmDefault):
    preference: Literal["default"] = Field(default="default")


# fernMode variant type for a shared-component member of BackupLlmConfig1
class BackupLlmConfig1_Disabled(BackupLlmDisabled):
    preference: Literal["disabled"] = Field(default="disabled")


# fernMode variant type for a shared-component member of BackupLlmConfig1
class BackupLlmConfig1_Override(BackupLlmOverride):
    preference: Literal["override"] = Field(default="override")


# Union type for BackupLlmConfig1
# Pydantic selects the member by the value of its "preference" field
BackupLlmConfig1 = Annotated[
    Union[
        BackupLlmConfig1_Default, BackupLlmConfig1_Disabled, BackupLlmConfig1_Override
    ],
    Field(discriminator="preference"),
]
# TypeAdapter for runtime validation of BackupLlmConfig1
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

BackupLlmConfig1_adapter: TypeAdapter[Any] = TypeAdapter(BackupLlmConfig1)


# Union type for PermittedPromptAgentApiModelBackupLlmConfig
# Pydantic will attempt to validate against each type in order
PermittedPromptAgentApiModelBackupLlmConfig = Union[
    BackupLlmDefault, BackupLlmDisabled, BackupLlmOverride, Withheld
]
# TypeAdapter for runtime validation of PermittedPromptAgentApiModelBackupLlmConfig
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

PermittedPromptAgentApiModelBackupLlmConfig_adapter: TypeAdapter[Any] = TypeAdapter(
    PermittedPromptAgentApiModelBackupLlmConfig
)


# Union type for PermittedPromptAgentApiModelCascadeTimeoutSeconds
# Pydantic will attempt to validate against each type in order
PermittedPromptAgentApiModelCascadeTimeoutSeconds = Union[float, Withheld]
# TypeAdapter for runtime validation of PermittedPromptAgentApiModelCascadeTimeoutSeconds
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

PermittedPromptAgentApiModelCascadeTimeoutSeconds_adapter: TypeAdapter[Any] = (
    TypeAdapter(PermittedPromptAgentApiModelCascadeTimeoutSeconds)
)


# fernMode variant type for a shared-component member of Tools11
class Tools11_Webhook(PermittedWebhookToolConfig):
    type: Literal["webhook"] = Field(default="webhook", description="The type of tool")


# fernMode variant type for a shared-component member of Tools11
class Tools11_Client(PermittedClientToolConfig):
    type: Literal["client"] = Field(default="client", description="The type of tool")


# fernMode variant type for a shared-component member of Tools11
class Tools11_System(PermittedSystemToolConfig):
    type: Literal["system"] = Field(default="system", description="The type of tool")


# fernMode variant type for a shared-component member of Tools11
class Tools11_Mcp(McpToolConfigOutput):
    type: Literal["mcp"] = Field(default="mcp")


# fernMode variant type for a shared-component member of Tools11
class Tools11_ApiIntegrationWebhook(PermittedApiIntegrationWebhookToolConfig):
    type: Literal["api_integration_webhook"] = Field(default="api_integration_webhook")


# fernMode variant type for a shared-component member of Tools11
class Tools11_Smb(SmbToolConfig):
    type: Literal["smb"] = Field(default="smb", description="Tool type identifier")


# Union type for Tools11
# Pydantic selects the member by the value of its "type" field
Tools11 = Annotated[
    Union[
        Tools11_Webhook,
        Tools11_Client,
        Tools11_System,
        Tools11_Mcp,
        Tools11_ApiIntegrationWebhook,
        Tools11_Smb,
    ],
    Field(discriminator="type"),
]
# TypeAdapter for runtime validation of Tools11
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

Tools11_adapter: TypeAdapter[Any] = TypeAdapter(Tools11)


# Union type for PermittedPromptAgentApiModelTools
# Pydantic will attempt to validate against each type in order
PermittedPromptAgentApiModelTools = Union[List[Tools11], Withheld]
# TypeAdapter for runtime validation of PermittedPromptAgentApiModelTools
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

PermittedPromptAgentApiModelTools_adapter: TypeAdapter[Any] = TypeAdapter(
    PermittedPromptAgentApiModelTools
)


class PermittedPromptAgentApiModel(BaseModel):
    """PermittedPromptAgentApiModel

    :param prompt: The prompt for the agent, defaults to None
    :type prompt: PermittedPromptAgentApiModelPrompt, optional
    :param llm: The LLM to query with the prompt and the chat history. If using data residency, the LLM must be supported in the data residency environment, defaults to None
    :type llm: PermittedPromptAgentApiModelLlm, optional
    :param reasoning_effort: Reasoning effort of the model. Only available for some models., defaults to None
    :type reasoning_effort: PermittedPromptAgentApiModelReasoningEffort, optional
    :param service_tier: Service tier of the model, trading a per-token price premium for higher token throughput. Only available for some models., defaults to None
    :type service_tier: PermittedPromptAgentApiModelServiceTier, optional
    :param thinking_budget: Max number of tokens used for thinking. Use 0 to turn off if supported by the model., defaults to None
    :type thinking_budget: PermittedPromptAgentApiModelThinkingBudget, optional
    :param enable_reasoning_summary: Enable model reasoning summaries. When disabled, we do not request summaries from provider if possible for faster TTFB. Not ZRM compatible., defaults to None
    :type enable_reasoning_summary: PermittedPromptAgentApiModelEnableReasoningSummary, optional
    :param temperature: The temperature for the LLM. Defaults to 0. Set to null to omit the parameter from the LLM request entirely (useful for custom LLMs that reject the temperature field)., defaults to None
    :type temperature: PermittedPromptAgentApiModelTemperature, optional
    :param max_tokens: If greater than 0, maximum number of tokens the LLM can predict, defaults to None
    :type max_tokens: PermittedPromptAgentApiModelMaxTokens, optional
    :param tool_ids: A list of IDs of tools used by the agent, defaults to None
    :type tool_ids: PermittedPromptAgentApiModelToolIds, optional
    :param tool_ids_strict: Only applies as a conversation override, allowed whenever tool_ids may be overridden. When true, the overridden tool_ids is the full list of tools allowed in the conversation, including tools on workflow nodes. Ignored when set on the agent., defaults to None
    :type tool_ids_strict: PermittedPromptAgentApiModelToolIdsStrict, optional
    :param built_in_tools: Built-in system tools to be used by the agent, defaults to None
    :type built_in_tools: PermittedPromptAgentApiModelBuiltInTools, optional
    :param enable_parallel_tool_calls: Enable parallel tool calling. When enabled, the agent can execute multiple tools in parallel within a single turn. Not supported by all models., defaults to None
    :type enable_parallel_tool_calls: PermittedPromptAgentApiModelEnableParallelToolCalls, optional
    :param mcp_server_ids: A list of MCP server ids to be used by the agent, defaults to None
    :type mcp_server_ids: PermittedPromptAgentApiModelMcpServerIds, optional
    :param native_mcp_server_ids: A list of Native MCP server ids to be used by the agent, defaults to None
    :type native_mcp_server_ids: PermittedPromptAgentApiModelNativeMcpServerIds, optional
    :param knowledge_base: A list of knowledge bases to be used by the agent, defaults to None
    :type knowledge_base: PermittedPromptAgentApiModelKnowledgeBase, optional
    :param custom_llm: Definition for a custom LLM if LLM field is set to 'CUSTOM_LLM', defaults to None
    :type custom_llm: PermittedPromptAgentApiModelCustomLlm, optional
    :param ignore_default_personality: Whether to remove the default personality lines from the system prompt, defaults to None
    :type ignore_default_personality: PermittedPromptAgentApiModelIgnoreDefaultPersonality, optional
    :param rag: Configuration for RAG, defaults to None
    :type rag: PermittedPromptAgentApiModelRag, optional
    :param timezone: Timezone for displaying current time in system prompt. If set, the current time will be included in the system prompt using this timezone. Must be a valid timezone name (e.g., 'America/New_York', 'Europe/London', 'UTC'). Recommended for accurate time-aware responses; without this, the agent has no knowledge of the current date/time unless you provide it via dynamic variables or tools, which can lead to incorrect or hallucinated time references., defaults to None
    :type timezone: PermittedPromptAgentApiModelTimezone, optional
    :param backup_llm_config: Configuration for backup LLM cascading. Can be disabled, use system defaults, or specify custom order., defaults to None
    :type backup_llm_config: PermittedPromptAgentApiModelBackupLlmConfig, optional
    :param cascade_timeout_seconds: Time in seconds before cascading to backup LLM. Must be between 2 and 15 seconds., defaults to None
    :type cascade_timeout_seconds: PermittedPromptAgentApiModelCascadeTimeoutSeconds, optional
    :param tools: A list of tools that the agent can use over the course of the conversation, use tool_ids instead, defaults to None
    :type tools: PermittedPromptAgentApiModelTools, optional
    """

    prompt: Optional[PermittedPromptAgentApiModelPrompt] = Field(
        default=None, description="The prompt for the agent"
    )
    llm: Optional[PermittedPromptAgentApiModelLlm] = Field(
        default=None,
        description="The LLM to query with the prompt and the chat history. If using data residency, the LLM must be supported in the data residency environment",
    )
    reasoning_effort: Optional[PermittedPromptAgentApiModelReasoningEffort] = Field(
        default=None,
        description="Reasoning effort of the model. Only available for some models.",
    )
    service_tier: Optional[PermittedPromptAgentApiModelServiceTier] = Field(
        default=None,
        description="Service tier of the model, trading a per-token price premium for higher token throughput. Only available for some models.",
    )
    thinking_budget: Optional[PermittedPromptAgentApiModelThinkingBudget] = Field(
        default=None,
        description="Max number of tokens used for thinking. Use 0 to turn off if supported by the model.",
    )
    enable_reasoning_summary: Optional[
        PermittedPromptAgentApiModelEnableReasoningSummary
    ] = Field(
        default=None,
        description="Enable model reasoning summaries. When disabled, we do not request summaries from provider if possible for faster TTFB. Not ZRM compatible.",
    )
    temperature: Optional[PermittedPromptAgentApiModelTemperature] = Field(
        default=None,
        description="The temperature for the LLM. Defaults to 0. Set to null to omit the parameter from the LLM request entirely (useful for custom LLMs that reject the temperature field).",
    )
    max_tokens: Optional[PermittedPromptAgentApiModelMaxTokens] = Field(
        default=None,
        description="If greater than 0, maximum number of tokens the LLM can predict",
    )
    tool_ids: Optional[PermittedPromptAgentApiModelToolIds] = Field(
        default=None, description="A list of IDs of tools used by the agent"
    )
    tool_ids_strict: Optional[PermittedPromptAgentApiModelToolIdsStrict] = Field(
        default=None,
        description="Only applies as a conversation override, allowed whenever tool_ids may be overridden. When true, the overridden tool_ids is the full list of tools allowed in the conversation, including tools on workflow nodes. Ignored when set on the agent.",
    )
    built_in_tools: Optional[PermittedPromptAgentApiModelBuiltInTools] = Field(
        default=None, description="Built-in system tools to be used by the agent"
    )
    enable_parallel_tool_calls: Optional[
        PermittedPromptAgentApiModelEnableParallelToolCalls
    ] = Field(
        default=None,
        description="Enable parallel tool calling. When enabled, the agent can execute multiple tools in parallel within a single turn. Not supported by all models.",
    )
    mcp_server_ids: Optional[PermittedPromptAgentApiModelMcpServerIds] = Field(
        default=None, description="A list of MCP server ids to be used by the agent"
    )
    native_mcp_server_ids: Optional[PermittedPromptAgentApiModelNativeMcpServerIds] = (
        Field(
            default=None,
            description="A list of Native MCP server ids to be used by the agent",
        )
    )
    knowledge_base: Optional[PermittedPromptAgentApiModelKnowledgeBase] = Field(
        default=None, description="A list of knowledge bases to be used by the agent"
    )
    custom_llm: Optional[PermittedPromptAgentApiModelCustomLlm] = Field(
        default=None,
        description="Definition for a custom LLM if LLM field is set to 'CUSTOM_LLM'",
    )
    ignore_default_personality: Optional[
        PermittedPromptAgentApiModelIgnoreDefaultPersonality
    ] = Field(
        default=None,
        description="Whether to remove the default personality lines from the system prompt",
    )
    rag: Optional[PermittedPromptAgentApiModelRag] = Field(
        default=None, description="Configuration for RAG"
    )
    timezone: Optional[PermittedPromptAgentApiModelTimezone] = Field(
        default=None,
        description="Timezone for displaying current time in system prompt. If set, the current time will be included in the system prompt using this timezone. Must be a valid timezone name (e.g., 'America/New_York', 'Europe/London', 'UTC'). Recommended for accurate time-aware responses; without this, the agent has no knowledge of the current date/time unless you provide it via dynamic variables or tools, which can lead to incorrect or hallucinated time references.",
    )
    backup_llm_config: Optional[PermittedPromptAgentApiModelBackupLlmConfig] = Field(
        default=None,
        description="Configuration for backup LLM cascading. Can be disabled, use system defaults, or specify custom order.",
    )
    cascade_timeout_seconds: Optional[
        PermittedPromptAgentApiModelCascadeTimeoutSeconds
    ] = Field(
        default=None,
        description="Time in seconds before cascading to backup LLM. Must be between 2 and 15 seconds.",
    )
    tools: Optional[PermittedPromptAgentApiModelTools] = Field(
        default=None,
        description="A list of tools that the agent can use over the course of the conversation, use tool_ids instead",
    )
