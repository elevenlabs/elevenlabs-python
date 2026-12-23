from __future__ import annotations
from enum import Enum
import typing
from typing import List
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel


class ConversationInitiationClientDataConversationConfigOverrideAsr(BaseModel):
    """Configuration for conversational transcription

    :param keywords: Keywords to boost prediction probability for, defaults to None
    :type keywords: List[str], optional
    """

    keywords: Optional[List[str]] = Field(
        default=None, description="Keywords to boost prediction probability for"
    )


class ConversationInitiationClientDataConversationConfigOverrideTurnSoftTimeoutConfig(
    BaseModel
):
    """Configuration for soft timeout functionality. Provides immediate feedback during longer LLM responses.

    :param message: Message to show when the first soft timeout is reached while waiting for LLM response. Supports dynamic variables (e.g., {{system__time}}, {{custom_variable}})., defaults to None
    :type message: str, optional
    :param additional_soft_timeout_messages: Extra static filler messages for subsequent soft timeouts in the same LLM generation. The first timeout uses `message`. If fewer messages are configured than `max_soft_timeouts_per_generation`, the last configured message is repeated; otherwise a built-in filler is used., defaults to None
    :type additional_soft_timeout_messages: List[str], optional
    """

    message: Optional[str] = Field(
        default=None,
        description="Message to show when the first soft timeout is reached while waiting for LLM response. Supports dynamic variables (e.g., {{system__time}}, {{custom_variable}}).",
    )
    additional_soft_timeout_messages: Optional[List[str]] = Field(
        default=None,
        description="Extra static filler messages for subsequent soft timeouts in the same LLM generation. The first timeout uses `message`. If fewer messages are configured than `max_soft_timeouts_per_generation`, the last configured message is repeated; otherwise a built-in filler is used.",
    )


class ConversationInitiationClientDataConversationConfigOverrideTurn(BaseModel):
    """Configuration for turn detection

    :param soft_timeout_config: Configuration for soft timeout functionality. Provides immediate feedback during longer LLM responses., defaults to None
    :type soft_timeout_config: ConversationInitiationClientDataConversationConfigOverrideTurnSoftTimeoutConfig, optional
    :param noisy_environment_message: What the agent says when it detects a noisy environment., defaults to None
    :type noisy_environment_message: str, optional
    """

    soft_timeout_config: Optional[
        ConversationInitiationClientDataConversationConfigOverrideTurnSoftTimeoutConfig
    ] = Field(
        default=None,
        description="Configuration for soft timeout functionality. Provides immediate feedback during longer LLM responses.",
    )
    noisy_environment_message: Optional[str] = Field(
        default=None,
        description="What the agent says when it detects a noisy environment.",
    )


ConversationInitiationClientDataConversationConfigOverrideTtsModelId = typing.Union[
    typing.Literal[
        "eleven_turbo_v2",
        "eleven_turbo_v2_5",
        "eleven_flash_v2",
        "eleven_flash_v2_5",
        "eleven_multilingual_v2",
        "eleven_v3_conversational",
        "eleven_v4",
        "eleven_v4_turbo",
    ],
    typing.Any,
]

ConversationInitiationClientDataConversationConfigOverrideTtsSupportedVoicesItemModelFamily = typing.Union[
    typing.Literal[
        "turbo", "flash", "multilingual", "v3_conversational", "v4", "v4_turbo"
    ],
    typing.Any,
]


class ConversationInitiationClientDataConversationConfigOverrideTtsSupportedVoicesItemOptimizeStreamingLat(
    int, Enum
):
    """An enumeration representing different categories.

    :cvar _0: 0
    :vartype _0: int
    :cvar _1: 1
    :vartype _1: int
    :cvar _2: 2
    :vartype _2: int
    :cvar _3: 3
    :vartype _3: int
    :cvar _4: 4
    :vartype _4: int
    """

    _0 = 0
    _1 = 1
    _2 = 2
    _3 = 3
    _4 = 4

    @staticmethod
    def list():
        """Lists all enum values.

        :return: A list of all enum values.
        :rtype: list
        """
        return list(
            map(
                lambda x: x.value,
                ConversationInitiationClientDataConversationConfigOverrideTtsSupportedVoicesItemOptimizeStreamingLat._member_map_.values(),
            )
        )


