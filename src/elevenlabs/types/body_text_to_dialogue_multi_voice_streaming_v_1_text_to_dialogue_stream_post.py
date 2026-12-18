from __future__ import annotations
import typing
from typing import List
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Union
from .utils.base_model import BaseModel
from .dialogue_input import DialogueInput
from .to_dialogue_settings_response_model import ToDialogueSettingsResponseModel
from .pronunciation_dictionary_version_locator import (
    PronunciationDictionaryVersionLocator,
)
from .effects_spec_input import EffectsSpecInput

BodyTextToDialogueMultiVoiceStreamingV1TextToDialogueStreamPostApplyTextNormalization = typing.Union[
    typing.Literal["auto", "on", "off"], typing.Any
]


class BodyTextToDialogueMultiVoiceStreamingV1TextToDialogueStreamPost(BaseModel):
    """BodyTextToDialogueMultiVoiceStreamingV1TextToDialogueStreamPost

    :param inputs: A list of dialogue inputs, each containing text and a voice ID which will be converted into speech. The maximum number of unique voice IDs is 10. For reliable generation, keep the total character count across all `inputs[].text` values at or below 2,000 characters per request. Longer requests can terminate early in streaming responses or return a validation error.
    :type inputs: List[DialogueInput]
    :param model_id: Identifier of the model that will be used, you can query them using GET /v1/models. The model needs to have support for text to speech, you can check this using the can_do_text_to_speech property., defaults to None
    :type model_id: str, optional
    :param language_code: Language code (ISO 639-1) used to enforce a language for the model and text normalization. If the model does not support the provided language code, it will be ignored. This parameter is not supported for multilingual_v2 models., defaults to None
    :type language_code: str, optional
    :param settings: Settings controlling the dialogue generation., defaults to None
    :type settings: ToDialogueSettingsResponseModel, optional
    :param previous_text: The text that comes immediately before this generation, used to condition the model for prosodic continuity. A maximum of 100 characters can be sent. Not supported by every model., defaults to None
    :type previous_text: str, optional
    :param future_text: The text that comes immediately after this generation, used to condition the model for prosodic continuity. A maximum of 100 characters can be sent. Not supported by every model., defaults to None
    :type future_text: str, optional
    :param pronunciation_dictionary_locators: A list of pronunciation dictionary locators (id, version_id) to be applied to the text. They will be applied in order. You may have up to 3 locators per request, defaults to None
    :type pronunciation_dictionary_locators: List[PronunciationDictionaryVersionLocator], optional
    :param seed: If specified, our system will make a best effort to sample deterministically, such that repeated requests with the same seed and parameters should return the same result. Determinism is not guaranteed. Must be integer between 0 and 4294967295., defaults to None
    :type seed: int, optional
    :param apply_text_normalization: This parameter controls text normalization with three modes: 'auto', 'on', and 'off'. When set to 'auto', the system will automatically decide whether to apply text normalization (e.g., spelling out numbers). With 'on', text normalization will always be applied, while with 'off', it will be skipped., defaults to None
    :type apply_text_normalization: BodyTextToDialogueMultiVoiceStreamingV1TextToDialogueStreamPostApplyTextNormalization, optional
    :param use_pvc_as_ivc: Whether to use the IVC version of a professional voice. This may improve expressiveness and reduce latency., defaults to None
    :type use_pvc_as_ivc: bool, optional
    :param previous_request_ids: A list of request_ids of dialogue generations that came before this one. Used to condition the model for continuity when splitting a large task into multiple requests. A maximum of 3 request_ids can be sent. The last request_id is the audio which is closest to the current request. Not supported by every model., defaults to None
    :type previous_request_ids: List[str], optional
    :param next_request_ids: A list of request_ids of dialogue generations that come after this one. Useful for maintaining continuity when regenerating a clip in the middle of a sequence. A maximum of 3 request_ids can be sent. The first request_id is the audio which is closest to the current request. Not supported by every model., defaults to None
    :type next_request_ids: List[str], optional
    :param audio_effects: Audio effects applied to the generated audio. Unknown IDs return 404 with `param` naming the field. Reverb (`environment_id` with `send_level` above 0) and a non-zero `pan` produce stereo audio and are rejected with 400 for `ulaw_*`, `alaw_*`, and `pcm_*` output formats. Effects don't change the cost of the request., defaults to None
    :type audio_effects: EffectsSpecInput, optional
    """

    inputs: List[DialogueInput] = Field(
        description="A list of dialogue inputs, each containing text and a voice ID which will be converted into speech. The maximum number of unique voice IDs is 10. For reliable generation, keep the total character count across all `inputs[].text` values at or below 2,000 characters per request. Longer requests can terminate early in streaming responses or return a validation error."
    )
    model_id: Optional[str] = Field(
        default=None,
        description="Identifier of the model that will be used, you can query them using GET /v1/models. The model needs to have support for text to speech, you can check this using the can_do_text_to_speech property.",
    )
    language_code: Optional[str] = Field(
        default=None,
        description="Language code (ISO 639-1) used to enforce a language for the model and text normalization. If the model does not support the provided language code, it will be ignored. This parameter is not supported for multilingual_v2 models.",
    )
    settings: Optional[ToDialogueSettingsResponseModel] = Field(
        default=None, description="Settings controlling the dialogue generation."
    )
    previous_text: Optional[str] = Field(
        default=None,
        description="The text that comes immediately before this generation, used to condition the model for prosodic continuity. A maximum of 100 characters can be sent. Not supported by every model.",
    )
    future_text: Optional[str] = Field(
        default=None,
        description="The text that comes immediately after this generation, used to condition the model for prosodic continuity. A maximum of 100 characters can be sent. Not supported by every model.",
    )
    pronunciation_dictionary_locators: Optional[
        List[PronunciationDictionaryVersionLocator]
    ] = Field(
        default=None,
        description="A list of pronunciation dictionary locators (id, version_id) to be applied to the text. They will be applied in order. You may have up to 3 locators per request",
    )
    seed: Optional[int] = Field(
        default=None,
        description="If specified, our system will make a best effort to sample deterministically, such that repeated requests with the same seed and parameters should return the same result. Determinism is not guaranteed. Must be integer between 0 and 4294967295.",
    )
    apply_text_normalization: Optional[
        BodyTextToDialogueMultiVoiceStreamingV1TextToDialogueStreamPostApplyTextNormalization
    ] = Field(
        default=None,
        description="This parameter controls text normalization with three modes: 'auto', 'on', and 'off'. When set to 'auto', the system will automatically decide whether to apply text normalization (e.g., spelling out numbers). With 'on', text normalization will always be applied, while with 'off', it will be skipped.",
    )
    use_pvc_as_ivc: Optional[bool] = Field(
        default=None,
        description="Whether to use the IVC version of a professional voice. This may improve expressiveness and reduce latency.",
    )
    previous_request_ids: Optional[List[str]] = Field(
        default=None,
        description="A list of request_ids of dialogue generations that came before this one. Used to condition the model for continuity when splitting a large task into multiple requests. A maximum of 3 request_ids can be sent. The last request_id is the audio which is closest to the current request. Not supported by every model.",
    )
    next_request_ids: Optional[List[str]] = Field(
        default=None,
        description="A list of request_ids of dialogue generations that come after this one. Useful for maintaining continuity when regenerating a clip in the middle of a sequence. A maximum of 3 request_ids can be sent. The first request_id is the audio which is closest to the current request. Not supported by every model.",
    )
    audio_effects: Optional[EffectsSpecInput] = Field(
        default=None,
        description="Audio effects applied to the generated audio. Unknown IDs return 404 with `param` naming the field. Reverb (`environment_id` with `send_level` above 0) and a non-zero `pan` produce stereo audio and are rejected with 400 for `ulaw_*`, `alaw_*`, and `pcm_*` output formats. Effects don't change the cost of the request.",
    )
