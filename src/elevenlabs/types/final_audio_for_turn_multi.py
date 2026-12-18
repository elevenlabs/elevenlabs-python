from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel


class FinalAudioForTurnMulti(BaseModel):
    """FinalAudioForTurnMulti

    :param is_final_audio_for_turn: Signals the end of audio for a turn. Emitted after each explicit flush, new_turn/voice-switch boundary, and on connection close. All of the turn's audio, including any bytes buffered by streaming codecs (MP3, Opus, etc.), is delivered before this marker., defaults to None
    :type is_final_audio_for_turn: bool, optional
    :param context_id: Identifies which context this response belongs to. Only set on the multi-context endpoint; omitted (None) on the single-context endpoint., defaults to None
    :type context_id: str, optional
    """

    is_final_audio_for_turn: Optional[bool] = Field(
        default=None,
        description="Signals the end of audio for a turn. Emitted after each explicit flush, new_turn/voice-switch boundary, and on connection close. All of the turn's audio, including any bytes buffered by streaming codecs (MP3, Opus, etc.), is delivered before this marker.",
    )
    context_id: Optional[str] = Field(
        default=None,
        description="Identifies which context this response belongs to. Only set on the multi-context endpoint; omitted (None) on the single-context endpoint.",
    )