class ConversationInitiationClientDataConversationConfigOverrideTtsSupportedVoicesItem(
    BaseModel
):
    """ConversationInitiationClientDataConversationConfigOverrideTtsSupportedVoicesItem

    :param label: label
    :type label: str
    :param voice_id: voice_id
    :type voice_id: str
    :param description: description, defaults to None
    :type description: str, optional
    :param language: language, defaults to None
    :type language: str, optional
    :param model_family: model_family, defaults to None
    :type model_family: ConversationInitiationClientDataConversationConfigOverrideTtsSupportedVoicesItemModelFamily, optional
    :param optimize_streaming_latency: optimize_streaming_latency, defaults to None
    :type optimize_streaming_latency: ConversationInitiationClientDataConversationConfigOverrideTtsSupportedVoicesItemOptimizeStreamingLat, optional
    :param stability: stability, defaults to None
    :type stability: float, optional
    :param speed: speed, defaults to None
    :type speed: float, optional
    :param similarity_boost: similarity_boost, defaults to None
    :type similarity_boost: float, optional
    :param clone_strength: clone_strength, defaults to None
    :type clone_strength: float, optional
    :param gain_db: gain_db, defaults to None
    :type gain_db: float, optional
    """

    label: str
    voice_id: str
    description: Optional[str] = Field(default=None)
    language: Optional[str] = Field(default=None)
    model_family: Optional[
        ConversationInitiationClientDataConversationConfigOverrideTtsSupportedVoicesItemModelFamily
    ] = Field(default=None)
    optimize_streaming_latency: Optional[
        ConversationInitiationClientDataConversationConfigOverrideTtsSupportedVoicesItemOptimizeStreamingLat
    ] = Field(default=None)
    stability: Optional[float] = Field(default=None)
    speed: Optional[float] = Field(default=None)
    similarity_boost: Optional[float] = Field(default=None)
    clone_strength: Optional[float] = Field(default=None)
    gain_db: Optional[float] = Field(default=None)


class ConversationInitiationClientDataConversationConfigOverrideTtsPronunciationDictionaryLocatorsItem(
    BaseModel
):
    """A locator for other documents to be able to reference a specific dictionary and it's version. This is a pydantic version of PronunciationDictionaryVersionLocatorDBModel. Required to ensure compat with the rest of the agent data models.

    :param pronunciation_dictionary_id: The ID of the pronunciation dictionary
    :type pronunciation_dictionary_id: str
    :param version_id: The ID of the version of the pronunciation dictionary
    :type version_id: str
    """

    pronunciation_dictionary_id: str = Field(
        description="The ID of the pronunciation dictionary"
    )
    version_id: str = Field(
        description="The ID of the version of the pronunciation dictionary"
    )


