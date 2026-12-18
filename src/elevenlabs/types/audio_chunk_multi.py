from __future__ import annotations
from typing import List
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel


class AudioChunkMultiAlignment(BaseModel):
    """AudioChunkMultiAlignment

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


class AudioChunkMultiNormalizedAlignment(BaseModel):
    """AudioChunkMultiNormalizedAlignment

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


class AudioChunkMulti(BaseModel):
    """AudioChunkMulti

    :param audio: audio, defaults to None
    :type audio: str, optional
    :param alignment: alignment, defaults to None
    :type alignment: AudioChunkMultiAlignment, optional
    :param normalized_alignment: normalized_alignment, defaults to None
    :type normalized_alignment: AudioChunkMultiNormalizedAlignment, optional
    :param context_id: Identifies which context this response belongs to. Only set on the multi-context endpoint; omitted (None) on the single-context endpoint., defaults to None
    :type context_id: str, optional
    """

    audio: Optional[str] = Field(default=None)
    alignment: Optional[AudioChunkMultiAlignment] = Field(default=None)
    normalized_alignment: Optional[AudioChunkMultiNormalizedAlignment] = Field(
        default=None
    )
    context_id: Optional[str] = Field(
        default=None,
        description="Identifies which context this response belongs to. Only set on the multi-context endpoint; omitted (None) on the single-context endpoint.",
    )
