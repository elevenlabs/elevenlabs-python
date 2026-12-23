from __future__ import annotations
from typing import Union
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Annotated
from pydantic import TypeAdapter
from typing import Dict
from .utils.base_model import BaseModel
from .withheld import Withheld
from .permitted_privacy_config import PermittedPrivacyConfig
from .agent_trust_context import AgentTrustContext
from .evaluation_settings_output import EvaluationSettingsOutput
from .widget_config import WidgetConfig
from .analysis_property import AnalysisProperty
from .analysis_scope import AnalysisScope
from .agent_analysis_items_output import AgentAnalysisItemsOutput
from .conversation_initiation_client_data_config_output import (
    ConversationInitiationClientDataConfigOutput,
)
from .agent_workspace_overrides_output import AgentWorkspaceOverridesOutput
from .permitted_agent_testing_settings import PermittedAgentTestingSettings
from .guardrails_v_1_output import GuardrailsV1Output
from .auth_settings import AuthSettings
from .agent_call_limits import AgentCallLimits
from .agent_queueing_config import AgentQueueingConfig
from .analysis_llm import AnalysisLlm
from .topic_discovery_settings import TopicDiscoverySettings
from .sentiment_analysis_settings import SentimentAnalysisSettings
from .alerting_settings_response import AlertingSettingsResponse
from .safety_response_model import SafetyResponseModel

# Union type for PermittedAgentPlatformSettingsResponseModelEvaluation
# Pydantic will attempt to validate against each type in order
PermittedAgentPlatformSettingsResponseModelEvaluation = Union[
    EvaluationSettingsOutput, Withheld
]
# TypeAdapter for runtime validation of PermittedAgentPlatformSettingsResponseModelEvaluation
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

PermittedAgentPlatformSettingsResponseModelEvaluation_adapter: TypeAdapter[Any] = (
    TypeAdapter(PermittedAgentPlatformSettingsResponseModelEvaluation)
)


# Union type for PermittedAgentPlatformSettingsResponseModelWidget
# Pydantic will attempt to validate against each type in order
PermittedAgentPlatformSettingsResponseModelWidget = Union[WidgetConfig, Withheld]
# TypeAdapter for runtime validation of PermittedAgentPlatformSettingsResponseModelWidget
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

PermittedAgentPlatformSettingsResponseModelWidget_adapter: TypeAdapter[Any] = (
    TypeAdapter(PermittedAgentPlatformSettingsResponseModelWidget)
)


# Union type for PermittedAgentPlatformSettingsResponseModelDataCollection
# Pydantic will attempt to validate against each type in order
PermittedAgentPlatformSettingsResponseModelDataCollection = Union[
    Dict[str, AnalysisProperty], Withheld
]
# TypeAdapter for runtime validation of PermittedAgentPlatformSettingsResponseModelDataCollection
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

PermittedAgentPlatformSettingsResponseModelDataCollection_adapter: TypeAdapter[Any] = (
    TypeAdapter(PermittedAgentPlatformSettingsResponseModelDataCollection)
)


# Union type for PermittedAgentPlatformSettingsResponseModelDataCollectionScopes
# Pydantic will attempt to validate against each type in order
PermittedAgentPlatformSettingsResponseModelDataCollectionScopes = Union[
    Dict[str, AnalysisScope], Withheld
]
# TypeAdapter for runtime validation of PermittedAgentPlatformSettingsResponseModelDataCollectionScopes
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

PermittedAgentPlatformSettingsResponseModelDataCollectionScopes_adapter: TypeAdapter[
    Any
] = TypeAdapter(PermittedAgentPlatformSettingsResponseModelDataCollectionScopes)


# Union type for PermittedAgentPlatformSettingsResponseModelAnalysisItems
# Pydantic will attempt to validate against each type in order
PermittedAgentPlatformSettingsResponseModelAnalysisItems = Union[
    AgentAnalysisItemsOutput, Withheld
]
# TypeAdapter for runtime validation of PermittedAgentPlatformSettingsResponseModelAnalysisItems
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

PermittedAgentPlatformSettingsResponseModelAnalysisItems_adapter: TypeAdapter[Any] = (
    TypeAdapter(PermittedAgentPlatformSettingsResponseModelAnalysisItems)
)