class ConversationInitiationClientDataConversationConfigOverrideTts(BaseModel):
    """Configuration for conversational text to speech

    :param model_id: The model to use for TTS, defaults to None
    :type model_id: ConversationInitiationClientDataConversationConfigOverrideTtsModelId, optional
    :param voice_id: The voice ID to use for TTS, defaults to None
    :type voice_id: str, optional
    :param supported_voices: Additional supported voices for the agent, defaults to None
    :type supported_voices: List[ConversationInitiationClientDataConversationConfigOverrideTtsSupportedVoicesItem], optional
    :param stability: The stability of generated speech, defaults to None
    :type stability: float, optional
    :param speed: The speed of generated speech, defaults to None
    :type speed: float, optional
    :param similarity_boost: The similarity boost for generated speech, defaults to None
    :type similarity_boost: float, optional
    :param clone_strength: The clone strength for generated speech, defaults to None
    :type clone_strength: float, optional
    :param gain_db: The gain in dB for generated speech, defaults to None
    :type gain_db: float, optional
    :param pronunciation_dictionary_locators: The pronunciation dictionary locators, defaults to None
    :type pronunciation_dictionary_locators: List[ConversationInitiationClientDataConversationConfigOverrideTtsPronunciationDictionaryLocatorsItem], optional
    """

    model_id: Optional[
        ConversationInitiationClientDataConversationConfigOverrideTtsModelId
    ] = Field(default=None, description="The model to use for TTS")
    voice_id: Optional[str] = Field(
        default=None, description="The voice ID to use for TTS"
    )
    supported_voices: Optional[
        List[
            ConversationInitiationClientDataConversationConfigOverrideTtsSupportedVoicesItem
        ]
    ] = Field(default=None, description="Additional supported voices for the agent")
    stability: Optional[float] = Field(
        default=None, description="The stability of generated speech"
    )
    speed: Optional[float] = Field(
        default=None, description="The speed of generated speech"
    )
    similarity_boost: Optional[float] = Field(
        default=None, description="The similarity boost for generated speech"
    )
    clone_strength: Optional[float] = Field(
        default=None, description="The clone strength for generated speech"
    )
    gain_db: Optional[float] = Field(
        default=None, description="The gain in dB for generated speech"
    )
    pronunciation_dictionary_locators: Optional[
        List[
            ConversationInitiationClientDataConversationConfigOverrideTtsPronunciationDictionaryLocatorsItem
        ]
    ] = Field(default=None, description="The pronunciation dictionary locators")


class ConversationInitiationClientDataConversationConfigOverrideConversation(BaseModel):
    """Configuration for conversational events

    :param text_only: If enabled audio will not be processed and only text will be used, use to avoid audio pricing., defaults to None
    :type text_only: bool, optional
    :param max_duration_seconds: The maximum duration of a conversation in seconds, defaults to None
    :type max_duration_seconds: int, optional
    """

    text_only: Optional[bool] = Field(
        default=None,
        description="If enabled audio will not be processed and only text will be used, use to avoid audio pricing.",
    )
    max_duration_seconds: Optional[int] = Field(
        default=None, description="The maximum duration of a conversation in seconds"
    )


