from __future__ import annotations
import typing
from typing import List
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Union
from .utils.base_model import BaseModel

SessionStartedMessageType = typing.Union[typing.Literal["session_started"], typing.Any]

SessionStartedConfigAudioFormat = typing.Union[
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

SessionStartedConfigTimestampsGranularity = typing.Union[
    typing.Literal["none", "word", "character"], typing.Any
]

SessionStartedConfigModelId = typing.Union[
    typing.Literal["scribe_v2_realtime", "scribe_v3_live"], typing.Any
]


class SessionStartedConfig(BaseModel):
    """SessionStartedConfig

    :param sample_rate: sample_rate
    :type sample_rate: int
    :param num_channels: num_channels, defaults to None
    :type num_channels: int, optional
    :param use_multi_channel: use_multi_channel, defaults to None
    :type use_multi_channel: bool, optional
    :param audio_format: audio_format
    :type audio_format: SessionStartedConfigAudioFormat
    :param language_code: language_code
    :type language_code: str
    :param secondary_languages: secondary_languages, defaults to None
    :type secondary_languages: List[str], optional
    :param timestamps_granularity: timestamps_granularity, defaults to None
    :type timestamps_granularity: SessionStartedConfigTimestampsGranularity, optional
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
    :type model_id: SessionStartedConfigModelId, optional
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
    audio_format: SessionStartedConfigAudioFormat
    language_code: Optional[str]
    secondary_languages: Optional[List[str]] = Field(default=None)
    timestamps_granularity: Optional[SessionStartedConfigTimestampsGranularity] = Field(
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
    model_id: Optional[SessionStartedConfigModelId] = Field(default=None)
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


class SessionStarted(BaseModel):
    """SessionStarted

    :param message_type: message_type, defaults to None
    :type message_type: SessionStartedMessageType, optional
    :param session_id: session_id
    :type session_id: str
    :param config: config
    :type config: SessionStartedConfig
    :param resume_token: Present when the session is resumable. Send the latest token in the xi-resume-token header to resume after a dropped connection., defaults to None
    :type resume_token: str, optional
    """

    message_type: Optional[SessionStartedMessageType] = Field(default=None)
    session_id: str
    config: SessionStartedConfig
    resume_token: Optional[str] = Field(
        default=None,
        description="Present when the session is resumable. Send the latest token in the xi-resume-token header to resume after a dropped connection.",
    )
