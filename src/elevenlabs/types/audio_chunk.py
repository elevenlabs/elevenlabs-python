from __future__ import annotations
from typing import List
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel


class AudioChunkAlignment(BaseModel):
    """AudioChunkAlignment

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


class AudioChunkNormalizedAlignment(BaseModel):
    """AudioChunkNormalizedAlignment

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


class AudioChunk(BaseModel):
    """AudioChunk

    :param audio: audio, defaults to None
    :type audio: str, optional
    :param alignment: alignment, defaults to None
    :type alignment: AudioChunkAlignment, optional
    :param normalized_alignment: normalized_alignment, defaults to None
    :type normalized_alignment: AudioChunkNormalizedAlignment, optional
    """

    audio: Optional[str] = Field(default=None)
    alignment: Optional[AudioChunkAlignment] = Field(default=None)
    normalized_alignment: Optional[AudioChunkNormalizedAlignment] = Field(default=None)