ConversationInitiationClientDataConversationConfigOverrideAgentPromptLlm = typing.Union[
    typing.Literal[
        "gpt-4o-mini",
        "gpt-4o",
        "gpt-4",
        "gpt-4-turbo",
        "gpt-4.1",
        "gpt-4.1-mini",
        "gpt-4.1-nano",
        "gpt-5",
        "gpt-5.1",
        "gpt-5.2",
        "gpt-5.2-chat-latest",
        "gpt-5.4",
        "gpt-5.4-mini",
        "gpt-5.4-nano",
        "gpt-5.5",
        "gpt-5.6-sol",
        "gpt-5.6-terra",
        "gpt-5.6-luna",
        "gpt-6-astra",
        "gpt-6-sol",
        "gpt-6-luna",
        "gpt-6.1-sol",
        "gpt-6.1-terra",
        "gpt-6.2-astra",
        "gpt-6.3-astra",
        "gpt-6.2-sol",
        "gpt-5-mini",
        "gpt-5-nano",
        "gpt-3.5-turbo",
        "gemini-1.5-pro",
        "gemini-1.5-flash",
        "gemini-2.0-flash",
        "gemini-2.0-flash-lite",
        "gemini-2.5-flash-lite",
        "gemini-2.5-flash",
        "gemini-3-pro-preview",
        "gemini-3-flash-preview",
        "gemini-3.1-pro-preview",
        "gemini-3.1-flash-lite-preview",
        "gemini-3.1-flash-lite",
        "gemini-3.5-flash",
        "gemini-3.5-flash-lite",
        "gemini-3.6-flash",
        "gemini-3.7-flash",
        "gemini-3.8-flash",
        "gemini-4-argon",
        "gemini-4-hydrogen",
        "gemini-4-neon",
        "gemini-helium",
        "claude-sonnet-4-5",
        "claude-opus-4-6",
        "claude-opus-4-7",
        "claude-opus-4-8",
        "claude-opus-5",
        "claude-opus-5-5",
        "claude-sonnet-4-6",
        "claude-sonnet-5",
        "claude-sonnet-5-5",
        "claude-sonnet-4",
        "claude-haiku-4-5",
        "claude-haiku-5-5",
        "claude-3-7-sonnet",
        "claude-3-5-sonnet",
        "claude-3-5-sonnet-v1",
        "claude-3-haiku",
        "custom-llm",
        "qwen3-4b",
        "qwen3-30b-a3b",
        "qwen36-35b-a3b",
        "qwen35-397b-a17b",
        "gpt-oss-20b",
        "gpt-oss-120b",
        "glm-45-air-fp8",
        "glm-52",
        "deepseek-v41-flash",
        "deepseek-v41-flash-1214",
        "qwen4-35b-a3b",
        "nemotron-35-super-vl-nvfp4",
        "gemini-2.5-flash-preview-09-2025",
        "gemini-2.5-flash-lite-preview-09-2025",
        "gemini-2.5-flash-preview-05-20",
        "gemini-2.5-flash-preview-04-17",
        "gemini-2.5-flash-lite-preview-06-17",
        "gemini-2.0-flash-lite-001",
        "gemini-2.0-flash-001",
        "gemini-1.5-flash-002",
        "gemini-1.5-flash-001",
        "gemini-1.5-pro-002",
        "gemini-1.5-pro-001",
        "claude-sonnet-4@20250514",
        "claude-sonnet-4-5@20250929",
        "claude-haiku-4-5@20251001",
        "claude-3-7-sonnet@20250219",
        "claude-3-5-sonnet@20240620",
        "claude-3-5-sonnet-v2@20241022",
        "claude-3-haiku@20240307",
        "gpt-5-2025-08-07",
        "gpt-5.1-2025-11-13",
        "gpt-5.2-2025-12-11",
        "gpt-5.4-2026-03-05",
        "gpt-5.4-mini-2026-03-17",
        "gpt-5.4-nano-2026-03-17",
        "gpt-5.5-2026-04-23",
        "gpt-5-mini-2025-08-07",
        "gpt-5-nano-2025-08-07",
        "gpt-4.1-2025-04-14",
        "gpt-4.1-mini-2025-04-14",
        "gpt-4.1-nano-2025-04-14",
        "gpt-4o-mini-2024-07-18",
        "gpt-4o-2024-11-20",
        "gpt-4o-2024-08-06",
        "gpt-4o-2024-05-13",
        "gpt-4-0613",
        "gpt-4-0314",
        "gpt-4-turbo-2024-04-09",
        "gpt-3.5-turbo-0125",
        "gpt-3.5-turbo-1106",
        "watt-tool-8b",
        "watt-tool-70b",
    ],
    typing.Any,
]

ConversationInitiationClientDataConversationConfigOverrideAgentPromptReasoningEffort = (
    typing.Union[
        typing.Literal["none", "minimal", "low", "medium", "high", "xhigh", "max"],
        typing.Any,
    ]
)

ConversationInitiationClientDataConversationConfigOverrideAgentPromptKnowledgeBaseItemType = typing.Union[
    typing.Literal["file", "url", "text", "folder"], typing.Any
]

ConversationInitiationClientDataConversationConfigOverrideAgentPromptKnowledgeBaseItemUsageMode = typing.Union[
    typing.Literal["prompt", "auto"], typing.Any
]


