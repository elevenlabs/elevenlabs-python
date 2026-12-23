from __future__ import annotations
import typing
from typing import List
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Union
from .utils.base_model import BaseModel

SessionResumedMessageType = typing.Union[typing.Literal["session_resumed"], typing.Any]


class SessionResumedLastCommittedTranscript(BaseModel):
    """SessionResumedLastCommittedTranscript

    :param segment_index: segment_index
    :type segment_index: int
    :param text: text
    :type text: str
    """

    segment_index: int
    text: str


SessionResumedConfigAudioFormat = typing.Union[
    typing.Literal[
        "pcm_8000",
        "pcm_16000",
        "pcm_22050",
        "pcm_24000",
        "pcm_44100",
        "pcm_48000",
        "ulaw_8000",
    ],
    typing.Any,
]

SessionResumedConfigTimestampsGranularity = typing.Union[
    typing.Literal["none", "word", "character"], typing.Any
]

SessionResumedConfigModelId = typing.Union[
    typing.Literal["scribe_v2_realtime", "scribe_v3_live"], typing.Any
]


class SessionResumedConfig(BaseModel):
    """SessionResumedConfig

    :param sample_rate: sample_rate
    :type sample_rate: int
    :param num_channels: num_channels, defaults to None
    :type num_channels: int, optional
    :param use_multi_channel: use_multi_channel, defaults to None
    :type use_multi_channel: bool, optional
    :param audio_format: audio_format
    :type audio_format: SessionResumedConfigAudioFormat
    :param language_code: language_code
    :type language_code: str
    :param secondary_languages: secondary_languages, defaults to None
    :type secondary_languages: List[str], optional
    :param timestamps_granularity: timestamps_granularity, defaults to None
    :type timestamps_granularity: SessionResumedConfigTimestampsGranularity, optional
    :param vad_commit_strategy: vad_commit_strategy, defaults to None
    :type vad_commit_strategy: bool, optional
    :param vad_silence_threshold_secs: vad_silence_threshold_secs, defaults to None
    :type vad_silence_threshold_secs: float, optional
    :param end_of_turn_threshold: end_of_turn_threshold, defaults to None
    :type end_of_turn_threshold: float, optional
    :param eager_end_of_turn_threshold: eager_end_of_turn_threshold, defaults to None
    :type eager_end_of_turn_threshold: float, optional
    :param end_of_turn_silence_ms: end_of_turn_silence_ms, defaults to None
    :type end_of_turn_silence_ms: int, optional
    :param vad_threshold: vad_threshold, defaults to None
    :type vad_threshold: float, optional
    :param min_speech_duration_ms: min_speech_duration_ms, defaults to None
    :type min_speech_duration_ms: int, optional
    :param min_silence_duration_ms: min_silence_duration_ms, defaults to None
    :type min_silence_duration_ms: int, optional
    :param max_tokens_to_recompute: max_tokens_to_recompute, defaults to None
    :type max_tokens_to_recompute: int, optional
    :param model_id: model_id, defaults to None
    :type model_id: SessionResumedConfigModelId, optional
    :param disable_logging: disable_logging, defaults to None
    :type disable_logging: bool, optional
    :param include_timestamps: include_timestamps, defaults to None
    :type include_timestamps: bool, optional
    :param include_language_detection: include_language_detection, defaults to None
    :type include_language_detection: bool, optional
    :param filter_background_audio: filter_background_audio, defaults to None
    :type filter_background_audio: bool, optional
    :param keyterms: keyterms, defaults to None
    :type keyterms: List[str], optional
    :param no_verbatim: no_verbatim, defaults to None
    :type no_verbatim: bool, optional
    :param entity_detection: entity_detection, defaults to None
    :type entity_detection: List[str], optional
    :param entity_redaction: entity_redaction, defaults to None
    :type entity_redaction: List[str], optional
    :param entity_redaction_mode: entity_redaction_mode, defaults to None
    :type entity_redaction_mode: str, optional
    :param keepalive_interval_ms: keepalive_interval_ms, defaults to None
    :type keepalive_interval_ms: int, optional
    """

    sample_rate: int
    num_channels: Optional[int] = Field(default=None)
    use_multi_channel: Optional[bool] = Field(default=None)
    audio_format: SessionResumedConfigAudioFormat
    language_code: Optional[str]
    secondary_languages: Optional[List[str]] = Field(default=None)
    timestamps_granularity: Optional[SessionResumedConfigTimestampsGranularity] = Field(
        default=None
    )
    vad_commit_strategy: Optional[bool] = Field(default=None)
    vad_silence_threshold_secs: Optional[float] = Field(default=None)
    end_of_turn_threshold: Optional[float] = Field(default=None)
    eager_end_of_turn_threshold: Optional[float] = Field(default=None)
    end_of_turn_silence_ms: Optional[int] = Field(default=None)
    vad_threshold: Optional[float] = Field(default=None)
    min_speech_duration_ms: Optional[int] = Field(default=None)
    min_silence_duration_ms: Optional[int] = Field(default=None)
    max_tokens_to_recompute: Optional[int] = Field(default=None)
    model_id: Optional[SessionResumedConfigModelId] = Field(default=None)
    disable_logging: Optional[bool] = Field(default=None)
    include_timestamps: Optional[bool] = Field(default=None)
    include_language_detection: Optional[bool] = Field(default=None)
    filter_background_audio: Optional[bool] = Field(default=None)
    keyterms: Optional[List[str]] = Field(default=None)
    no_verbatim: Optional[bool] = Field(default=None)
    entity_detection: Optional[List[str]] = Field(default=None)
    entity_redaction: Optional[List[str]] = Field(default=None)
    entity_redaction_mode: Optional[str] = Field(default=None)
    keepalive_interval_ms: Optional[int] = Field(default=None)


class SessionResumed(BaseModel):
    """A reconnect continues its session. The client resends its audio from audio_position_seconds, where the last commit it said it received ends (else the session's latest commit), and drops last_committed_transcript if it already has it.

    :param message_type: message_type, defaults to None
    :type message_type: SessionResumedMessageType, optional
    :param session_id: session_id
    :type session_id: str
    :param resume_token: resume_token
    :type resume_token: str
    :param audio_position_seconds: audio_position_seconds
    :type audio_position_seconds: float
    :param last_committed_transcript: last_committed_transcript
    :type last_committed_transcript: SessionResumedLastCommittedTranscript
    :param config: config
    :type config: SessionResumedConfig
    """

    message_type: Optional[SessionResumedMessageType] = Field(default=None)
    session_id: str
    resume_token: str
    audio_position_seconds: float
    last_committed_transcript: Optional[SessionResumedLastCommittedTranscript]
    config: SessionResumedConfig