# Union type for PermittedAgentPlatformSettingsResponseModelOverrides
# Pydantic will attempt to validate against each type in order
PermittedAgentPlatformSettingsResponseModelOverrides = Union[
    ConversationInitiationClientDataConfigOutput, Withheld
]
# TypeAdapter for runtime validation of PermittedAgentPlatformSettingsResponseModelOverrides
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

PermittedAgentPlatformSettingsResponseModelOverrides_adapter: TypeAdapter[Any] = (
    TypeAdapter(PermittedAgentPlatformSettingsResponseModelOverrides)
)


# Union type for PermittedAgentPlatformSettingsResponseModelWorkspaceOverrides
# Pydantic will attempt to validate against each type in order
PermittedAgentPlatformSettingsResponseModelWorkspaceOverrides = Union[
    AgentWorkspaceOverridesOutput, Withheld
]
# TypeAdapter for runtime validation of PermittedAgentPlatformSettingsResponseModelWorkspaceOverrides
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

PermittedAgentPlatformSettingsResponseModelWorkspaceOverrides_adapter: TypeAdapter[
    Any
] = TypeAdapter(PermittedAgentPlatformSettingsResponseModelWorkspaceOverrides)


# Union type for PermittedAgentPlatformSettingsResponseModelTesting
# Pydantic will attempt to validate against each type in order
PermittedAgentPlatformSettingsResponseModelTesting = Union[
    PermittedAgentTestingSettings, Withheld
]
# TypeAdapter for runtime validation of PermittedAgentPlatformSettingsResponseModelTesting
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

PermittedAgentPlatformSettingsResponseModelTesting_adapter: TypeAdapter[Any] = (
    TypeAdapter(PermittedAgentPlatformSettingsResponseModelTesting)
)


# Union type for PermittedAgentPlatformSettingsResponseModelGuardrails
# Pydantic will attempt to validate against each type in order
PermittedAgentPlatformSettingsResponseModelGuardrails = Union[
    GuardrailsV1Output, Withheld
]
# TypeAdapter for runtime validation of PermittedAgentPlatformSettingsResponseModelGuardrails
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

PermittedAgentPlatformSettingsResponseModelGuardrails_adapter: TypeAdapter[Any] = (
    TypeAdapter(PermittedAgentPlatformSettingsResponseModelGuardrails)
)


# Union type for PermittedAgentPlatformSettingsResponseModelSummaryLanguage
# Pydantic will attempt to validate against each type in order
PermittedAgentPlatformSettingsResponseModelSummaryLanguage = Union[str, Withheld]
# TypeAdapter for runtime validation of PermittedAgentPlatformSettingsResponseModelSummaryLanguage
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

PermittedAgentPlatformSettingsResponseModelSummaryLanguage_adapter: TypeAdapter[Any] = (
    TypeAdapter(PermittedAgentPlatformSettingsResponseModelSummaryLanguage)
)


# Union type for PermittedAgentPlatformSettingsResponseModelAuth
# Pydantic will attempt to validate against each type in order
PermittedAgentPlatformSettingsResponseModelAuth = Union[AuthSettings, Withheld]
# TypeAdapter for runtime validation of PermittedAgentPlatformSettingsResponseModelAuth
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

PermittedAgentPlatformSettingsResponseModelAuth_adapter: TypeAdapter[Any] = TypeAdapter(
    PermittedAgentPlatformSettingsResponseModelAuth
)


# Union type for PermittedAgentPlatformSettingsResponseModelCallLimits
# Pydantic will attempt to validate against each type in order
PermittedAgentPlatformSettingsResponseModelCallLimits = Union[AgentCallLimits, Withheld]
# TypeAdapter for runtime validation of PermittedAgentPlatformSettingsResponseModelCallLimits
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

PermittedAgentPlatformSettingsResponseModelCallLimits_adapter: TypeAdapter[Any] = (
    TypeAdapter(PermittedAgentPlatformSettingsResponseModelCallLimits)
)


# Union type for PermittedAgentPlatformSettingsResponseModelQueueingConfig
# Pydantic will attempt to validate against each type in order
PermittedAgentPlatformSettingsResponseModelQueueingConfig = Union[
    AgentQueueingConfig, Withheld
]
# TypeAdapter for runtime validation of PermittedAgentPlatformSettingsResponseModelQueueingConfig
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