class ConversationInitiationClientDataConversationConfigOverrideAgentPromptKnowledgeBaseItem(
    BaseModel
):
    """ConversationInitiationClientDataConversationConfigOverrideAgentPromptKnowledgeBaseItem

    :param type: The type of the knowledge base
    :type type: ConversationInitiationClientDataConversationConfigOverrideAgentPromptKnowledgeBaseItemType
    :param name: The name of the knowledge base
    :type name: str
    :param id: The ID of the knowledge base
    :type id: str
    :param usage_mode: The usage mode of the knowledge base, defaults to None
    :type usage_mode: ConversationInitiationClientDataConversationConfigOverrideAgentPromptKnowledgeBaseItemUsageMode, optional
    """

    type: ConversationInitiationClientDataConversationConfigOverrideAgentPromptKnowledgeBaseItemType = Field(
        description="The type of the knowledge base"
    )
    name: str = Field(description="The name of the knowledge base")
    id: str = Field(description="The ID of the knowledge base")
    usage_mode: Optional[
        ConversationInitiationClientDataConversationConfigOverrideAgentPromptKnowledgeBaseItemUsageMode
    ] = Field(default=None, description="The usage mode of the knowledge base")


class ConversationInitiationClientDataConversationConfigOverrideAgentPrompt(BaseModel):
    """The prompt for the agent

    :param prompt: The prompt for the agent, defaults to None
    :type prompt: str, optional
    :param llm: The LLM to query with the prompt and the chat history. If using data residency, the LLM must be supported in the data residency environment, defaults to None
    :type llm: ConversationInitiationClientDataConversationConfigOverrideAgentPromptLlm, optional
    :param reasoning_effort: Reasoning effort of the model. Only available for some models., defaults to None
    :type reasoning_effort: ConversationInitiationClientDataConversationConfigOverrideAgentPromptReasoningEffort, optional
    :param tool_ids: A list of IDs of tools used by the agent, defaults to None
    :type tool_ids: List[str], optional
    :param tool_ids_strict: Only applies as a conversation override, allowed whenever tool_ids may be overridden. When true, the overridden tool_ids is the full list of tools allowed in the conversation, including tools on workflow nodes. Ignored when set on the agent., defaults to None
    :type tool_ids_strict: bool, optional
    :param native_mcp_server_ids: A list of Native MCP server ids to be used by the agent, defaults to None
    :type native_mcp_server_ids: List[str], optional
    :param knowledge_base: A list of knowledge bases to be used by the agent, defaults to None
    :type knowledge_base: List[ConversationInitiationClientDataConversationConfigOverrideAgentPromptKnowledgeBaseItem], optional
    """

    prompt: Optional[str] = Field(default=None, description="The prompt for the agent")
    llm: Optional[
        ConversationInitiationClientDataConversationConfigOverrideAgentPromptLlm
    ] = Field(
        default=None,
        description="The LLM to query with the prompt and the chat history. If using data residency, the LLM must be supported in the data residency environment",
    )
    reasoning_effort: Optional[
        ConversationInitiationClientDataConversationConfigOverrideAgentPromptReasoningEffort
    ] = Field(
        default=None,
        description="Reasoning effort of the model. Only available for some models.",
    )
    tool_ids: Optional[List[str]] = Field(
        default=None, description="A list of IDs of tools used by the agent"
    )
    tool_ids_strict: Optional[bool] = Field(
        default=None,
        description="Only applies as a conversation override, allowed whenever tool_ids may be overridden. When true, the overridden tool_ids is the full list of tools allowed in the conversation, including tools on workflow nodes. Ignored when set on the agent.",
    )
    native_mcp_server_ids: Optional[List[str]] = Field(
        default=None,
        description="A list of Native MCP server ids to be used by the agent",
    )
    knowledge_base: Optional[
        List[
            ConversationInitiationClientDataConversationConfigOverrideAgentPromptKnowledgeBaseItem
        ]
    ] = Field(
        default=None, description="A list of knowledge bases to be used by the agent"
    )


