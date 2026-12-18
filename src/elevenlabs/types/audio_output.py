from __future__ import annotations
from typing import List
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel


class AudioOutputNormalizedAlignment(BaseModel):
    """AudioOutputNormalizedAlignment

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


class AudioOutputAlignment(BaseModel):
    """AudioOutputAlignment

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


class AudioOutput(BaseModel):
    """AudioOutput

    :param audio: audio
    :type audio: str
    :param is_final: is_final, defaults to None
    :type is_final: bool, optional
    :param normalized_alignment: normalized_alignment, defaults to None
    :type normalized_alignment: AudioOutputNormalizedAlignment, optional
    :param alignment: alignment, defaults to None
    :type alignment: AudioOutputAlignment, optional
    """

    audio: str
    is_final: Optional[bool] = Field(default=None)
    normalized_alignment: Optional[AudioOutputNormalizedAlignment] = Field(default=None)
    alignment: Optional[AudioOutputAlignment] = Field(default=None)