PermittedAgentPlatformSettingsResponseModelQueueingConfig_adapter: TypeAdapter[Any] = (
    TypeAdapter(PermittedAgentPlatformSettingsResponseModelQueueingConfig)
)


# Union type for PermittedAgentPlatformSettingsResponseModelAnalysisLlm
# Pydantic will attempt to validate against each type in order
PermittedAgentPlatformSettingsResponseModelAnalysisLlm = Union[str, Withheld]
# TypeAdapter for runtime validation of PermittedAgentPlatformSettingsResponseModelAnalysisLlm
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

PermittedAgentPlatformSettingsResponseModelAnalysisLlm_adapter: TypeAdapter[Any] = (
    TypeAdapter(PermittedAgentPlatformSettingsResponseModelAnalysisLlm)
)


# Union type for PermittedAgentPlatformSettingsResponseModelTopicDiscovery
# Pydantic will attempt to validate against each type in order
PermittedAgentPlatformSettingsResponseModelTopicDiscovery = Union[
    TopicDiscoverySettings, Withheld
]
# TypeAdapter for runtime validation of PermittedAgentPlatformSettingsResponseModelTopicDiscovery
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

PermittedAgentPlatformSettingsResponseModelTopicDiscovery_adapter: TypeAdapter[Any] = (
    TypeAdapter(PermittedAgentPlatformSettingsResponseModelTopicDiscovery)
)


# Union type for PermittedAgentPlatformSettingsResponseModelSentimentAnalysis
# Pydantic will attempt to validate against each type in order
PermittedAgentPlatformSettingsResponseModelSentimentAnalysis = Union[
    SentimentAnalysisSettings, Withheld
]
# TypeAdapter for runtime validation of PermittedAgentPlatformSettingsResponseModelSentimentAnalysis
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

PermittedAgentPlatformSettingsResponseModelSentimentAnalysis_adapter: TypeAdapter[
    Any
] = TypeAdapter(PermittedAgentPlatformSettingsResponseModelSentimentAnalysis)


# Union type for PermittedAgentPlatformSettingsResponseModelAlerting
# Pydantic will attempt to validate against each type in order
PermittedAgentPlatformSettingsResponseModelAlerting = Union[
    AlertingSettingsResponse, Withheld
]
# TypeAdapter for runtime validation of PermittedAgentPlatformSettingsResponseModelAlerting
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

PermittedAgentPlatformSettingsResponseModelAlerting_adapter: TypeAdapter[Any] = (
    TypeAdapter(PermittedAgentPlatformSettingsResponseModelAlerting)
)


# Union type for PermittedAgentPlatformSettingsResponseModelSafety
# Pydantic will attempt to validate against each type in order
PermittedAgentPlatformSettingsResponseModelSafety = Union[SafetyResponseModel, Withheld]
# TypeAdapter for runtime validation of PermittedAgentPlatformSettingsResponseModelSafety
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

PermittedAgentPlatformSettingsResponseModelSafety_adapter: TypeAdapter[Any] = (
    TypeAdapter(PermittedAgentPlatformSettingsResponseModelSafety)
)