class ConversationInitiationClientDataConversationConfigOverrideAgent(BaseModel):
    """Agent specific configuration

    :param first_message: If non-empty, the first message the agent will say. If empty, the agent waits for the user to start the discussion., defaults to None
    :type first_message: str, optional
    :param language: Language of the agent - used for ASR and TTS, defaults to None
    :type language: str, optional
    :param max_conversation_duration_message: If non-empty, the message the agent will send when max conversation duration is reached., defaults to None
    :type max_conversation_duration_message: str, optional
    :param prompt: The prompt for the agent, defaults to None
    :type prompt: ConversationInitiationClientDataConversationConfigOverrideAgentPrompt, optional
    """

    first_message: Optional[str] = Field(
        default=None,
        description="If non-empty, the first message the agent will say. If empty, the agent waits for the user to start the discussion.",
    )
    language: Optional[str] = Field(
        default=None, description="Language of the agent - used for ASR and TTS"
    )
    max_conversation_duration_message: Optional[str] = Field(
        default=None,
        description="If non-empty, the message the agent will send when max conversation duration is reached.",
    )
    prompt: Optional[
        ConversationInitiationClientDataConversationConfigOverrideAgentPrompt
    ] = Field(default=None, description="The prompt for the agent")


class ConversationInitiationClientDataConversationConfigOverride(BaseModel):
    """ConversationInitiationClientDataConversationConfigOverride

    :param asr: Configuration for conversational transcription, defaults to None
    :type asr: ConversationInitiationClientDataConversationConfigOverrideAsr, optional
    :param turn: Configuration for turn detection, defaults to None
    :type turn: ConversationInitiationClientDataConversationConfigOverrideTurn, optional
    :param tts: Configuration for conversational text to speech, defaults to None
    :type tts: ConversationInitiationClientDataConversationConfigOverrideTts, optional
    :param conversation: Configuration for conversational events, defaults to None
    :type conversation: ConversationInitiationClientDataConversationConfigOverrideConversation, optional
    :param agent: Agent specific configuration, defaults to None
    :type agent: ConversationInitiationClientDataConversationConfigOverrideAgent, optional
    """

    asr: Optional[ConversationInitiationClientDataConversationConfigOverrideAsr] = (
        Field(
            default=None, description="Configuration for conversational transcription"
        )
    )
    turn: Optional[ConversationInitiationClientDataConversationConfigOverrideTurn] = (
        Field(default=None, description="Configuration for turn detection")
    )
    tts: Optional[ConversationInitiationClientDataConversationConfigOverrideTts] = (
        Field(
            default=None, description="Configuration for conversational text to speech"
        )
    )
    conversation: Optional[
        ConversationInitiationClientDataConversationConfigOverrideConversation
    ] = Field(default=None, description="Configuration for conversational events")
    agent: Optional[ConversationInitiationClientDataConversationConfigOverrideAgent] = (
        Field(default=None, description="Agent specific configuration")
    )


ConversationInitiationClientDataSourceInfoSource = typing.Union[
    typing.Literal[
        "unknown",
        "android_sdk",
        "node_js_sdk",
        "react_native_sdk",
        "react_sdk",
        "js_sdk",
        "python_sdk",
        "dotnet_sdk",
        "go_sdk",
        "java_sdk",
        "php_sdk",
        "ruby_sdk",
        "rust_sdk",
        "widget",
        "sip_trunk",
        "twilio",
        "exotel",
        "genesys",
        "avaya",
        "audiocodes",
        "swift_sdk",
        "whatsapp",
        "twilio_sms",
        "flutter_sdk",
        "unity_sdk",
        "zendesk_integration",
        "slack_integration",
        "telegram_integration",
        "intercom_integration",
        "freshdesk_integration",
        "plain_integration",
        "salesforce_integration",
        "template_preview",
        "genesys_bot_connector",
        "subagent_tool",
        "agent_messages_api",
        "websocket_api",
    ],
    typing.Any,
]


