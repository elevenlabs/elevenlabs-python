from __future__ import annotations
import typing
from typing import List
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Union
from .utils.base_model import BaseModel
from .webhook_target import WebhookTarget, WebhookTarget_adapter
from .webhook_target_all import WebhookTargetAll
from .webhook_target_ids import WebhookTargetIds
from .pronunciation_dictionary_version_locator import (
    PronunciationDictionaryVersionLocator,
)
from .eleven_flash_v_25_voice_settings import ElevenFlashV25VoiceSettings

ElevenFlashV25RequestOutputFormat = typing.Union[
    typing.Literal[
        "mp3_22050_32",
        "mp3_24000_48",
        "mp3_44100_32",
        "mp3_44100_64",
        "mp3_44100_96",
        "mp3_44100_128",
        "mp3_44100_192",
    ],
    typing.Any,
]

ElevenFlashV25RequestModelId = typing.Union[
    typing.Literal["eleven_flash_v2_5"], typing.Any
]


class ElevenFlashV25Request(BaseModel):
    """Request body for the ElevenLabs Flash v2.5 TTS model.

    :param webhook: Include to send the generation's result to the workspace's configured flows webhooks once it completes or fails. The webhook payload matches the terminal response of the corresponding GET endpoint., defaults to None
    :type webhook: WebhookTarget, optional
    :param text: The text to synthesize into speech.
    :type text: str
    :param voice: The ID of the voice to speak with.
    :type voice: str
    :param output_format: The audio encoding of the output, as `codec_sampleRateHz_bitrateKbps`. `mp3_44100_192` requires the Creator tier or above., defaults to None
    :type output_format: ElevenFlashV25RequestOutputFormat, optional
    :param pronunciation_dictionary_locators: Pronunciation dictionaries to apply to the text, in order of precedence. Up to 3., defaults to None
    :type pronunciation_dictionary_locators: List[PronunciationDictionaryVersionLocator], optional
    :param model_id: The model to use for the generation.
    :type model_id: ElevenFlashV25RequestModelId
    :param language_code: ISO 639-1 language code to enforce on the output. Omit to detect the language from the text., defaults to None
    :type language_code: str, optional
    :param voice_settings: Overrides for the voice's saved settings, applied to this generation only., defaults to None
    :type voice_settings: ElevenFlashV25VoiceSettings, optional
    """

    webhook: Optional[WebhookTarget] = Field(
        default=None,
        description="Include to send the generation's result to the workspace's configured flows webhooks once it completes or fails. The webhook payload matches the terminal response of the corresponding GET endpoint.",
    )
    text: str = Field(description="The text to synthesize into speech.")
    voice: str = Field(description="The ID of the voice to speak with.")
    output_format: Optional[ElevenFlashV25RequestOutputFormat] = Field(
        default=None,
        description="The audio encoding of the output, as `codec_sampleRateHz_bitrateKbps`. `mp3_44100_192` requires the Creator tier or above.",
    )
    pronunciation_dictionary_locators: Optional[
        List[PronunciationDictionaryVersionLocator]
    ] = Field(
        default=None,
        description="Pronunciation dictionaries to apply to the text, in order of precedence. Up to 3.",
    )
    model_id: ElevenFlashV25RequestModelId = Field(
        default="eleven_flash_v2_5", description="The model to use for the generation."
    )
    language_code: Optional[str] = Field(
        default=None,
        description="ISO 639-1 language code to enforce on the output. Omit to detect the language from the text.",
    )
    voice_settings: Optional[ElevenFlashV25VoiceSettings] = Field(
        default=None,
        description="Overrides for the voice's saved settings, applied to this generation only.",
    )
