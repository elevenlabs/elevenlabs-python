from __future__ import annotations
from typing import List
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Union
from .utils.base_model import BaseModel
from .speech_engine_config import SpeechEngineConfig
from .asr_conversational_config import AsrConversationalConfig
from .tts_conversational_config_input import TtsConversationalConfigInput
from .base_turn_config import BaseTurnConfig
from .vad_config import VadConfig
from .conversation_config_input import ConversationConfigInput
from .privacy_config_input import PrivacyConfigInput
from .agent_call_limits import AgentCallLimits
from .speech_engine_auth_config import SpeechEngineAuthConfig
from .speech_engine_conversation_initiation_client_data_config import (
    SpeechEngineConversationInitiationClientDataConfig,
)


class UpdateSpeechEngineRequest(BaseModel):
    """UpdateSpeechEngineRequest

    :param name: name, defaults to None
    :type name: str, optional
    :param speech_engine: speech_engine, defaults to None
    :type speech_engine: SpeechEngineConfig, optional
    :param asr: asr, defaults to None
    :type asr: AsrConversationalConfig, optional
    :param tts: tts, defaults to None
    :type tts: TtsConversationalConfigInput, optional
    :param turn: turn, defaults to None
    :type turn: BaseTurnConfig, optional
    :param vad: vad, defaults to None
    :type vad: VadConfig, optional
    :param conversation: conversation, defaults to None
    :type conversation: ConversationConfigInput, optional
    :param privacy: privacy, defaults to None
    :type privacy: PrivacyConfigInput, optional
    :param call_limits: call_limits, defaults to None
    :type call_limits: AgentCallLimits, optional
    :param auth: Who may start a conversation with this speech engine, defaults to None
    :type auth: SpeechEngineAuthConfig, optional
    :param language: language, defaults to None
    :type language: str, optional
    :param cascade_timeout_seconds: Time in seconds to wait for the upstream speech engine endpoint to respond before the attempt is abandoned and retried. Must be between 2 and 15 seconds., defaults to None
    :type cascade_timeout_seconds: float, optional
    :param tags: tags, defaults to None
    :type tags: List[str], optional
    :param overrides: overrides, defaults to None
    :type overrides: SpeechEngineConversationInitiationClientDataConfig, optional
    """

    name: Optional[str] = Field(default=None)
    speech_engine: Optional[SpeechEngineConfig] = Field(default=None)
    asr: Optional[AsrConversationalConfig] = Field(default=None)
    tts: Optional[TtsConversationalConfigInput] = Field(default=None)
    turn: Optional[BaseTurnConfig] = Field(default=None)
    vad: Optional[VadConfig] = Field(default=None)
    conversation: Optional[ConversationConfigInput] = Field(default=None)
    privacy: Optional[PrivacyConfigInput] = Field(default=None)
    call_limits: Optional[AgentCallLimits] = Field(default=None)
    auth: Optional[SpeechEngineAuthConfig] = Field(
        default=None, description="Who may start a conversation with this speech engine"
    )
    language: Optional[str] = Field(default=None)
    cascade_timeout_seconds: Optional[float] = Field(
        default=None,
        description="Time in seconds to wait for the upstream speech engine endpoint to respond before the attempt is abandoned and retried. Must be between 2 and 15 seconds.",
    )
    tags: Optional[List[str]] = Field(default=None)
    overrides: Optional[SpeechEngineConversationInitiationClientDataConfig] = Field(
        default=None
    )