class ConversationInitiationClientDataSourceInfo(BaseModel):
    """Information about the source of conversation initiation

    :param source: Source of the conversation initiation, defaults to None
    :type source: ConversationInitiationClientDataSourceInfoSource, optional
    :param version: The SDK version number, defaults to None
    :type version: str, optional
    """

    source: Optional[ConversationInitiationClientDataSourceInfoSource] = Field(
        default=None, description="Source of the conversation initiation"
    )
    version: Optional[str] = Field(default=None, description="The SDK version number")


ConversationInitiationClientDataType = typing.Union[
    typing.Literal["conversation_initiation_client_data"], typing.Any
]


class ConversationInitiationClientData(BaseModel):
    """ConversationInitiationClientData

    :param conversation_config_override: conversation_config_override, defaults to None
    :type conversation_config_override: ConversationInitiationClientDataConversationConfigOverride, optional
    :param custom_llm_extra_body: custom_llm_extra_body, defaults to None
    :type custom_llm_extra_body: dict, optional
    :param user_id: ID of the end user participating in this conversation (for agent owner's user identification), defaults to None
    :type user_id: str, optional
    :param source_info: Information about the source of conversation initiation, defaults to None
    :type source_info: ConversationInitiationClientDataSourceInfo, optional
    :param branch_id: ID of the agent branch to use for this conversation, defaults to None
    :type branch_id: str, optional
    :param environment: Environment to use for resolving environment variables, defaults to None
    :type environment: str, optional
    :param starting_workflow_node_id: If set, start the workflow at this node id instead of the default entry, defaults to None
    :type starting_workflow_node_id: str, optional
    :param procedure_ids: If set, only these procedures are available to the starting agent. Each ID must be attached to that agent; unknown IDs fail conversation start. An empty list disables all of that agent's procedures. Not applied after an agent transfer. Requires enable_procedure_ids_from_client., defaults to None
    :type procedure_ids: List[str], optional
    :param start_procedure_ids: If set, these free-form procedures start when the conversation starts. Accepts at most five IDs. Each ID must be available after procedure_ids is applied. Unknown IDs and structured procedures fail conversation start. Requires enable_procedure_ids_from_client., defaults to None
    :type start_procedure_ids: List[str], optional
    :param dynamic_variables: dynamic_variables, defaults to None
    :type dynamic_variables: dict, optional
    :param type: type, defaults to None
    :type type: ConversationInitiationClientDataType, optional
    """

    conversation_config_override: Optional[
        ConversationInitiationClientDataConversationConfigOverride
    ] = Field(default=None)
    custom_llm_extra_body: Optional[dict] = Field(default=None)
    user_id: Optional[str] = Field(
        default=None,
        description="ID of the end user participating in this conversation (for agent owner's user identification)",
    )
    source_info: Optional[ConversationInitiationClientDataSourceInfo] = Field(
        default=None,
        description="Information about the source of conversation initiation",
    )
    branch_id: Optional[str] = Field(
        default=None, description="ID of the agent branch to use for this conversation"
    )
    environment: Optional[str] = Field(
        default=None,
        description="Environment to use for resolving environment variables",
    )
    starting_workflow_node_id: Optional[str] = Field(
        default=None,
        description="If set, start the workflow at this node id instead of the default entry",
    )
    procedure_ids: Optional[List[str]] = Field(
        default=None,
        description="If set, only these procedures are available to the starting agent. Each ID must be attached to that agent; unknown IDs fail conversation start. An empty list disables all of that agent's procedures. Not applied after an agent transfer. Requires enable_procedure_ids_from_client.",
    )
    start_procedure_ids: Optional[List[str]] = Field(
        default=None,
        description="If set, these free-form procedures start when the conversation starts. Accepts at most five IDs. Each ID must be available after procedure_ids is applied. Unknown IDs and structured procedures fail conversation start. Requires enable_procedure_ids_from_client.",
    )
    dynamic_variables: Optional[dict] = Field(default=None)
    type: Optional[ConversationInitiationClientDataType] = Field(default=None)
