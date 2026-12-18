from __future__ import annotations
from typing import List
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel


class AudioOutputMultiNormalizedAlignment(BaseModel):
    """AudioOutputMultiNormalizedAlignment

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


class AudioOutputMultiAlignment(BaseModel):
    """AudioOutputMultiAlignment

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


class AudioOutputMulti(BaseModel):
    """AudioOutputMulti

    :param audio: audio
    :type audio: str
    :param is_final: is_final, defaults to None
    :type is_final: bool, optional
    :param normalized_alignment: normalized_alignment, defaults to None
    :type normalized_alignment: AudioOutputMultiNormalizedAlignment, optional
    :param alignment: alignment, defaults to None
    :type alignment: AudioOutputMultiAlignment, optional
    :param context_id: context_id, defaults to None
    :type context_id: str, optional
    """

    audio: str
    is_final: Optional[bool] = Field(default=None)
    normalized_alignment: Optional[AudioOutputMultiNormalizedAlignment] = Field(
        default=None
    )
    alignment: Optional[AudioOutputMultiAlignment] = Field(default=None)
    context_id: Optional[str] = Field(default=None)
