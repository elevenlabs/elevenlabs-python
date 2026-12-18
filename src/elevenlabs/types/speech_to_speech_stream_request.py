from __future__ import annotations
import typing
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Union
from .utils.base_model import BaseModel

SpeechToSpeechStreamRequestFileFormat = typing.Union[
    typing.Literal["pcm_s16le_16", "other"], typing.Any
]

SpeechToSpeechStreamRequestVoiceChangerMode = typing.Union[
    typing.Literal["speech", "singing"], typing.Any
]

SpeechToSpeechStreamRequestTargetAccent = typing.Union[
    typing.Literal[
        "american",
        "british",
        "australian",
        "canadian",
        "indian",
        "nigerian",
        "scottish",
        "south_african",
    ],
    typing.Any,
]


class SpeechToSpeechStreamRequest(BaseModel):
    """SpeechToSpeechStreamRequest

    :param audio: The audio file which holds the content and emotion that will control the generated speech.
    :type audio: bytes
    :param model_id: Identifier of the model that will be used, you can query them using GET /v1/models. The model needs to have support for speech to speech, you can check this using the can_do_voice_conversion property., defaults to None
    :type model_id: str, optional
    :param voice_settings: Voice settings overriding stored settings for the given voice. They are applied only on the given request. Needs to be send as a JSON encoded string., defaults to None
    :type voice_settings: str, optional
    :param seed: If specified, our system will make a best effort to sample deterministically, such that repeated requests with the same seed and parameters should return the same result. Determinism is not guaranteed. Must be integer between 0 and 4294967295., defaults to None
    :type seed: int, optional
    :param remove_background_noise: If set, will remove the background noise from your audio input using our audio isolation model. Only applies to Voice Changer., defaults to None
    :type remove_background_noise: bool, optional
    :param file_format: The format of input audio. Options are 'pcm_s16le_16' or 'other' For `pcm_s16le_16`, the input audio must be 16-bit PCM at a 16kHz sample rate, single channel (mono), and little-endian byte order. Latency will be lower than with passing an encoded waveform., defaults to None
    :type file_format: SpeechToSpeechStreamRequestFileFormat, optional
    :param voice_changer_mode: Only usable with Voice Changer v2 models. "speech" matches the source register to the voice; "singing" keeps the sung key (octave lock) and renders with the singing model., defaults to None
    :type voice_changer_mode: SpeechToSpeechStreamRequestVoiceChangerMode, optional
    :param pitch_shift_semitones: Only usable with Voice Changer v2 models. Transposes the converted performance by this many semitones, on top of voice_changer_mode., defaults to None
    :type pitch_shift_semitones: float, optional
    :param accent_strength: Only usable with Voice Changer v2 models. How far the output takes on an accent, from 0 (the speaker's accent, unchanged) to 1 (full): the target voice's own, or target_accent when set., defaults to None
    :type accent_strength: float, optional
    :param melody_strength: Only usable with Voice Changer v2 models, in speech. Where the melody comes from, from 0 (the speaker's contour, in the voice's register) to 1 (a melody in the voice's own intonation). Unset uses the model's default, the speaker's contour., defaults to None
    :type melody_strength: float, optional
    :param cadence_strength: Only usable with Voice Changer v2 models. How far the timing takes on the voice's own, from 0 (the speaker's timing) to 1 (the voice's speaking rate and pause length). Changes the output's duration. Speech only; singing keeps the song's timing., defaults to None
    :type cadence_strength: float, optional
    :param target_accent: Only usable with Voice Changer v2 models. An accent to apply instead of the target voice's own, at accent_strength: one of american, british, australian, canadian, indian, nigerian, scottish, south_african., defaults to None
    :type target_accent: SpeechToSpeechStreamRequestTargetAccent, optional
    """

    audio: bytes = Field(
        description="The audio file which holds the content and emotion that will control the generated speech."
    )
    model_id: Optional[str] = Field(
        default=None,
        description="Identifier of the model that will be used, you can query them using GET /v1/models. The model needs to have support for speech to speech, you can check this using the can_do_voice_conversion property.",
    )
    voice_settings: Optional[str] = Field(
        default=None,
        description="Voice settings overriding stored settings for the given voice. They are applied only on the given request. Needs to be send as a JSON encoded string.",
    )
    seed: Optional[int] = Field(
        default=None,
        description="If specified, our system will make a best effort to sample deterministically, such that repeated requests with the same seed and parameters should return the same result. Determinism is not guaranteed. Must be integer between 0 and 4294967295.",
    )
    remove_background_noise: Optional[bool] = Field(
        default=None,
        description="If set, will remove the background noise from your audio input using our audio isolation model. Only applies to Voice Changer.",
    )
    file_format: Optional[SpeechToSpeechStreamRequestFileFormat] = Field(
        default=None,
        description="The format of input audio. Options are 'pcm_s16le_16' or 'other' For `pcm_s16le_16`, the input audio must be 16-bit PCM at a 16kHz sample rate, single channel (mono), and little-endian byte order. Latency will be lower than with passing an encoded waveform.",
    )
    voice_changer_mode: Optional[SpeechToSpeechStreamRequestVoiceChangerMode] = Field(
        default=None,
        description='Only usable with Voice Changer v2 models. "speech" matches the source register to the voice; "singing" keeps the sung key (octave lock) and renders with the singing model.',
    )
    pitch_shift_semitones: Optional[float] = Field(
        default=None,
        description="Only usable with Voice Changer v2 models. Transposes the converted performance by this many semitones, on top of voice_changer_mode.",
    )
    accent_strength: Optional[float] = Field(
        default=None,
        description="Only usable with Voice Changer v2 models. How far the output takes on an accent, from 0 (the speaker's accent, unchanged) to 1 (full): the target voice's own, or target_accent when set.",
    )
    melody_strength: Optional[float] = Field(
        default=None,
        description="Only usable with Voice Changer v2 models, in speech. Where the melody comes from, from 0 (the speaker's contour, in the voice's register) to 1 (a melody in the voice's own intonation). Unset uses the model's default, the speaker's contour.",
    )
    cadence_strength: Optional[float] = Field(
        default=None,
        description="Only usable with Voice Changer v2 models. How far the timing takes on the voice's own, from 0 (the speaker's timing) to 1 (the voice's speaking rate and pause length). Changes the output's duration. Speech only; singing keeps the song's timing.",
    )
    target_accent: Optional[SpeechToSpeechStreamRequestTargetAccent] = Field(
        default=None,
        description="Only usable with Voice Changer v2 models. An accent to apply instead of the target voice's own, at accent_strength: one of american, british, australian, canadian, indian, nigerian, scottish, south_african.",
    )
