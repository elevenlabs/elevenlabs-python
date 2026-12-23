from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Union
from .utils.base_model import BaseModel
from .open_ai_audio_input_format import OpenAiAudioInputFormat
from .open_ai_audio_input_transcription import OpenAiAudioInputTranscription
from .open_ai_turn_detection import OpenAiTurnDetection
from .audio_input_pacing import AudioInputPacing


class OpenAiAudioInputConfigOutput(BaseModel):
    """OpenAiAudioInputConfigOutput

    :param format: format, defaults to None
    :type format: OpenAiAudioInputFormat, optional
    :param transcription: transcription, defaults to None
    :type transcription: OpenAiAudioInputTranscription, optional
    :param turn_detection: turn_detection, defaults to None
    :type turn_detection: OpenAiTurnDetection, optional
    :param pacing: ``BURSTY`` clients stream ahead of wall time, so decisions use the audio clock., defaults to None
    :type pacing: AudioInputPacing, optional
    """

    format: Optional[OpenAiAudioInputFormat] = Field(default=None)
    transcription: Optional[OpenAiAudioInputTranscription] = Field(default=None)
    turn_detection: Optional[OpenAiTurnDetection] = Field(default=None)
    pacing: Optional[AudioInputPacing] = Field(
        default=None,
        description="``BURSTY`` clients stream ahead of wall time, so decisions use the audio clock.",
    )
