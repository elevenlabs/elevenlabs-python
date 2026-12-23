from __future__ import annotations
from typing import List
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Union
from .utils.base_model import BaseModel
from .llm import Llm
from .llm_reasoning_effort import LlmReasoningEffort
from .reception_turn_eagerness import ReceptionTurnEagerness
from .first_message_mode import FirstMessageMode
from .agent_rule import AgentRule
from .reception_transfer_rule import ReceptionTransferRule
from .reception_procedure import ReceptionProcedure


class ReceptionCustomerFacingConfigOutput(BaseModel):
    """ReceptionCustomerFacingConfigOutput

    :param additional_instructions: additional_instructions, defaults to None
    :type additional_instructions: str, optional
    :param tone_traits: Personality traits for the receptionist, e.g. `['professional', 'concise']`., defaults to None
    :type tone_traits: List[str], optional
    :param details_to_collect: Details the agent should always try to collect from callers (presets + custom labels, e.g. ['full name', 'phone number'])., defaults to None
    :type details_to_collect: List[str], optional
    :param llm: Model the receptionist runs on. Null uses the default., defaults to None
    :type llm: Llm, optional
    :param reasoning_effort: Reasoning effort for the receptionist's model, up to `medium` and only among the efforts the model supports. Null uses the model's default., defaults to None
    :type reasoning_effort: LlmReasoningEffort, optional
    :param disable_rag: When true, the whole knowledge base is given to the receptionist up front instead of searched on each turn. Faster, but only for small knowledge bases; larger ones are still searched., defaults to None
    :type disable_rag: bool, optional
    :param background_voice_detection: Filter out far-field human speech before transcription., defaults to None
    :type background_voice_detection: bool, optional
    :param turn_eagerness: How quickly the receptionist decides the caller has finished speaking., defaults to None
    :type turn_eagerness: ReceptionTurnEagerness, optional
    :param voice_id: ElevenLabs voice ID, defaults to None
    :type voice_id: str, optional
    :param language: language, defaults to None
    :type language: str, optional
    :param additional_languages: Additional language codes the agent can communicate in, defaults to None
    :type additional_languages: List[str], optional
    :param first_message: The first message the agent says when starting a conversation, defaults to None
    :type first_message: str, optional
    :param first_message_mode: How the receptionist's greeting plays., defaults to None
    :type first_message_mode: FirstMessageMode, optional
    :param enable_end_call_tool: Allow the end_call system tool during conversations., defaults to None
    :type enable_end_call_tool: bool, optional
    :param enable_skip_turn_tool: Allow the skip_turn system tool during conversations., defaults to None
    :type enable_skip_turn_tool: bool, optional
    :param enable_play_keypad_touch_tone_tool: Allow the play_keypad_touch_tone (DTMF) system tool during conversations. When enabled, the receptionist can play touch-tone digits on a live call to navigate automated phone menus or answer carrier prompts such as a 'press 1 to accept' call-screening step., defaults to None
    :type enable_play_keypad_touch_tone_tool: bool, optional
    :param agent_rules: Behavioral rules this agent must follow., defaults to None
    :type agent_rules: List[AgentRule], optional
    :param transfer_rules: Phone numbers this agent can transfer calls to., defaults to None
    :type transfer_rules: List[ReceptionTransferRule], optional
    :param hide_caller_number_on_transfers: Show the business's own number, rather than the caller's, as the caller ID on transferred calls., defaults to None
    :type hide_caller_number_on_transfers: bool, optional
    :param record_after_transfers: Legacy per-receptionist switch for recording after a transfer, superseded by the workspace's agent-info record_after_transfers. Only read to seed that setting for agent info saved before it existed; changing it here has no effect., defaults to None
    :type record_after_transfers: bool, optional
    :param procedures: Standard operating procedures (SOPs) this agent can run on calls., defaults to None
    :type procedures: List[ReceptionProcedure], optional
    :param enable_secure_mode: When enabled, the receptionist may only look up or modify appointments and client records tied to the caller's verified phone number., defaults to None
    :type enable_secure_mode: bool, optional
    :param enable_spam_protection: When enabled, inbound calls to US numbers are screened before the receptionist answers: calls whose caller ID failed carrier (STIR/SHAKEN) verification are rejected, and unknown callers whose caller ID the carrier could not vouch for must press a key to be connected. Forwarded calls often fail verification, so a failed forwarded call is challenged instead of rejected., defaults to None
    :type enable_spam_protection: bool, optional
    """

    additional_instructions: Optional[str] = Field(default=None)
    tone_traits: Optional[List[str]] = Field(
        default=None,
        description="Personality traits for the receptionist, e.g. `['professional', 'concise']`.",
    )
    details_to_collect: Optional[List[str]] = Field(
        default=None,
        description="Details the agent should always try to collect from callers (presets + custom labels, e.g. ['full name', 'phone number']).",
    )
    llm: Optional[Llm] = Field(
        default=None,
        description="Model the receptionist runs on. Null uses the default.",
    )
    reasoning_effort: Optional[LlmReasoningEffort] = Field(
        default=None,
        description="Reasoning effort for the receptionist's model, up to `medium` and only among the efforts the model supports. Null uses the model's default.",
    )
    disable_rag: Optional[bool] = Field(
        default=None,
        description="When true, the whole knowledge base is given to the receptionist up front instead of searched on each turn. Faster, but only for small knowledge bases; larger ones are still searched.",
    )
    background_voice_detection: Optional[bool] = Field(
        default=None,
        description="Filter out far-field human speech before transcription.",
    )
    turn_eagerness: Optional[ReceptionTurnEagerness] = Field(
        default=None,
        description="How quickly the receptionist decides the caller has finished speaking.",
    )
    voice_id: Optional[str] = Field(default=None, description="ElevenLabs voice ID")
    language: Optional[str] = Field(default=None)
    additional_languages: Optional[List[str]] = Field(
        default=None,
        description="Additional language codes the agent can communicate in",
    )
    first_message: Optional[str] = Field(
        default=None,
        description="The first message the agent says when starting a conversation",
    )
    first_message_mode: Optional[FirstMessageMode] = Field(
        default=None, description="How the receptionist's greeting plays."
    )
    enable_end_call_tool: Optional[bool] = Field(
        default=None, description="Allow the end_call system tool during conversations."
    )
    enable_skip_turn_tool: Optional[bool] = Field(
        default=None,
        description="Allow the skip_turn system tool during conversations.",
    )
    enable_play_keypad_touch_tone_tool: Optional[bool] = Field(
        default=None,
        description="Allow the play_keypad_touch_tone (DTMF) system tool during conversations. When enabled, the receptionist can play touch-tone digits on a live call to navigate automated phone menus or answer carrier prompts such as a 'press 1 to accept' call-screening step.",
    )
    agent_rules: Optional[List[AgentRule]] = Field(
        default=None, description="Behavioral rules this agent must follow."
    )
    transfer_rules: Optional[List[ReceptionTransferRule]] = Field(
        default=None, description="Phone numbers this agent can transfer calls to."
    )
    hide_caller_number_on_transfers: Optional[bool] = Field(
        default=None,
        description="Show the business's own number, rather than the caller's, as the caller ID on transferred calls.",
    )
    record_after_transfers: Optional[bool] = Field(
        default=None,
        description="Legacy per-receptionist switch for recording after a transfer, superseded by the workspace's agent-info record_after_transfers. Only read to seed that setting for agent info saved before it existed; changing it here has no effect.",
    )
    procedures: Optional[List[ReceptionProcedure]] = Field(
        default=None,
        description="Standard operating procedures (SOPs) this agent can run on calls.",
    )
    enable_secure_mode: Optional[bool] = Field(
        default=None,
        description="When enabled, the receptionist may only look up or modify appointments and client records tied to the caller's verified phone number.",
    )
    enable_spam_protection: Optional[bool] = Field(
        default=None,
        description="When enabled, inbound calls to US numbers are screened before the receptionist answers: calls whose caller ID failed carrier (STIR/SHAKEN) verification are rejected, and unknown callers whose caller ID the carrier could not vouch for must press a key to be connected. Forwarded calls often fail verification, so a failed forwarded call is challenged instead of rejected.",
    )
