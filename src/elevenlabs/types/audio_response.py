from __future__ import annotations
import typing
from typing import List
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel


class AudioResponseAudioEventAlignment(BaseModel):
    """Character-level timing data for the audio chunk, useful for synchronized text display or lip-syncing.

    :param chars: chars
    :type chars: List[str]
    :param char_start_times_ms: char_start_times_ms
    :type char_start_times_ms: List[int]
    :param char_durations_ms: char_durations_ms
    :type char_durations_ms: List[int]
    """

    chars: List[str]
    char_start_times_ms: List[int]
    char_durations_ms: List[int]


class AudioResponseAudioEvent(BaseModel):
    """AudioResponseAudioEvent

    :param audio_base_64: audio_base_64
    :type audio_base_64: str
    :param event_id: event_id
    :type event_id: int
    :param alignment: Character-level timing data for the audio chunk, useful for synchronized text display or lip-syncing., defaults to None
    :type alignment: AudioResponseAudioEventAlignment, optional
    :param is_final: Whether this is the last audio chunk of the current agent response., defaults to None
    :type is_final: bool, optional
    """

    audio_base_64: str
    event_id: int
    alignment: Optional[AudioResponseAudioEventAlignment] = Field(
        default=None,
        description="Character-level timing data for the audio chunk, useful for synchronized text display or lip-syncing.",
    )
    is_final: Optional[bool] = Field(
        default=None,
        description="Whether this is the last audio chunk of the current agent response.",
    )


AudioResponseType = typing.Union[typing.Literal["audio"], typing.Any]


class AudioResponse(BaseModel):
    """AudioResponse

    :param audio_event: audio_event
    :type audio_event: AudioResponseAudioEvent
    :param type: type, defaults to None
    :type type: AudioResponseType, optional
    """

    audio_event: AudioResponseAudioEvent
    type: Optional[AudioResponseType] = Field(default=None)
