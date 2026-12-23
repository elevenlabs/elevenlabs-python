from __future__ import annotations
from typing import List
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Union
from .utils.base_model import BaseModel
from .turn_eagerness import TurnEagerness
from .spelling_patience import SpellingPatience
from .turn_model import TurnModel
from .soft_timeout_config import SoftTimeoutConfig


class TurnConfig(BaseModel):
    """TurnConfig

    :param turn_timeout: Maximum wait time for the user's reply before re-engaging the user, defaults to None
    :type turn_timeout: float, optional
    :param initial_wait_time: How long the agent will wait for the user to start the conversation if the first message is empty. If not set, uses the regular turn_timeout., defaults to None
    :type initial_wait_time: float, optional
    :param silence_end_call_timeout: Maximum wait time since the user last spoke before terminating the call, defaults to None
    :type silence_end_call_timeout: float, optional
    :param turn_eagerness: Agent's eagerness to respond. Higher values make agent wait for higher turn probability., defaults to None
    :type turn_eagerness: TurnEagerness, optional
    :param spelling_patience: Controls if the agent should be more patient when user is spelling numbers and named entities., defaults to None
    :type spelling_patience: SpellingPatience, optional
    :param speculative_turn: When enabled, starts generating LLM responses during silence before full turn confidence is reached, reducing perceived latency. May increase LLM costs., defaults to None
    :type speculative_turn: bool, optional
    :param retranscribe_on_turn_timeout: When enabled, if VAD detects no speech, attempts to re-transcribe accumulated audio at turn timeout. Disables silence discount billing while enabled for the active agent or workflow node., defaults to None
    :type retranscribe_on_turn_timeout: bool, optional
    :param turn_model: Version of the turn detection model to use., defaults to None
    :type turn_model: TurnModel, optional
    :param interruption_ignore_terms: Words or phrases a listener can say while the agent keeps speaking. A short utterance matches when it consists entirely of listed terms, including repetitions or combinations. Matching is case-insensitive. For example, listing "okay" and "got it" matches "Okay, got it.", defaults to None
    :type interruption_ignore_terms: List[str], optional
    :param interruption_ignore_term_languages: Language codes for which preset ignore-term categories have been activated. Stored explicitly so display is not inferred from term overlap., defaults to None
    :type interruption_ignore_term_languages: List[str], optional
    :param merge_with_default_ignore_terms: When enabled, the curated default terms for interruption_ignore_term_languages are used in addition to interruption_ignore_terms., defaults to None
    :type merge_with_default_ignore_terms: bool, optional
    :param transcribe_on_disabled_interruptions: When interruptions are disabled, still transcribe what the user says so it can carry into the next turn. When off, user speech during a non-interruptible turn is ignored and won't trigger a turn., defaults to None
    :type transcribe_on_disabled_interruptions: bool, optional
    :param soft_timeout_config: Configuration for soft timeout functionality during LLM response generation., defaults to None
    :type soft_timeout_config: SoftTimeoutConfig, optional
    :param noisy_environment_detection: When enabled, the agent politely suggests the user move somewhere quieter when it hears other voices in the background. This improves transcription and turn-taking accuracy., defaults to None
    :type noisy_environment_detection: bool, optional
    :param noisy_environment_message: What the agent says when it detects a noisy environment., defaults to None
    :type noisy_environment_message: str, optional
    """

    turn_timeout: Optional[float] = Field(
        default=None,
        description="Maximum wait time for the user's reply before re-engaging the user",
    )
    initial_wait_time: Optional[float] = Field(
        default=None,
        description="How long the agent will wait for the user to start the conversation if the first message is empty. If not set, uses the regular turn_timeout.",
    )
    silence_end_call_timeout: Optional[float] = Field(
        default=None,
        description="Maximum wait time since the user last spoke before terminating the call",
    )
    turn_eagerness: Optional[TurnEagerness] = Field(
        default=None,
        description="Agent's eagerness to respond. Higher values make agent wait for higher turn probability.",
    )
    spelling_patience: Optional[SpellingPatience] = Field(
        default=None,
        description="Controls if the agent should be more patient when user is spelling numbers and named entities.",
    )
    speculative_turn: Optional[bool] = Field(
        default=None,
        description="When enabled, starts generating LLM responses during silence before full turn confidence is reached, reducing perceived latency. May increase LLM costs.",
    )
    retranscribe_on_turn_timeout: Optional[bool] = Field(
        default=None,
        description="When enabled, if VAD detects no speech, attempts to re-transcribe accumulated audio at turn timeout. Disables silence discount billing while enabled for the active agent or workflow node.",
    )
    turn_model: Optional[TurnModel] = Field(
        default=None, description="Version of the turn detection model to use."
    )
    interruption_ignore_terms: Optional[List[str]] = Field(
        default=None,
        description='Words or phrases a listener can say while the agent keeps speaking. A short utterance matches when it consists entirely of listed terms, including repetitions or combinations. Matching is case-insensitive. For example, listing "okay" and "got it" matches "Okay, got it."',
    )
    interruption_ignore_term_languages: Optional[List[str]] = Field(
        default=None,
        description="Language codes for which preset ignore-term categories have been activated. Stored explicitly so display is not inferred from term overlap.",
    )
    merge_with_default_ignore_terms: Optional[bool] = Field(
        default=None,
        description="When enabled, the curated default terms for interruption_ignore_term_languages are used in addition to interruption_ignore_terms.",
    )
    transcribe_on_disabled_interruptions: Optional[bool] = Field(
        default=None,
        description="When interruptions are disabled, still transcribe what the user says so it can carry into the next turn. When off, user speech during a non-interruptible turn is ignored and won't trigger a turn.",
    )
    soft_timeout_config: Optional[SoftTimeoutConfig] = Field(
        default=None,
        description="Configuration for soft timeout functionality during LLM response generation.",
    )
    noisy_environment_detection: Optional[bool] = Field(
        default=None,
        description="When enabled, the agent politely suggests the user move somewhere quieter when it hears other voices in the background. This improves transcription and turn-taking accuracy.",
    )
    noisy_environment_message: Optional[str] = Field(
        default=None,
        description="What the agent says when it detects a noisy environment.",
    )