class PermittedAgentPlatformSettingsResponseModel(BaseModel):
    """PermittedAgentPlatformSettingsResponseModel

    :param evaluation: Settings for evaluation, defaults to None
    :type evaluation: PermittedAgentPlatformSettingsResponseModelEvaluation, optional
    :param widget: Configuration for the widget, defaults to None
    :type widget: PermittedAgentPlatformSettingsResponseModelWidget, optional
    :param data_collection: Data collection fields, keyed by ID. Each field is stored as an analysis item attached to the agent (see analysis_items)., defaults to None
    :type data_collection: PermittedAgentPlatformSettingsResponseModelDataCollection, optional
    :param data_collection_scopes: Scope per data collection item ID. Missing keys default to conversation scope., defaults to None
    :type data_collection_scopes: PermittedAgentPlatformSettingsResponseModelDataCollectionScopes, optional
    :param analysis_items: Analysis items (evaluation criteria and data collection fields) attached to the agent by reference. They are the source of truth for the agent's analysis. Writing evaluation.criteria or data_collection inline is still supported: a new entry creates an item, and changing an entry publishes a new version of its attached item, which every agent using that item picks up. To attach or detach an existing item, use the analysis item attachments endpoint. None means the agent has no attached items yet, and its inline fields are used as they are., defaults to None
    :type analysis_items: PermittedAgentPlatformSettingsResponseModelAnalysisItems, optional
    :param overrides: Additional overrides for the agent during conversation initiation, defaults to None
    :type overrides: PermittedAgentPlatformSettingsResponseModelOverrides, optional
    :param workspace_overrides: Workspace overrides for the agent, defaults to None
    :type workspace_overrides: PermittedAgentPlatformSettingsResponseModelWorkspaceOverrides, optional
    :param testing: Testing configuration for the agent, defaults to None
    :type testing: PermittedAgentPlatformSettingsResponseModelTesting, optional
    :param archived: Whether the agent is archived, defaults to None
    :type archived: bool, optional
    :param guardrails: Guardrails configuration for the agent, defaults to None
    :type guardrails: PermittedAgentPlatformSettingsResponseModelGuardrails, optional
    :param summary_language: Language for all conversation analysis outputs (summaries, titles, evaluation rationales, data collection rationales). If not set, the language will be inferred from the conversation. Must be one of the supported conversation languages., defaults to None
    :type summary_language: PermittedAgentPlatformSettingsResponseModelSummaryLanguage, optional
    :param auto_translate_transcript_to_app_language: When enabled, a conversation transcript is automatically translated to the viewer's application language when they open the transcript page. If not set or false, transcripts are shown in their original language unless the viewer manually selects a translation., defaults to None
    :type auto_translate_transcript_to_app_language: bool, optional
    :param auth: Settings for authentication, defaults to None
    :type auth: PermittedAgentPlatformSettingsResponseModelAuth, optional
    :param call_limits: Call limits for the agent, defaults to None
    :type call_limits: PermittedAgentPlatformSettingsResponseModelCallLimits, optional
    :param queueing_config: Concurrency wait-queue config for the agent, defaults to None
    :type queueing_config: PermittedAgentPlatformSettingsResponseModelQueueingConfig, optional
    :param ban: Stands in for a value the caller is not permitted to view., defaults to None
    :type ban: Withheld, optional
    :param privacy: privacy, defaults to None
    :type privacy: PermittedPrivacyConfig, optional
    :param trust_context: The trust context in which the agent operates. UNKNOWN: not yet classified (existing agents created before this feature). LOW: serves untrusted external participants (e.g. customer support, sales) — outputs should be vetted and tool access scoped. HIGH: serves the owner (e.g. personal assistant) — full tool access is appropriate., defaults to None
    :type trust_context: AgentTrustContext, optional
    :param analysis_llm: Default LLM model for post-call analysis (evaluation and data collection), defaults to None
    :type analysis_llm: PermittedAgentPlatformSettingsResponseModelAnalysisLlm, optional
    :param analysis_llm_billed: Stands in for a value the caller is not permitted to view., defaults to None
    :type analysis_llm_billed: Withheld, optional
    :param topic_discovery: Per-agent topic discovery configuration, defaults to None
    :type topic_discovery: PermittedAgentPlatformSettingsResponseModelTopicDiscovery, optional
    :param sentiment_analysis: Per-agent post-call sentiment analysis configuration, defaults to None
    :type sentiment_analysis: PermittedAgentPlatformSettingsResponseModelSentimentAnalysis, optional
    :param alerting: Agent-level alerting configuration overriding workspace settings., defaults to None
    :type alerting: PermittedAgentPlatformSettingsResponseModelAlerting, optional
    :param safety: safety, defaults to None
    :type safety: PermittedAgentPlatformSettingsResponseModelSafety, optional
    """

    evaluation: Optional[PermittedAgentPlatformSettingsResponseModelEvaluation] = Field(
        default=None, description="Settings for evaluation"
    )
    widget: Optional[PermittedAgentPlatformSettingsResponseModelWidget] = Field(
        default=None, description="Configuration for the widget"
    )
    data_collection: Optional[
        PermittedAgentPlatformSettingsResponseModelDataCollection
    ] = Field(
        default=None,
        description="Data collection fields, keyed by ID. Each field is stored as an analysis item attached to the agent (see analysis_items).",
    )
    data_collection_scopes: Optional[
        PermittedAgentPlatformSettingsResponseModelDataCollectionScopes
    ] = Field(
        default=None,
        description="Scope per data collection item ID. Missing keys default to conversation scope.",
    )
    analysis_items: Optional[
        PermittedAgentPlatformSettingsResponseModelAnalysisItems
    ] = Field(
        default=None,
        description="Analysis items (evaluation criteria and data collection fields) attached to the agent by reference. They are the source of truth for the agent's analysis. Writing evaluation.criteria or data_collection inline is still supported: a new entry creates an item, and changing an entry publishes a new version of its attached item, which every agent using that item picks up. To attach or detach an existing item, use the analysis item attachments endpoint. None means the agent has no attached items yet, and its inline fields are used as they are.",
    )
    overrides: Optional[PermittedAgentPlatformSettingsResponseModelOverrides] = Field(
        default=None,
        description="Additional overrides for the agent during conversation initiation",
    )
    workspace_overrides: Optional[
        PermittedAgentPlatformSettingsResponseModelWorkspaceOverrides
    ] = Field(default=None, description="Workspace overrides for the agent")
    testing: Optional[PermittedAgentPlatformSettingsResponseModelTesting] = Field(
        default=None, description="Testing configuration for the agent"
    )
    archived: Optional[bool] = Field(
        default=None, description="Whether the agent is archived"
    )
    guardrails: Optional[PermittedAgentPlatformSettingsResponseModelGuardrails] = Field(
        default=None, description="Guardrails configuration for the agent"
    )
    summary_language: Optional[
        PermittedAgentPlatformSettingsResponseModelSummaryLanguage
    ] = Field(
        default=None,
        description="Language for all conversation analysis outputs (summaries, titles, evaluation rationales, data collection rationales). If not set, the language will be inferred from the conversation. Must be one of the supported conversation languages.",
    )
    auto_translate_transcript_to_app_language: Optional[bool] = Field(
        default=None,
        description="When enabled, a conversation transcript is automatically translated to the viewer's application language when they open the transcript page. If not set or false, transcripts are shown in their original language unless the viewer manually selects a translation.",
    )
    auth: Optional[PermittedAgentPlatformSettingsResponseModelAuth] = Field(
        default=None, description="Settings for authentication"
    )
    call_limits: Optional[PermittedAgentPlatformSettingsResponseModelCallLimits] = (
        Field(default=None, description="Call limits for the agent")
    )
    queueing_config: Optional[
        PermittedAgentPlatformSettingsResponseModelQueueingConfig
    ] = Field(default=None, description="Concurrency wait-queue config for the agent")
    ban: Optional[Withheld] = Field(
        default=None,
        description="Stands in for a value the caller is not permitted to view.",
    )
    privacy: Optional[PermittedPrivacyConfig] = Field(default=None)
    trust_context: Optional[AgentTrustContext] = Field(
        default=None,
        description="The trust context in which the agent operates. UNKNOWN: not yet classified (existing agents created before this feature). LOW: serves untrusted external participants (e.g. customer support, sales) — outputs should be vetted and tool access scoped. HIGH: serves the owner (e.g. personal assistant) — full tool access is appropriate.",
    )
    analysis_llm: Optional[PermittedAgentPlatformSettingsResponseModelAnalysisLlm] = (
        Field(
            default=None,
            description="Default LLM model for post-call analysis (evaluation and data collection)",
        )
    )
    analysis_llm_billed: Optional[Withheld] = Field(
        default=None,
        description="Stands in for a value the caller is not permitted to view.",
    )
    topic_discovery: Optional[
        PermittedAgentPlatformSettingsResponseModelTopicDiscovery
    ] = Field(default=None, description="Per-agent topic discovery configuration")
    sentiment_analysis: Optional[
        PermittedAgentPlatformSettingsResponseModelSentimentAnalysis
    ] = Field(
        default=None, description="Per-agent post-call sentiment analysis configuration"
    )
    alerting: Optional[PermittedAgentPlatformSettingsResponseModelAlerting] = Field(
        default=None,
        description="Agent-level alerting configuration overriding workspace settings.",
    )
    safety: Optional[PermittedAgentPlatformSettingsResponseModelSafety] = Field(
        default=None
    )
