import websockets.sync.client as websockets_sync_client
import platform as _platform
from typing import Any, Optional, cast as _typing_cast, Generator, Iterator, List, Union
from contextlib import contextmanager
from ..services.v_1_text_to_dialogue_stream_input_channel import (
    V1TextToDialogueStreamInputSocketClient,
)
from ..services.utils.validator import Validator
from ..services.utils.base_service import BaseService
from ..types.utils.sentinel import SENTINEL
from ..types.utils.cast_models import cast_models
from ..types.utils.base_model import construct_lenient
from ..types.utils.base_model import build_request_model
from ..types import (
    AllowedOutputFormats,
    AudioWithTimestampsAndVoiceSegmentsResponseModel,
    BodyTextToDialogueFullWithTimestamps,
    BodyTextToDialogueFullWithTimestampsApplyTextNormalization,
    BodyTextToDialogueMultiVoiceStreamingV1TextToDialogueStreamPost,
    BodyTextToDialogueMultiVoiceStreamingV1TextToDialogueStreamPostApplyTextNormalization,
    BodyTextToDialogueMultiVoiceV1TextToDialoguePost,
    BodyTextToDialogueMultiVoiceV1TextToDialoguePostApplyTextNormalization,
    BodyTextToDialogueStreamWithTimestamps,
    BodyTextToDialogueStreamWithTimestampsApplyTextNormalization,
    DialogueInput,
    EffectsSpecInput,
    HttpValidationError,
    OutputFormatOfTheGeneratedAudio5,
    OutputFormatOfTheGeneratedAudio6,
    PronunciationDictionaryVersionLocator,
    StreamingAudioChunkWithTimestampsAndVoiceSegmentsResponseModel,
    TextToDialogueRealtimeApplyTextNormalization,
    ToDialogueSettingsResponseModel,
)
from ..net.transport.websocket_compat import (
    InvalidWebSocketStatus,
    InvalidWebSocketUri,
    get_status_code,
    has_handshake_header,
    merge_handshake_headers,
    redact_url,
    websocket_url,
)
from ..net.transport.serializer import Serializer
from ..net.transport.http_response import HttpResponse
from ..net.transport.api_error import ApiError
from ..net.sdk_config import should_validate_response
from ..net.sdk_config import SdkConfig
from ..net.environment.environment import ElevenLabsEnvironment
from ..core.request_options import RequestOptions
from ..services.async_.utils.to_async import to_async
from typing import Awaitable, AsyncGenerator, AsyncIterator
import asyncio
import threading
from contextlib import asynccontextmanager
from ..net.transport.websocket_compat import async_websocket_connect, websocket_url
from ..services.v_1_text_to_dialogue_stream_input_channel import (
    AsyncV1TextToDialogueStreamInputSocketClient,
)


class TextToDialogueClient(BaseService):
    """
    Fern-style resource client for TextToDialogueClient.
    Exposes this resource's endpoints and, when the resource has sub-resources, lazy
    accessors to its child clients (`client.<parent>.<child>.method(...)`).
    Inherits authentication, base-url and request handling from BaseService.
    """

    def __init__(self, *args, **kwargs):
        """Initialize the resource client, its child clients and method-level configs."""
        super().__init__(*args, **kwargs)
        self._raw_client = self.with_raw_response
        self._convert_config: SdkConfig = {}
        self._stream_config: SdkConfig = {}
        self._stream_with_timestamps_config: SdkConfig = {}
        self._convert_with_timestamps_config: SdkConfig = {}

    def set_convert_config(self, config: SdkConfig):
        """
        Sets method-level configuration for convert.

        :param SdkConfig config: Configuration dictionary to override service-level defaults.
        :return: The service instance for method chaining.
        """
        self._convert_config = config
        return self

    def set_stream_config(self, config: SdkConfig):
        """
        Sets method-level configuration for stream.

        :param SdkConfig config: Configuration dictionary to override service-level defaults.
        :return: The service instance for method chaining.
        """
        self._stream_config = config
        return self

    def set_stream_with_timestamps_config(self, config: SdkConfig):
        """
        Sets method-level configuration for stream_with_timestamps.

        :param SdkConfig config: Configuration dictionary to override service-level defaults.
        :return: The service instance for method chaining.
        """
        self._stream_with_timestamps_config = config
        return self

    def set_convert_with_timestamps_config(self, config: SdkConfig):
        """
        Sets method-level configuration for convert_with_timestamps.

        :param SdkConfig config: Configuration dictionary to override service-level defaults.
        :return: The service instance for method chaining.
        """
        self._convert_with_timestamps_config = config
        return self

    @property
    def with_raw_response(self) -> "RawTextToDialogueClient":
        """
        Returns a raw-response client whose methods mirror this resource but return
        ``HttpResponse[T]`` (parsed body plus the raw status code and headers) instead of
        the bare deserialized body.
        """
        return RawTextToDialogueClient(self)

    @cast_models
    def convert(
        self,
        *,
        inputs: List[DialogueInput],
        model_id: Optional[str] = SENTINEL,
        language_code: Union[str, None] = SENTINEL,
        settings: Union[ToDialogueSettingsResponseModel, None] = SENTINEL,
        previous_text: Union[str, None] = SENTINEL,
        future_text: Union[str, None] = SENTINEL,
        pronunciation_dictionary_locators: Union[
            List[PronunciationDictionaryVersionLocator], None
        ] = SENTINEL,
        seed: Union[int, None] = SENTINEL,
        apply_text_normalization: Optional[
            BodyTextToDialogueMultiVoiceV1TextToDialoguePostApplyTextNormalization
        ] = SENTINEL,
        use_pvc_as_ivc: Union[bool, None] = SENTINEL,
        previous_request_ids: Union[List[str], None] = SENTINEL,
        next_request_ids: Union[List[str], None] = SENTINEL,
        audio_effects: Optional[EffectsSpecInput] = SENTINEL,
        output_format: Union[OutputFormatOfTheGeneratedAudio5, None] = SENTINEL,
        enable_logging: Union[bool, None] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> Generator[bytes, None, None]:
        """
        Converts a list of text and voice ID pairs into speech (dialogue) and returns audio.

        Parameters
        ----------
        inputs : typing.Sequence[DialogueInput]
            A list of dialogue inputs, each containing text and a voice ID which will be converted into speech. The maximum number of unique voice IDs is 10. For reliable generation, keep the total character count across all `inputs[].text` values at or below 2,000 characters per request. Longer requests can terminate early in streaming responses or return a validation error.

        model_id : typing.Optional[str]
            Identifier of the model that will be used, you can query them using GET /v1/models. The model needs to have support for text to speech, you can check this using the can_do_text_to_speech property.

        language_code : typing.Optional[str]
            Language code (ISO 639-1) used to enforce a language for the model and text normalization. If the model does not support the provided language code, it will be ignored. This parameter is not supported for multilingual_v2 models.

        settings : typing.Optional[ToDialogueSettingsResponseModel]
            Settings controlling the dialogue generation.

        previous_text : typing.Optional[str]
            The text that comes immediately before this generation, used to condition the model for prosodic continuity. A maximum of 100 characters can be sent. Not supported by every model.

        future_text : typing.Optional[str]
            The text that comes immediately after this generation, used to condition the model for prosodic continuity. A maximum of 100 characters can be sent. Not supported by every model.

        pronunciation_dictionary_locators : typing.Optional[typing.Sequence[PronunciationDictionaryVersionLocator]]
            A list of pronunciation dictionary locators (id, version_id) to be applied to the text. They will be applied in order. You may have up to 3 locators per request

        seed : typing.Optional[int]
            If specified, our system will make a best effort to sample deterministically, such that repeated requests with the same seed and parameters should return the same result. Determinism is not guaranteed. Must be integer between 0 and 4294967295.

        apply_text_normalization : typing.Optional[BodyTextToDialogueMultiVoiceV1TextToDialoguePostApplyTextNormalization]
            This parameter controls text normalization with three modes: 'auto', 'on', and 'off'. When set to 'auto', the system will automatically decide whether to apply text normalization (e.g., spelling out numbers). With 'on', text normalization will always be applied, while with 'off', it will be skipped.

        use_pvc_as_ivc : typing.Optional[bool]
            Whether to use the IVC version of a professional voice. This may improve expressiveness and reduce latency.

        previous_request_ids : typing.Optional[typing.Sequence[str]]
            A list of request_ids of dialogue generations that came before this one. Used to condition the model for continuity when splitting a large task into multiple requests. A maximum of 3 request_ids can be sent. The last request_id is the audio which is closest to the current request. Not supported by every model.

        next_request_ids : typing.Optional[typing.Sequence[str]]
            A list of request_ids of dialogue generations that come after this one. Useful for maintaining continuity when regenerating a clip in the middle of a sequence. A maximum of 3 request_ids can be sent. The first request_id is the audio which is closest to the current request. Not supported by every model.

        audio_effects : typing.Optional[EffectsSpecInput]
            Audio effects applied to the generated audio. Unknown IDs return 404 with `param` naming the field. Reverb (`environment_id` with `send_level` above 0) and a non-zero `pan` produce stereo audio and are rejected with 400 for `ulaw_*`, `alaw_*`, and `pcm_*` output formats. Effects don't change the cost of the request.

        output_format : typing.Optional[OutputFormatOfTheGeneratedAudio5]
            Output format of the generated audio. Formatted as codec_sample_rate_bitrate. So an mp3 with 22.05kHz sample rate at 32kbs is represented as mp3_22050_32. MP3 with 192kbps bitrate requires you to be subscribed to Creator tier or above. PCM and WAV formats with 44.1kHz sample rate requires you to be subscribed to Pro tier or above. Note that the μ-law format (sometimes written mu-law, often approximated as u-law) is commonly used for Twilio audio inputs.

        enable_logging : typing.Optional[bool]
            When enable_logging is set to false zero retention mode will be used for the request. This will mean history features are unavailable for this request, including request stitching. Zero retention mode may only be used by enterprise customers.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Iterator[bytes]
            The generated audio file

        Examples
        --------
        from elevenlabs import ElevenLabs
        from elevenlabs.environment import ElevenLabsEnvironment
        from elevenlabs.types import OutputFormatOfTheGeneratedAudio5

        client = ElevenLabs(
            environment=ElevenLabsEnvironment.PRODUCTION,
        )
        response = client.text_to_dialogue.convert(
            output_format="alaw_8000",
            enable_logging=True,
            inputs=[
                {
                    "text": "[giggling] Knock knock",
                    "voice_id": "JBFqnCBsd6RMkjVDRZzb"
                },
                {
                    "text": "[curious] Who is there?",
                    "voice_id": "Aw4FAjKCGjjNkVhN1Xmq"
                }
            ],
        )
        for chunk in response:
            print(chunk)
        """

        Validator(
            OutputFormatOfTheGeneratedAudio5
        ).is_optional().is_nullable().validate(output_format, "output_format")
        Validator(bool).is_optional().is_nullable().validate(
            enable_logging, "enable_logging"
        )

        resolved_config = self._get_resolved_config(
            self._convert_config, request_options
        )

        request_body = build_request_model(
            BodyTextToDialogueMultiVoiceV1TextToDialoguePost,
            inputs=inputs,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "model_id": model_id,
                        "language_code": language_code,
                        "settings": settings,
                        "previous_text": previous_text,
                        "future_text": future_text,
                        "pronunciation_dictionary_locators": pronunciation_dictionary_locators,
                        "seed": seed,
                        "apply_text_normalization": apply_text_normalization,
                        "use_pvc_as_ivc": use_pvc_as_ivc,
                        "previous_request_ids": previous_request_ids,
                        "next_request_ids": next_request_ids,
                        "audio_effects": audio_effects,
                    }.items()
                    if v is not SENTINEL
                }
            ),
        )
        Validator(BodyTextToDialogueMultiVoiceV1TextToDialoguePost).validate(
            request_body, "request_body"
        )
        serialized_request = (
            Serializer(
                f"{self._resolve_base_url(resolved_config) or ElevenLabsEnvironment.DEFAULT.url}/v1/text-to-dialogue",
                [],
                resolved_config,
            )
            .add_header("xi-api-key", self._global_headers.get("xi-api-key"))
            .add_query("output_format", output_format)
            .add_query("enable_logging", enable_logging)
            .serialize()
            .set_method("POST")
            .set_binary_download()
            .set_body(request_body)
        )

        for response, _, _ in self.stream_request(serialized_request):
            yield response

    @cast_models
    def stream(
        self,
        *,
        inputs: List[DialogueInput],
        model_id: Optional[str] = SENTINEL,
        language_code: Union[str, None] = SENTINEL,
        settings: Optional[ToDialogueSettingsResponseModel] = SENTINEL,
        previous_text: Union[str, None] = SENTINEL,
        future_text: Union[str, None] = SENTINEL,
        pronunciation_dictionary_locators: Union[
            List[PronunciationDictionaryVersionLocator], None
        ] = SENTINEL,
        seed: Union[int, None] = SENTINEL,
        apply_text_normalization: Optional[
            BodyTextToDialogueMultiVoiceStreamingV1TextToDialogueStreamPostApplyTextNormalization
        ] = SENTINEL,
        use_pvc_as_ivc: Union[bool, None] = SENTINEL,
        previous_request_ids: Union[List[str], None] = SENTINEL,
        next_request_ids: Union[List[str], None] = SENTINEL,
        audio_effects: Optional[EffectsSpecInput] = SENTINEL,
        output_format: Union[AllowedOutputFormats, None] = SENTINEL,
        enable_logging: Union[bool, None] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> Generator[bytes, None, None]:
        """
        Converts a list of text and voice ID pairs into speech (dialogue) and returns an audio stream.

        Parameters
        ----------
        inputs : typing.Sequence[DialogueInput]
            A list of dialogue inputs, each containing text and a voice ID which will be converted into speech. The maximum number of unique voice IDs is 10. For reliable generation, keep the total character count across all `inputs[].text` values at or below 2,000 characters per request. Longer requests can terminate early in streaming responses or return a validation error.

        model_id : typing.Optional[str]
            Identifier of the model that will be used, you can query them using GET /v1/models. The model needs to have support for text to speech, you can check this using the can_do_text_to_speech property.

        language_code : typing.Optional[str]
            Language code (ISO 639-1) used to enforce a language for the model and text normalization. If the model does not support the provided language code, it will be ignored. This parameter is not supported for multilingual_v2 models.

        settings : typing.Optional[ToDialogueSettingsResponseModel]
            Settings controlling the dialogue generation.

        previous_text : typing.Optional[str]
            The text that comes immediately before this generation, used to condition the model for prosodic continuity. A maximum of 100 characters can be sent. Not supported by every model.

        future_text : typing.Optional[str]
            The text that comes immediately after this generation, used to condition the model for prosodic continuity. A maximum of 100 characters can be sent. Not supported by every model.

        pronunciation_dictionary_locators : typing.Optional[typing.Sequence[PronunciationDictionaryVersionLocator]]
            A list of pronunciation dictionary locators (id, version_id) to be applied to the text. They will be applied in order. You may have up to 3 locators per request

        seed : typing.Optional[int]
            If specified, our system will make a best effort to sample deterministically, such that repeated requests with the same seed and parameters should return the same result. Determinism is not guaranteed. Must be integer between 0 and 4294967295.

        apply_text_normalization : typing.Optional[BodyTextToDialogueMultiVoiceStreamingV1TextToDialogueStreamPostApplyTextNormalization]
            This parameter controls text normalization with three modes: 'auto', 'on', and 'off'. When set to 'auto', the system will automatically decide whether to apply text normalization (e.g., spelling out numbers). With 'on', text normalization will always be applied, while with 'off', it will be skipped.

        use_pvc_as_ivc : typing.Optional[bool]
            Whether to use the IVC version of a professional voice. This may improve expressiveness and reduce latency.

        previous_request_ids : typing.Optional[typing.Sequence[str]]
            A list of request_ids of dialogue generations that came before this one. Used to condition the model for continuity when splitting a large task into multiple requests. A maximum of 3 request_ids can be sent. The last request_id is the audio which is closest to the current request. Not supported by every model.

        next_request_ids : typing.Optional[typing.Sequence[str]]
            A list of request_ids of dialogue generations that come after this one. Useful for maintaining continuity when regenerating a clip in the middle of a sequence. A maximum of 3 request_ids can be sent. The first request_id is the audio which is closest to the current request. Not supported by every model.

        audio_effects : typing.Optional[EffectsSpecInput]
            Audio effects applied to the generated audio. Unknown IDs return 404 with `param` naming the field. Reverb (`environment_id` with `send_level` above 0) and a non-zero `pan` produce stereo audio and are rejected with 400 for `ulaw_*`, `alaw_*`, and `pcm_*` output formats. Effects don't change the cost of the request.

        output_format : typing.Optional[AllowedOutputFormats]
            Output format of the generated audio. Formatted as codec_sample_rate_bitrate. So an mp3 with 22.05kHz sample rate at 32kbs is represented as mp3_22050_32. MP3 with 192kbps bitrate requires you to be subscribed to Creator tier or above. PCM with 44.1kHz sample rate requires you to be subscribed to Pro tier or above. Note that the μ-law format (sometimes written mu-law, often approximated as u-law) is commonly used for Twilio audio inputs.

        enable_logging : typing.Optional[bool]
            When enable_logging is set to false zero retention mode will be used for the request. This will mean history features are unavailable for this request, including request stitching. Zero retention mode may only be used by enterprise customers.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Iterator[bytes]
            Streaming audio data

        Examples
        --------
        from elevenlabs import ElevenLabs
        from elevenlabs.environment import ElevenLabsEnvironment
        from elevenlabs.types import AllowedOutputFormats

        client = ElevenLabs(
            environment=ElevenLabsEnvironment.PRODUCTION,
        )
        response = client.text_to_dialogue.stream(
            output_format="mp3_22050_32",
            enable_logging=True,
            inputs=[
                {
                    "text": "[giggling] Knock knock",
                    "voice_id": "JBFqnCBsd6RMkjVDRZzb"
                },
                {
                    "text": "[curious] Who is there?",
                    "voice_id": "Aw4FAjKCGjjNkVhN1Xmq"
                }
            ],
        )
        for chunk in response:
            print(chunk)
        """

        Validator(AllowedOutputFormats).is_optional().is_nullable().validate(
            output_format, "output_format"
        )
        Validator(bool).is_optional().is_nullable().validate(
            enable_logging, "enable_logging"
        )

        resolved_config = self._get_resolved_config(
            self._stream_config, request_options
        )

        request_body = build_request_model(
            BodyTextToDialogueMultiVoiceStreamingV1TextToDialogueStreamPost,
            inputs=inputs,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "model_id": model_id,
                        "language_code": language_code,
                        "settings": settings,
                        "previous_text": previous_text,
                        "future_text": future_text,
                        "pronunciation_dictionary_locators": pronunciation_dictionary_locators,
                        "seed": seed,
                        "apply_text_normalization": apply_text_normalization,
                        "use_pvc_as_ivc": use_pvc_as_ivc,
                        "previous_request_ids": previous_request_ids,
                        "next_request_ids": next_request_ids,
                        "audio_effects": audio_effects,
                    }.items()
                    if v is not SENTINEL
                }
            ),
        )
        Validator(
            BodyTextToDialogueMultiVoiceStreamingV1TextToDialogueStreamPost
        ).validate(request_body, "request_body")
        serialized_request = (
            Serializer(
                f"{self._resolve_base_url(resolved_config) or ElevenLabsEnvironment.DEFAULT.url}/v1/text-to-dialogue/stream",
                [],
                resolved_config,
            )
            .add_header("xi-api-key", self._global_headers.get("xi-api-key"))
            .add_query("output_format", output_format)
            .add_query("enable_logging", enable_logging)
            .serialize()
            .set_method("POST")
            .set_binary_download()
            .set_body(request_body)
        )

        for response, _, _ in self.stream_request(serialized_request):
            yield response

    @cast_models
    def stream_with_timestamps(
        self,
        *,
        inputs: List[DialogueInput],
        model_id: Optional[str] = SENTINEL,
        language_code: Union[str, None] = SENTINEL,
        settings: Optional[ToDialogueSettingsResponseModel] = SENTINEL,
        pronunciation_dictionary_locators: Union[
            List[PronunciationDictionaryVersionLocator], None
        ] = SENTINEL,
        seed: Union[int, None] = SENTINEL,
        apply_text_normalization: Optional[
            BodyTextToDialogueStreamWithTimestampsApplyTextNormalization
        ] = SENTINEL,
        use_pvc_as_ivc: Union[bool, None] = SENTINEL,
        previous_request_ids: Union[List[str], None] = SENTINEL,
        next_request_ids: Union[List[str], None] = SENTINEL,
        previous_text: Union[str, None] = SENTINEL,
        future_text: Union[str, None] = SENTINEL,
        audio_effects: Optional[EffectsSpecInput] = SENTINEL,
        output_format: Union[AllowedOutputFormats, None] = SENTINEL,
        enable_logging: Union[bool, None] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> Generator[
        StreamingAudioChunkWithTimestampsAndVoiceSegmentsResponseModel, None, None
    ]:
        """
        Converts a list of text and voice ID pairs into speech (dialogue) and returns a stream of JSON blobs containing audio as a base64 encoded string and timestamps

        Parameters
        ----------
        inputs : typing.Sequence[DialogueInput]
            A list of dialogue inputs, each containing text and a voice ID which will be converted into speech. The maximum number of unique voice IDs is 10. For reliable generation, keep the total character count across all `inputs[].text` values at or below 2,000 characters per request. Longer requests can terminate early in streaming responses or return a validation error.

        model_id : typing.Optional[str]
            Identifier of the model that will be used, you can query them using GET /v1/models. The model needs to have support for text to speech, you can check this using the can_do_text_to_speech property.

        language_code : typing.Optional[str]
            Language code (ISO 639-1) used to enforce a language for the model and text normalization. If the model does not support the provided language code, it will be ignored. This parameter is not supported for multilingual_v2 models.

        settings : typing.Optional[ToDialogueSettingsResponseModel]
            Settings controlling the dialogue generation.

        pronunciation_dictionary_locators : typing.Optional[typing.Sequence[PronunciationDictionaryVersionLocator]]
            A list of pronunciation dictionary locators (id, version_id) to be applied to the text. They will be applied in order. You may have up to 3 locators per request

        seed : typing.Optional[int]
            If specified, our system will make a best effort to sample deterministically, such that repeated requests with the same seed and parameters should return the same result. Determinism is not guaranteed. Must be integer between 0 and 4294967295.

        apply_text_normalization : typing.Optional[BodyTextToDialogueStreamWithTimestampsApplyTextNormalization]
            This parameter controls text normalization with three modes: 'auto', 'on', and 'off'. When set to 'auto', the system will automatically decide whether to apply text normalization (e.g., spelling out numbers). With 'on', text normalization will always be applied, while with 'off', it will be skipped.

        use_pvc_as_ivc : typing.Optional[bool]
            Whether to use the IVC version of a professional voice. This may improve expressiveness and reduce latency.

        previous_request_ids : typing.Optional[typing.Sequence[str]]
            A list of request_ids of dialogue generations that came before this one. Used to condition the model for continuity when splitting a large task into multiple requests. A maximum of 3 request_ids can be sent. The last request_id is the audio which is closest to the current request. Not supported by every model.

        next_request_ids : typing.Optional[typing.Sequence[str]]
            A list of request_ids of dialogue generations that come after this one. Useful for maintaining continuity when regenerating a clip in the middle of a sequence. A maximum of 3 request_ids can be sent. The first request_id is the audio which is closest to the current request. Not supported by every model.

        previous_text : typing.Optional[str]
            The text that comes immediately before this generation, used to condition the model for prosodic continuity. A maximum of 100 characters can be sent. Not supported by every model.

        future_text : typing.Optional[str]
            The text that comes immediately after this generation, used to condition the model for prosodic continuity. A maximum of 100 characters can be sent. Not supported by every model.

        audio_effects : typing.Optional[EffectsSpecInput]
            Audio effects applied to the generated audio. Unknown IDs return 404 with `param` naming the field. Reverb (`environment_id` with `send_level` above 0) and a non-zero `pan` produce stereo audio and are rejected with 400 for `ulaw_*`, `alaw_*`, and `pcm_*` output formats. Effects don't change the cost of the request.

        output_format : typing.Optional[AllowedOutputFormats]
            Output format of the generated audio. Formatted as codec_sample_rate_bitrate. So an mp3 with 22.05kHz sample rate at 32kbs is represented as mp3_22050_32. MP3 with 192kbps bitrate requires you to be subscribed to Creator tier or above. PCM with 44.1kHz sample rate requires you to be subscribed to Pro tier or above. Note that the μ-law format (sometimes written mu-law, often approximated as u-law) is commonly used for Twilio audio inputs.

        enable_logging : typing.Optional[bool]
            When enable_logging is set to false zero retention mode will be used for the request. This will mean history features are unavailable for this request, including request stitching. Zero retention mode may only be used by enterprise customers.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Iterator[StreamingAudioChunkWithTimestampsAndVoiceSegmentsResponseModel]
            Stream of transcription chunks

        Examples
        --------
        from elevenlabs import ElevenLabs
        from elevenlabs.environment import ElevenLabsEnvironment
        from elevenlabs.types import AllowedOutputFormats

        client = ElevenLabs(
            environment=ElevenLabsEnvironment.PRODUCTION,
        )
        response = client.text_to_dialogue.stream_with_timestamps(
            output_format="mp3_22050_32",
            enable_logging=True,
            inputs=[
                {
                    "text": "text",
                    "voice_id": "voice_id"
                }
            ],
            model_id="eleven_v3",
        )
        for chunk in response:
            print(chunk)
        """

        Validator(AllowedOutputFormats).is_optional().is_nullable().validate(
            output_format, "output_format"
        )
        Validator(bool).is_optional().is_nullable().validate(
            enable_logging, "enable_logging"
        )

        resolved_config = self._get_resolved_config(
            self._stream_with_timestamps_config, request_options
        )

        request_body = build_request_model(
            BodyTextToDialogueStreamWithTimestamps,
            inputs=inputs,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "model_id": model_id,
                        "language_code": language_code,
                        "settings": settings,
                        "pronunciation_dictionary_locators": pronunciation_dictionary_locators,
                        "seed": seed,
                        "apply_text_normalization": apply_text_normalization,
                        "use_pvc_as_ivc": use_pvc_as_ivc,
                        "previous_request_ids": previous_request_ids,
                        "next_request_ids": next_request_ids,
                        "previous_text": previous_text,
                        "future_text": future_text,
                        "audio_effects": audio_effects,
                    }.items()
                    if v is not SENTINEL
                }
            ),
        )
        Validator(BodyTextToDialogueStreamWithTimestamps).validate(
            request_body, "request_body"
        )
        serialized_request = (
            Serializer(
                f"{self._resolve_base_url(resolved_config) or ElevenLabsEnvironment.DEFAULT.url}/v1/text-to-dialogue/stream/with-timestamps",
                [],
                resolved_config,
            )
            .add_header("xi-api-key", self._global_headers.get("xi-api-key"))
            .add_query("output_format", output_format)
            .add_query("enable_logging", enable_logging)
            .serialize()
            .set_method("POST")
            .set_body(request_body)
        )

        for response, status, _ in self.stream_request(serialized_request):
            yield (
                StreamingAudioChunkWithTimestampsAndVoiceSegmentsResponseModel.model_validate(
                    response
                )
                if should_validate_response(resolved_config)
                else construct_lenient(
                    StreamingAudioChunkWithTimestampsAndVoiceSegmentsResponseModel,
                    response,
                )
            )

    @cast_models
    def convert_with_timestamps(
        self,
        *,
        inputs: List[DialogueInput],
        model_id: Optional[str] = SENTINEL,
        language_code: Union[str, None] = SENTINEL,
        settings: Optional[ToDialogueSettingsResponseModel] = SENTINEL,
        pronunciation_dictionary_locators: Union[
            List[PronunciationDictionaryVersionLocator], None
        ] = SENTINEL,
        seed: Union[int, None] = SENTINEL,
        apply_text_normalization: Optional[
            BodyTextToDialogueFullWithTimestampsApplyTextNormalization
        ] = SENTINEL,
        use_pvc_as_ivc: Union[bool, None] = SENTINEL,
        previous_request_ids: Union[List[str], None] = SENTINEL,
        next_request_ids: Union[List[str], None] = SENTINEL,
        previous_text: Union[str, None] = SENTINEL,
        future_text: Union[str, None] = SENTINEL,
        audio_effects: Optional[EffectsSpecInput] = SENTINEL,
        output_format: Union[OutputFormatOfTheGeneratedAudio6, None] = SENTINEL,
        enable_logging: Union[bool, None] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> AudioWithTimestampsAndVoiceSegmentsResponseModel:
        """
        Generate dialogue from text with precise character-level timing information for audio-text synchronization.

        Parameters
        ----------
        inputs : typing.Sequence[DialogueInput]
            A list of dialogue inputs, each containing text and a voice ID which will be converted into speech. The maximum number of unique voice IDs is 10. For reliable generation, keep the total character count across all `inputs[].text` values at or below 2,000 characters per request. Longer requests can terminate early in streaming responses or return a validation error.

        model_id : typing.Optional[str]
            Identifier of the model that will be used, you can query them using GET /v1/models. The model needs to have support for text to speech, you can check this using the can_do_text_to_speech property.

        language_code : typing.Optional[str]
            Language code (ISO 639-1) used to enforce a language for the model and text normalization. If the model does not support the provided language code, it will be ignored. This parameter is not supported for multilingual_v2 models.

        settings : typing.Optional[ToDialogueSettingsResponseModel]
            Settings controlling the dialogue generation.

        pronunciation_dictionary_locators : typing.Optional[typing.Sequence[PronunciationDictionaryVersionLocator]]
            A list of pronunciation dictionary locators (id, version_id) to be applied to the text. They will be applied in order. You may have up to 3 locators per request

        seed : typing.Optional[int]
            If specified, our system will make a best effort to sample deterministically, such that repeated requests with the same seed and parameters should return the same result. Determinism is not guaranteed. Must be integer between 0 and 4294967295.

        apply_text_normalization : typing.Optional[BodyTextToDialogueFullWithTimestampsApplyTextNormalization]
            This parameter controls text normalization with three modes: 'auto', 'on', and 'off'. When set to 'auto', the system will automatically decide whether to apply text normalization (e.g., spelling out numbers). With 'on', text normalization will always be applied, while with 'off', it will be skipped.

        use_pvc_as_ivc : typing.Optional[bool]
            Whether to use the IVC version of a professional voice. This may improve expressiveness and reduce latency.

        previous_request_ids : typing.Optional[typing.Sequence[str]]
            A list of request_ids of dialogue generations that came before this one. Used to condition the model for continuity when splitting a large task into multiple requests. A maximum of 3 request_ids can be sent. The last request_id is the audio which is closest to the current request. Not supported by every model.

        next_request_ids : typing.Optional[typing.Sequence[str]]
            A list of request_ids of dialogue generations that come after this one. Useful for maintaining continuity when regenerating a clip in the middle of a sequence. A maximum of 3 request_ids can be sent. The first request_id is the audio which is closest to the current request. Not supported by every model.

        previous_text : typing.Optional[str]
            The text that comes immediately before this generation, used to condition the model for prosodic continuity. A maximum of 100 characters can be sent. Not supported by every model.

        future_text : typing.Optional[str]
            The text that comes immediately after this generation, used to condition the model for prosodic continuity. A maximum of 100 characters can be sent. Not supported by every model.

        audio_effects : typing.Optional[EffectsSpecInput]
            Audio effects applied to the generated audio. Unknown IDs return 404 with `param` naming the field. Reverb (`environment_id` with `send_level` above 0) and a non-zero `pan` produce stereo audio and are rejected with 400 for `ulaw_*`, `alaw_*`, and `pcm_*` output formats. Effects don't change the cost of the request.

        output_format : typing.Optional[OutputFormatOfTheGeneratedAudio6]
            Output format of the generated audio. Formatted as codec_sample_rate_bitrate. So an mp3 with 22.05kHz sample rate at 32kbs is represented as mp3_22050_32. MP3 with 192kbps bitrate requires you to be subscribed to Creator tier or above. PCM and WAV formats with 44.1kHz sample rate requires you to be subscribed to Pro tier or above. Note that the μ-law format (sometimes written mu-law, often approximated as u-law) is commonly used for Twilio audio inputs.

        enable_logging : typing.Optional[bool]
            When enable_logging is set to false zero retention mode will be used for the request. This will mean history features are unavailable for this request, including request stitching. Zero retention mode may only be used by enterprise customers.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AudioWithTimestampsAndVoiceSegmentsResponseModel
            Successful Response

        Examples
        --------
        from elevenlabs import ElevenLabs
        from elevenlabs.environment import ElevenLabsEnvironment
        from elevenlabs.types import OutputFormatOfTheGeneratedAudio6

        client = ElevenLabs(
            environment=ElevenLabsEnvironment.PRODUCTION,
        )
        client.text_to_dialogue.convert_with_timestamps(
            output_format="alaw_8000",
            enable_logging=True,
            inputs=[
                {
                    "text": "text",
                    "voice_id": "voice_id"
                }
            ],
            model_id="eleven_v3",
        )
        """

        Validator(
            OutputFormatOfTheGeneratedAudio6
        ).is_optional().is_nullable().validate(output_format, "output_format")
        Validator(bool).is_optional().is_nullable().validate(
            enable_logging, "enable_logging"
        )

        resolved_config = self._get_resolved_config(
            self._convert_with_timestamps_config, request_options
        )

        request_body = build_request_model(
            BodyTextToDialogueFullWithTimestamps,
            inputs=inputs,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "model_id": model_id,
                        "language_code": language_code,
                        "settings": settings,
                        "pronunciation_dictionary_locators": pronunciation_dictionary_locators,
                        "seed": seed,
                        "apply_text_normalization": apply_text_normalization,
                        "use_pvc_as_ivc": use_pvc_as_ivc,
                        "previous_request_ids": previous_request_ids,
                        "next_request_ids": next_request_ids,
                        "previous_text": previous_text,
                        "future_text": future_text,
                        "audio_effects": audio_effects,
                    }.items()
                    if v is not SENTINEL
                }
            ),
        )
        Validator(BodyTextToDialogueFullWithTimestamps).validate(
            request_body, "request_body"
        )
        serialized_request = (
            Serializer(
                f"{self._resolve_base_url(resolved_config) or ElevenLabsEnvironment.DEFAULT.url}/v1/text-to-dialogue/with-timestamps",
                [],
                resolved_config,
            )
            .add_header("xi-api-key", self._global_headers.get("xi-api-key"))
            .add_query("output_format", output_format)
            .add_query("enable_logging", enable_logging)
            .serialize()
            .set_method("POST")
            .set_body(request_body)
        )

        response, status, _ = self.send_request(serialized_request)
        return _typing_cast(
            AudioWithTimestampsAndVoiceSegmentsResponseModel,
            (
                None
                if response in (b"", "")
                else (
                    AudioWithTimestampsAndVoiceSegmentsResponseModel.model_validate(
                        response
                    )
                    if should_validate_response(resolved_config)
                    else construct_lenient(
                        AudioWithTimestampsAndVoiceSegmentsResponseModel, response
                    )
                )
            ),
        )

    @contextmanager
    def realtime(
        self,
        *,
        model_id: Optional[str] = None,
        output_format: Optional[str] = None,
        language_code: Optional[str] = None,
        sync_alignment: Optional[bool] = None,
        apply_text_normalization: Optional[
            TextToDialogueRealtimeApplyTextNormalization
        ] = None,
        seed: Optional[int] = None,
        enable_logging: Optional[bool] = None,
        request_options: Optional[RequestOptions] = None,
    ) -> Iterator["V1TextToDialogueStreamInputSocketClient"]:
        """
        Open a websocket connection to /v1/text-to-dialogue/stream-input.

        Yields a :class:`V1TextToDialogueStreamInputSocketClient` for the lifetime of the connection; the socket
        is closed when the context manager exits.
        """
        resolved_config = self._get_resolved_config(None, request_options)
        base_url = (
            self._resolve_base_url(resolved_config) or ElevenLabsEnvironment.DEFAULT.url
        )
        ws_url = websocket_url(base_url, "/v1/text-to-dialogue/stream-input")

        ws_url = (
            Serializer(ws_url)
            .add_channel_query("model_id", model_id)
            .add_channel_query("output_format", output_format)
            .add_channel_query("language_code", language_code)
            .add_channel_query("sync_alignment", sync_alignment)
            .add_channel_query("apply_text_normalization", apply_text_normalization)
            .add_channel_query("seed", seed)
            .add_channel_query("enable_logging", enable_logging)
            .serialize()
            .url
        )

        client_headers = merge_handshake_headers(
            (self._service_config or {}).get("additional_headers")
        )
        static_headers: dict[str, str] = {}
        for header in self._default_headers.get_headers():
            static_headers = merge_handshake_headers(
                static_headers, header.get_headers()
            )
        connect_headers = {}
        connect_headers.update((request_options or {}).get("additional_headers") or {})
        global_headers = {
            name: value
            for name, value in self._global_headers.items()
            if value is not None
        }
        identity_headers = {
            "X-Fern-Language": "Python",
            "X-Fern-Runtime": f"python/{_platform.python_version()}",
            "X-Fern-Platform": f"{_platform.system().lower()}/{_platform.release()}",
            "X-Fern-SDK-Name": "elevenlabs",
            "X-Fern-SDK-Version": "3.0.910",
            "User-Agent": "elevenlabs/3.0.910",
        }
        headers = merge_handshake_headers(
            identity_headers, global_headers, client_headers, static_headers
        )
        headers = merge_handshake_headers(headers, connect_headers)

        try:
            with websockets_sync_client.connect(
                ws_url, additional_headers=headers
            ) as protocol:
                yield V1TextToDialogueStreamInputSocketClient(websocket=protocol)
        except InvalidWebSocketUri as exc:
            raise ApiError(redact_url(str(exc))) from None
        except InvalidWebSocketStatus as exc:
            status_code = get_status_code(exc)
            if status_code == 401:
                raise ApiError(
                    status_code=status_code,
                    headers=dict(headers),
                    body="Websocket initialized with invalid credentials.",
                ) from exc
            raise ApiError(
                status_code=status_code,
                headers=dict(headers),
                body="Unexpected error when initializing websocket connection.",
            ) from exc


class RawTextToDialogueClient:
    """
    Raw-response client for TextToDialogueClient.

    Each method delegates to the matching :class:`TextToDialogueClient` method and wraps the result in
    an ``HttpResponse[T]`` so callers can read ``.data`` alongside ``.status_code`` and
    ``.headers``.
    """

    def __init__(self, client: TextToDialogueClient):
        self._client = client
        self._client_wrapper = client._client_wrapper

    def convert(
        self,
        *,
        inputs: List[DialogueInput],
        model_id: Optional[str] = SENTINEL,
        language_code: Union[str, None] = SENTINEL,
        settings: Union[ToDialogueSettingsResponseModel, None] = SENTINEL,
        previous_text: Union[str, None] = SENTINEL,
        future_text: Union[str, None] = SENTINEL,
        pronunciation_dictionary_locators: Union[
            List[PronunciationDictionaryVersionLocator], None
        ] = SENTINEL,
        seed: Union[int, None] = SENTINEL,
        apply_text_normalization: Optional[
            BodyTextToDialogueMultiVoiceV1TextToDialoguePostApplyTextNormalization
        ] = SENTINEL,
        use_pvc_as_ivc: Union[bool, None] = SENTINEL,
        previous_request_ids: Union[List[str], None] = SENTINEL,
        next_request_ids: Union[List[str], None] = SENTINEL,
        audio_effects: Optional[EffectsSpecInput] = SENTINEL,
        output_format: Union[OutputFormatOfTheGeneratedAudio5, None] = SENTINEL,
        enable_logging: Union[bool, None] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[Generator[bytes, None, None]]:
        _call_client = self._client._for_one_call()
        data = TextToDialogueClient.convert(
            _call_client,
            inputs=inputs,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "model_id": model_id,
                        "language_code": language_code,
                        "settings": settings,
                        "previous_text": previous_text,
                        "future_text": future_text,
                        "pronunciation_dictionary_locators": pronunciation_dictionary_locators,
                        "seed": seed,
                        "apply_text_normalization": apply_text_normalization,
                        "use_pvc_as_ivc": use_pvc_as_ivc,
                        "previous_request_ids": previous_request_ids,
                        "next_request_ids": next_request_ids,
                        "audio_effects": audio_effects,
                        "output_format": output_format,
                        "enable_logging": enable_logging,
                    }.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )
        return HttpResponse(
            data=data, response_source=lambda: _call_client._last_response
        )

    def stream(
        self,
        *,
        inputs: List[DialogueInput],
        model_id: Optional[str] = SENTINEL,
        language_code: Union[str, None] = SENTINEL,
        settings: Optional[ToDialogueSettingsResponseModel] = SENTINEL,
        previous_text: Union[str, None] = SENTINEL,
        future_text: Union[str, None] = SENTINEL,
        pronunciation_dictionary_locators: Union[
            List[PronunciationDictionaryVersionLocator], None
        ] = SENTINEL,
        seed: Union[int, None] = SENTINEL,
        apply_text_normalization: Optional[
            BodyTextToDialogueMultiVoiceStreamingV1TextToDialogueStreamPostApplyTextNormalization
        ] = SENTINEL,
        use_pvc_as_ivc: Union[bool, None] = SENTINEL,
        previous_request_ids: Union[List[str], None] = SENTINEL,
        next_request_ids: Union[List[str], None] = SENTINEL,
        audio_effects: Optional[EffectsSpecInput] = SENTINEL,
        output_format: Union[AllowedOutputFormats, None] = SENTINEL,
        enable_logging: Union[bool, None] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[Generator[bytes, None, None]]:
        _call_client = self._client._for_one_call()
        data = TextToDialogueClient.stream(
            _call_client,
            inputs=inputs,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "model_id": model_id,
                        "language_code": language_code,
                        "settings": settings,
                        "previous_text": previous_text,
                        "future_text": future_text,
                        "pronunciation_dictionary_locators": pronunciation_dictionary_locators,
                        "seed": seed,
                        "apply_text_normalization": apply_text_normalization,
                        "use_pvc_as_ivc": use_pvc_as_ivc,
                        "previous_request_ids": previous_request_ids,
                        "next_request_ids": next_request_ids,
                        "audio_effects": audio_effects,
                        "output_format": output_format,
                        "enable_logging": enable_logging,
                    }.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )
        return HttpResponse(
            data=data, response_source=lambda: _call_client._last_response
        )

    def stream_with_timestamps(
        self,
        *,
        inputs: List[DialogueInput],
        model_id: Optional[str] = SENTINEL,
        language_code: Union[str, None] = SENTINEL,
        settings: Optional[ToDialogueSettingsResponseModel] = SENTINEL,
        pronunciation_dictionary_locators: Union[
            List[PronunciationDictionaryVersionLocator], None
        ] = SENTINEL,
        seed: Union[int, None] = SENTINEL,
        apply_text_normalization: Optional[
            BodyTextToDialogueStreamWithTimestampsApplyTextNormalization
        ] = SENTINEL,
        use_pvc_as_ivc: Union[bool, None] = SENTINEL,
        previous_request_ids: Union[List[str], None] = SENTINEL,
        next_request_ids: Union[List[str], None] = SENTINEL,
        previous_text: Union[str, None] = SENTINEL,
        future_text: Union[str, None] = SENTINEL,
        audio_effects: Optional[EffectsSpecInput] = SENTINEL,
        output_format: Union[AllowedOutputFormats, None] = SENTINEL,
        enable_logging: Union[bool, None] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[
        Generator[
            StreamingAudioChunkWithTimestampsAndVoiceSegmentsResponseModel, None, None
        ]
    ]:
        _call_client = self._client._for_one_call()
        data = TextToDialogueClient.stream_with_timestamps(
            _call_client,
            inputs=inputs,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "model_id": model_id,
                        "language_code": language_code,
                        "settings": settings,
                        "pronunciation_dictionary_locators": pronunciation_dictionary_locators,
                        "seed": seed,
                        "apply_text_normalization": apply_text_normalization,
                        "use_pvc_as_ivc": use_pvc_as_ivc,
                        "previous_request_ids": previous_request_ids,
                        "next_request_ids": next_request_ids,
                        "previous_text": previous_text,
                        "future_text": future_text,
                        "audio_effects": audio_effects,
                        "output_format": output_format,
                        "enable_logging": enable_logging,
                    }.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )
        return HttpResponse(
            data=data, response_source=lambda: _call_client._last_response
        )

    def convert_with_timestamps(
        self,
        *,
        inputs: List[DialogueInput],
        model_id: Optional[str] = SENTINEL,
        language_code: Union[str, None] = SENTINEL,
        settings: Optional[ToDialogueSettingsResponseModel] = SENTINEL,
        pronunciation_dictionary_locators: Union[
            List[PronunciationDictionaryVersionLocator], None
        ] = SENTINEL,
        seed: Union[int, None] = SENTINEL,
        apply_text_normalization: Optional[
            BodyTextToDialogueFullWithTimestampsApplyTextNormalization
        ] = SENTINEL,
        use_pvc_as_ivc: Union[bool, None] = SENTINEL,
        previous_request_ids: Union[List[str], None] = SENTINEL,
        next_request_ids: Union[List[str], None] = SENTINEL,
        previous_text: Union[str, None] = SENTINEL,
        future_text: Union[str, None] = SENTINEL,
        audio_effects: Optional[EffectsSpecInput] = SENTINEL,
        output_format: Union[OutputFormatOfTheGeneratedAudio6, None] = SENTINEL,
        enable_logging: Union[bool, None] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[AudioWithTimestampsAndVoiceSegmentsResponseModel]:
        data = TextToDialogueClient.convert_with_timestamps(
            self._client,
            inputs=inputs,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "model_id": model_id,
                        "language_code": language_code,
                        "settings": settings,
                        "pronunciation_dictionary_locators": pronunciation_dictionary_locators,
                        "seed": seed,
                        "apply_text_normalization": apply_text_normalization,
                        "use_pvc_as_ivc": use_pvc_as_ivc,
                        "previous_request_ids": previous_request_ids,
                        "next_request_ids": next_request_ids,
                        "previous_text": previous_text,
                        "future_text": future_text,
                        "audio_effects": audio_effects,
                        "output_format": output_format,
                        "enable_logging": enable_logging,
                    }.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)

    @contextmanager
    def realtime(
        self,
        *,
        model_id: Optional[str] = None,
        output_format: Optional[str] = None,
        language_code: Optional[str] = None,
        sync_alignment: Optional[bool] = None,
        apply_text_normalization: Optional[
            TextToDialogueRealtimeApplyTextNormalization
        ] = None,
        seed: Optional[int] = None,
        enable_logging: Optional[bool] = None,
        request_options: Optional[RequestOptions] = None,
    ) -> Iterator["V1TextToDialogueStreamInputSocketClient"]:
        """
        Open a websocket connection to /v1/text-to-dialogue/stream-input, delegating to the client's connect.
        """
        with self._client.realtime(
            model_id=model_id,
            output_format=output_format,
            language_code=language_code,
            sync_alignment=sync_alignment,
            apply_text_normalization=apply_text_normalization,
            seed=seed,
            enable_logging=enable_logging,
            request_options=request_options,
        ) as socket:
            yield socket


class AsyncTextToDialogueClient(TextToDialogueClient):
    """
    Async wrapper for TextToDialogueClient. Mirrors the sync client's endpoints (awaitable) and, for a
    resource with sub-resources, its lazy child accessors (returning the async child clients).
    """

    @property
    def with_raw_response(self) -> "AsyncRawTextToDialogueClient":  # type: ignore[override]
        """
        Returns an async raw-response client whose methods mirror this resource but return
        ``HttpResponse[T]`` (parsed body plus the raw status code and headers).
        """
        return AsyncRawTextToDialogueClient(self)

    def convert(  # type: ignore[override]
        self,
        *,
        inputs: List[DialogueInput],
        model_id: Optional[str] = SENTINEL,
        language_code: Union[str, None] = SENTINEL,
        settings: Union[ToDialogueSettingsResponseModel, None] = SENTINEL,
        previous_text: Union[str, None] = SENTINEL,
        future_text: Union[str, None] = SENTINEL,
        pronunciation_dictionary_locators: Union[
            List[PronunciationDictionaryVersionLocator], None
        ] = SENTINEL,
        seed: Union[int, None] = SENTINEL,
        apply_text_normalization: Optional[
            BodyTextToDialogueMultiVoiceV1TextToDialoguePostApplyTextNormalization
        ] = SENTINEL,
        use_pvc_as_ivc: Union[bool, None] = SENTINEL,
        previous_request_ids: Union[List[str], None] = SENTINEL,
        next_request_ids: Union[List[str], None] = SENTINEL,
        audio_effects: Optional[EffectsSpecInput] = SENTINEL,
        output_format: Union[OutputFormatOfTheGeneratedAudio5, None] = SENTINEL,
        enable_logging: Union[bool, None] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> AsyncGenerator[bytes, None]:
        """
        Converts a list of text and voice ID pairs into speech (dialogue) and returns audio.

        Parameters
        ----------
        inputs : typing.Sequence[DialogueInput]
            A list of dialogue inputs, each containing text and a voice ID which will be converted into speech. The maximum number of unique voice IDs is 10. For reliable generation, keep the total character count across all `inputs[].text` values at or below 2,000 characters per request. Longer requests can terminate early in streaming responses or return a validation error.

        model_id : typing.Optional[str]
            Identifier of the model that will be used, you can query them using GET /v1/models. The model needs to have support for text to speech, you can check this using the can_do_text_to_speech property.

        language_code : typing.Optional[str]
            Language code (ISO 639-1) used to enforce a language for the model and text normalization. If the model does not support the provided language code, it will be ignored. This parameter is not supported for multilingual_v2 models.

        settings : typing.Optional[ToDialogueSettingsResponseModel]
            Settings controlling the dialogue generation.

        previous_text : typing.Optional[str]
            The text that comes immediately before this generation, used to condition the model for prosodic continuity. A maximum of 100 characters can be sent. Not supported by every model.

        future_text : typing.Optional[str]
            The text that comes immediately after this generation, used to condition the model for prosodic continuity. A maximum of 100 characters can be sent. Not supported by every model.

        pronunciation_dictionary_locators : typing.Optional[typing.Sequence[PronunciationDictionaryVersionLocator]]
            A list of pronunciation dictionary locators (id, version_id) to be applied to the text. They will be applied in order. You may have up to 3 locators per request

        seed : typing.Optional[int]
            If specified, our system will make a best effort to sample deterministically, such that repeated requests with the same seed and parameters should return the same result. Determinism is not guaranteed. Must be integer between 0 and 4294967295.

        apply_text_normalization : typing.Optional[BodyTextToDialogueMultiVoiceV1TextToDialoguePostApplyTextNormalization]
            This parameter controls text normalization with three modes: 'auto', 'on', and 'off'. When set to 'auto', the system will automatically decide whether to apply text normalization (e.g., spelling out numbers). With 'on', text normalization will always be applied, while with 'off', it will be skipped.

        use_pvc_as_ivc : typing.Optional[bool]
            Whether to use the IVC version of a professional voice. This may improve expressiveness and reduce latency.

        previous_request_ids : typing.Optional[typing.Sequence[str]]
            A list of request_ids of dialogue generations that came before this one. Used to condition the model for continuity when splitting a large task into multiple requests. A maximum of 3 request_ids can be sent. The last request_id is the audio which is closest to the current request. Not supported by every model.

        next_request_ids : typing.Optional[typing.Sequence[str]]
            A list of request_ids of dialogue generations that come after this one. Useful for maintaining continuity when regenerating a clip in the middle of a sequence. A maximum of 3 request_ids can be sent. The first request_id is the audio which is closest to the current request. Not supported by every model.

        audio_effects : typing.Optional[EffectsSpecInput]
            Audio effects applied to the generated audio. Unknown IDs return 404 with `param` naming the field. Reverb (`environment_id` with `send_level` above 0) and a non-zero `pan` produce stereo audio and are rejected with 400 for `ulaw_*`, `alaw_*`, and `pcm_*` output formats. Effects don't change the cost of the request.

        output_format : typing.Optional[OutputFormatOfTheGeneratedAudio5]
            Output format of the generated audio. Formatted as codec_sample_rate_bitrate. So an mp3 with 22.05kHz sample rate at 32kbs is represented as mp3_22050_32. MP3 with 192kbps bitrate requires you to be subscribed to Creator tier or above. PCM and WAV formats with 44.1kHz sample rate requires you to be subscribed to Pro tier or above. Note that the μ-law format (sometimes written mu-law, often approximated as u-law) is commonly used for Twilio audio inputs.

        enable_logging : typing.Optional[bool]
            When enable_logging is set to false zero retention mode will be used for the request. This will mean history features are unavailable for this request, including request stitching. Zero retention mode may only be used by enterprise customers.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.AsyncIterator[bytes]
            The generated audio file

        Examples
        --------
        import asyncio

        from elevenlabs import AsyncElevenLabs
        from elevenlabs.environment import ElevenLabsEnvironment
        from elevenlabs.types import OutputFormatOfTheGeneratedAudio5

        client = AsyncElevenLabs(
            environment=ElevenLabsEnvironment.PRODUCTION,
        )


        async def main() -> None:
            async for chunk in client.text_to_dialogue.convert(
                output_format="alaw_8000",
                enable_logging=True,
                inputs=[
                    {
                        "text": "[giggling] Knock knock",
                        "voice_id": "JBFqnCBsd6RMkjVDRZzb"
                    },
                    {
                        "text": "[curious] Who is there?",
                        "voice_id": "Aw4FAjKCGjjNkVhN1Xmq"
                    }
                ],
            ):
                print(chunk)


        asyncio.run(main())
        """
        sync_generator = super().convert(
            inputs=inputs,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "model_id": model_id,
                        "language_code": language_code,
                        "settings": settings,
                        "previous_text": previous_text,
                        "future_text": future_text,
                        "pronunciation_dictionary_locators": pronunciation_dictionary_locators,
                        "seed": seed,
                        "apply_text_normalization": apply_text_normalization,
                        "use_pvc_as_ivc": use_pvc_as_ivc,
                        "previous_request_ids": previous_request_ids,
                        "next_request_ids": next_request_ids,
                        "audio_effects": audio_effects,
                        "output_format": output_format,
                        "enable_logging": enable_logging,
                    }.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )

        async def async_generator():
            exhausted = object()
            closing = threading.Event()

            def pull():
                try:
                    return next(sync_generator, exhausted)
                finally:
                    if closing.is_set():
                        sync_generator.close()

            try:
                while True:
                    item = await asyncio.to_thread(pull)
                    if item is exhausted:
                        return
                    yield item
            finally:
                closing.set()
                try:
                    sync_generator.close()
                except ValueError as error:
                    if "already executing" not in str(error):
                        raise

        return async_generator()

    def stream(  # type: ignore[override]
        self,
        *,
        inputs: List[DialogueInput],
        model_id: Optional[str] = SENTINEL,
        language_code: Union[str, None] = SENTINEL,
        settings: Optional[ToDialogueSettingsResponseModel] = SENTINEL,
        previous_text: Union[str, None] = SENTINEL,
        future_text: Union[str, None] = SENTINEL,
        pronunciation_dictionary_locators: Union[
            List[PronunciationDictionaryVersionLocator], None
        ] = SENTINEL,
        seed: Union[int, None] = SENTINEL,
        apply_text_normalization: Optional[
            BodyTextToDialogueMultiVoiceStreamingV1TextToDialogueStreamPostApplyTextNormalization
        ] = SENTINEL,
        use_pvc_as_ivc: Union[bool, None] = SENTINEL,
        previous_request_ids: Union[List[str], None] = SENTINEL,
        next_request_ids: Union[List[str], None] = SENTINEL,
        audio_effects: Optional[EffectsSpecInput] = SENTINEL,
        output_format: Union[AllowedOutputFormats, None] = SENTINEL,
        enable_logging: Union[bool, None] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> AsyncGenerator[bytes, None]:
        """
        Converts a list of text and voice ID pairs into speech (dialogue) and returns an audio stream.

        Parameters
        ----------
        inputs : typing.Sequence[DialogueInput]
            A list of dialogue inputs, each containing text and a voice ID which will be converted into speech. The maximum number of unique voice IDs is 10. For reliable generation, keep the total character count across all `inputs[].text` values at or below 2,000 characters per request. Longer requests can terminate early in streaming responses or return a validation error.

        model_id : typing.Optional[str]
            Identifier of the model that will be used, you can query them using GET /v1/models. The model needs to have support for text to speech, you can check this using the can_do_text_to_speech property.

        language_code : typing.Optional[str]
            Language code (ISO 639-1) used to enforce a language for the model and text normalization. If the model does not support the provided language code, it will be ignored. This parameter is not supported for multilingual_v2 models.

        settings : typing.Optional[ToDialogueSettingsResponseModel]
            Settings controlling the dialogue generation.

        previous_text : typing.Optional[str]
            The text that comes immediately before this generation, used to condition the model for prosodic continuity. A maximum of 100 characters can be sent. Not supported by every model.

        future_text : typing.Optional[str]
            The text that comes immediately after this generation, used to condition the model for prosodic continuity. A maximum of 100 characters can be sent. Not supported by every model.

        pronunciation_dictionary_locators : typing.Optional[typing.Sequence[PronunciationDictionaryVersionLocator]]
            A list of pronunciation dictionary locators (id, version_id) to be applied to the text. They will be applied in order. You may have up to 3 locators per request

        seed : typing.Optional[int]
            If specified, our system will make a best effort to sample deterministically, such that repeated requests with the same seed and parameters should return the same result. Determinism is not guaranteed. Must be integer between 0 and 4294967295.

        apply_text_normalization : typing.Optional[BodyTextToDialogueMultiVoiceStreamingV1TextToDialogueStreamPostApplyTextNormalization]
            This parameter controls text normalization with three modes: 'auto', 'on', and 'off'. When set to 'auto', the system will automatically decide whether to apply text normalization (e.g., spelling out numbers). With 'on', text normalization will always be applied, while with 'off', it will be skipped.

        use_pvc_as_ivc : typing.Optional[bool]
            Whether to use the IVC version of a professional voice. This may improve expressiveness and reduce latency.

        previous_request_ids : typing.Optional[typing.Sequence[str]]
            A list of request_ids of dialogue generations that came before this one. Used to condition the model for continuity when splitting a large task into multiple requests. A maximum of 3 request_ids can be sent. The last request_id is the audio which is closest to the current request. Not supported by every model.

        next_request_ids : typing.Optional[typing.Sequence[str]]
            A list of request_ids of dialogue generations that come after this one. Useful for maintaining continuity when regenerating a clip in the middle of a sequence. A maximum of 3 request_ids can be sent. The first request_id is the audio which is closest to the current request. Not supported by every model.

        audio_effects : typing.Optional[EffectsSpecInput]
            Audio effects applied to the generated audio. Unknown IDs return 404 with `param` naming the field. Reverb (`environment_id` with `send_level` above 0) and a non-zero `pan` produce stereo audio and are rejected with 400 for `ulaw_*`, `alaw_*`, and `pcm_*` output formats. Effects don't change the cost of the request.

        output_format : typing.Optional[AllowedOutputFormats]
            Output format of the generated audio. Formatted as codec_sample_rate_bitrate. So an mp3 with 22.05kHz sample rate at 32kbs is represented as mp3_22050_32. MP3 with 192kbps bitrate requires you to be subscribed to Creator tier or above. PCM with 44.1kHz sample rate requires you to be subscribed to Pro tier or above. Note that the μ-law format (sometimes written mu-law, often approximated as u-law) is commonly used for Twilio audio inputs.

        enable_logging : typing.Optional[bool]
            When enable_logging is set to false zero retention mode will be used for the request. This will mean history features are unavailable for this request, including request stitching. Zero retention mode may only be used by enterprise customers.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.AsyncIterator[bytes]
            Streaming audio data

        Examples
        --------
        import asyncio

        from elevenlabs import AsyncElevenLabs
        from elevenlabs.environment import ElevenLabsEnvironment
        from elevenlabs.types import AllowedOutputFormats

        client = AsyncElevenLabs(
            environment=ElevenLabsEnvironment.PRODUCTION,
        )


        async def main() -> None:
            async for chunk in client.text_to_dialogue.stream(
                output_format="mp3_22050_32",
                enable_logging=True,
                inputs=[
                    {
                        "text": "[giggling] Knock knock",
                        "voice_id": "JBFqnCBsd6RMkjVDRZzb"
                    },
                    {
                        "text": "[curious] Who is there?",
                        "voice_id": "Aw4FAjKCGjjNkVhN1Xmq"
                    }
                ],
            ):
                print(chunk)


        asyncio.run(main())
        """
        sync_generator = super().stream(
            inputs=inputs,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "model_id": model_id,
                        "language_code": language_code,
                        "settings": settings,
                        "previous_text": previous_text,
                        "future_text": future_text,
                        "pronunciation_dictionary_locators": pronunciation_dictionary_locators,
                        "seed": seed,
                        "apply_text_normalization": apply_text_normalization,
                        "use_pvc_as_ivc": use_pvc_as_ivc,
                        "previous_request_ids": previous_request_ids,
                        "next_request_ids": next_request_ids,
                        "audio_effects": audio_effects,
                        "output_format": output_format,
                        "enable_logging": enable_logging,
                    }.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )

        async def async_generator():
            exhausted = object()
            closing = threading.Event()

            def pull():
                try:
                    return next(sync_generator, exhausted)
                finally:
                    if closing.is_set():
                        sync_generator.close()

            try:
                while True:
                    item = await asyncio.to_thread(pull)
                    if item is exhausted:
                        return
                    yield item
            finally:
                closing.set()
                try:
                    sync_generator.close()
                except ValueError as error:
                    if "already executing" not in str(error):
                        raise

        return async_generator()

    def stream_with_timestamps(  # type: ignore[override]
        self,
        *,
        inputs: List[DialogueInput],
        model_id: Optional[str] = SENTINEL,
        language_code: Union[str, None] = SENTINEL,
        settings: Optional[ToDialogueSettingsResponseModel] = SENTINEL,
        pronunciation_dictionary_locators: Union[
            List[PronunciationDictionaryVersionLocator], None
        ] = SENTINEL,
        seed: Union[int, None] = SENTINEL,
        apply_text_normalization: Optional[
            BodyTextToDialogueStreamWithTimestampsApplyTextNormalization
        ] = SENTINEL,
        use_pvc_as_ivc: Union[bool, None] = SENTINEL,
        previous_request_ids: Union[List[str], None] = SENTINEL,
        next_request_ids: Union[List[str], None] = SENTINEL,
        previous_text: Union[str, None] = SENTINEL,
        future_text: Union[str, None] = SENTINEL,
        audio_effects: Optional[EffectsSpecInput] = SENTINEL,
        output_format: Union[AllowedOutputFormats, None] = SENTINEL,
        enable_logging: Union[bool, None] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> AsyncGenerator[
        StreamingAudioChunkWithTimestampsAndVoiceSegmentsResponseModel, None
    ]:
        """
        Converts a list of text and voice ID pairs into speech (dialogue) and returns a stream of JSON blobs containing audio as a base64 encoded string and timestamps

        Parameters
        ----------
        inputs : typing.Sequence[DialogueInput]
            A list of dialogue inputs, each containing text and a voice ID which will be converted into speech. The maximum number of unique voice IDs is 10. For reliable generation, keep the total character count across all `inputs[].text` values at or below 2,000 characters per request. Longer requests can terminate early in streaming responses or return a validation error.

        model_id : typing.Optional[str]
            Identifier of the model that will be used, you can query them using GET /v1/models. The model needs to have support for text to speech, you can check this using the can_do_text_to_speech property.

        language_code : typing.Optional[str]
            Language code (ISO 639-1) used to enforce a language for the model and text normalization. If the model does not support the provided language code, it will be ignored. This parameter is not supported for multilingual_v2 models.

        settings : typing.Optional[ToDialogueSettingsResponseModel]
            Settings controlling the dialogue generation.

        pronunciation_dictionary_locators : typing.Optional[typing.Sequence[PronunciationDictionaryVersionLocator]]
            A list of pronunciation dictionary locators (id, version_id) to be applied to the text. They will be applied in order. You may have up to 3 locators per request

        seed : typing.Optional[int]
            If specified, our system will make a best effort to sample deterministically, such that repeated requests with the same seed and parameters should return the same result. Determinism is not guaranteed. Must be integer between 0 and 4294967295.

        apply_text_normalization : typing.Optional[BodyTextToDialogueStreamWithTimestampsApplyTextNormalization]
            This parameter controls text normalization with three modes: 'auto', 'on', and 'off'. When set to 'auto', the system will automatically decide whether to apply text normalization (e.g., spelling out numbers). With 'on', text normalization will always be applied, while with 'off', it will be skipped.

        use_pvc_as_ivc : typing.Optional[bool]
            Whether to use the IVC version of a professional voice. This may improve expressiveness and reduce latency.

        previous_request_ids : typing.Optional[typing.Sequence[str]]
            A list of request_ids of dialogue generations that came before this one. Used to condition the model for continuity when splitting a large task into multiple requests. A maximum of 3 request_ids can be sent. The last request_id is the audio which is closest to the current request. Not supported by every model.

        next_request_ids : typing.Optional[typing.Sequence[str]]
            A list of request_ids of dialogue generations that come after this one. Useful for maintaining continuity when regenerating a clip in the middle of a sequence. A maximum of 3 request_ids can be sent. The first request_id is the audio which is closest to the current request. Not supported by every model.

        previous_text : typing.Optional[str]
            The text that comes immediately before this generation, used to condition the model for prosodic continuity. A maximum of 100 characters can be sent. Not supported by every model.

        future_text : typing.Optional[str]
            The text that comes immediately after this generation, used to condition the model for prosodic continuity. A maximum of 100 characters can be sent. Not supported by every model.

        audio_effects : typing.Optional[EffectsSpecInput]
            Audio effects applied to the generated audio. Unknown IDs return 404 with `param` naming the field. Reverb (`environment_id` with `send_level` above 0) and a non-zero `pan` produce stereo audio and are rejected with 400 for `ulaw_*`, `alaw_*`, and `pcm_*` output formats. Effects don't change the cost of the request.

        output_format : typing.Optional[AllowedOutputFormats]
            Output format of the generated audio. Formatted as codec_sample_rate_bitrate. So an mp3 with 22.05kHz sample rate at 32kbs is represented as mp3_22050_32. MP3 with 192kbps bitrate requires you to be subscribed to Creator tier or above. PCM with 44.1kHz sample rate requires you to be subscribed to Pro tier or above. Note that the μ-law format (sometimes written mu-law, often approximated as u-law) is commonly used for Twilio audio inputs.

        enable_logging : typing.Optional[bool]
            When enable_logging is set to false zero retention mode will be used for the request. This will mean history features are unavailable for this request, including request stitching. Zero retention mode may only be used by enterprise customers.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.AsyncIterator[StreamingAudioChunkWithTimestampsAndVoiceSegmentsResponseModel]
            Stream of transcription chunks

        Examples
        --------
        import asyncio

        from elevenlabs import AsyncElevenLabs
        from elevenlabs.environment import ElevenLabsEnvironment
        from elevenlabs.types import AllowedOutputFormats

        client = AsyncElevenLabs(
            environment=ElevenLabsEnvironment.PRODUCTION,
        )


        async def main() -> None:
            async for chunk in client.text_to_dialogue.stream_with_timestamps(
                output_format="mp3_22050_32",
                enable_logging=True,
                inputs=[
                    {
                        "text": "text",
                        "voice_id": "voice_id"
                    }
                ],
                model_id="eleven_v3",
            ):
                print(chunk)


        asyncio.run(main())
        """
        sync_generator = super().stream_with_timestamps(
            inputs=inputs,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "model_id": model_id,
                        "language_code": language_code,
                        "settings": settings,
                        "pronunciation_dictionary_locators": pronunciation_dictionary_locators,
                        "seed": seed,
                        "apply_text_normalization": apply_text_normalization,
                        "use_pvc_as_ivc": use_pvc_as_ivc,
                        "previous_request_ids": previous_request_ids,
                        "next_request_ids": next_request_ids,
                        "previous_text": previous_text,
                        "future_text": future_text,
                        "audio_effects": audio_effects,
                        "output_format": output_format,
                        "enable_logging": enable_logging,
                    }.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )

        async def async_generator():
            exhausted = object()
            closing = threading.Event()

            def pull():
                try:
                    return next(sync_generator, exhausted)
                finally:
                    if closing.is_set():
                        sync_generator.close()

            try:
                while True:
                    item = await asyncio.to_thread(pull)
                    if item is exhausted:
                        return
                    yield item
            finally:
                closing.set()
                try:
                    sync_generator.close()
                except ValueError as error:
                    if "already executing" not in str(error):
                        raise

        return async_generator()

    def convert_with_timestamps(  # type: ignore[override]
        self,
        *,
        inputs: List[DialogueInput],
        model_id: Optional[str] = SENTINEL,
        language_code: Union[str, None] = SENTINEL,
        settings: Optional[ToDialogueSettingsResponseModel] = SENTINEL,
        pronunciation_dictionary_locators: Union[
            List[PronunciationDictionaryVersionLocator], None
        ] = SENTINEL,
        seed: Union[int, None] = SENTINEL,
        apply_text_normalization: Optional[
            BodyTextToDialogueFullWithTimestampsApplyTextNormalization
        ] = SENTINEL,
        use_pvc_as_ivc: Union[bool, None] = SENTINEL,
        previous_request_ids: Union[List[str], None] = SENTINEL,
        next_request_ids: Union[List[str], None] = SENTINEL,
        previous_text: Union[str, None] = SENTINEL,
        future_text: Union[str, None] = SENTINEL,
        audio_effects: Optional[EffectsSpecInput] = SENTINEL,
        output_format: Union[OutputFormatOfTheGeneratedAudio6, None] = SENTINEL,
        enable_logging: Union[bool, None] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> Awaitable[AudioWithTimestampsAndVoiceSegmentsResponseModel]:
        """
        Generate dialogue from text with precise character-level timing information for audio-text synchronization.

        Parameters
        ----------
        inputs : typing.Sequence[DialogueInput]
            A list of dialogue inputs, each containing text and a voice ID which will be converted into speech. The maximum number of unique voice IDs is 10. For reliable generation, keep the total character count across all `inputs[].text` values at or below 2,000 characters per request. Longer requests can terminate early in streaming responses or return a validation error.

        model_id : typing.Optional[str]
            Identifier of the model that will be used, you can query them using GET /v1/models. The model needs to have support for text to speech, you can check this using the can_do_text_to_speech property.

        language_code : typing.Optional[str]
            Language code (ISO 639-1) used to enforce a language for the model and text normalization. If the model does not support the provided language code, it will be ignored. This parameter is not supported for multilingual_v2 models.

        settings : typing.Optional[ToDialogueSettingsResponseModel]
            Settings controlling the dialogue generation.

        pronunciation_dictionary_locators : typing.Optional[typing.Sequence[PronunciationDictionaryVersionLocator]]
            A list of pronunciation dictionary locators (id, version_id) to be applied to the text. They will be applied in order. You may have up to 3 locators per request

        seed : typing.Optional[int]
            If specified, our system will make a best effort to sample deterministically, such that repeated requests with the same seed and parameters should return the same result. Determinism is not guaranteed. Must be integer between 0 and 4294967295.

        apply_text_normalization : typing.Optional[BodyTextToDialogueFullWithTimestampsApplyTextNormalization]
            This parameter controls text normalization with three modes: 'auto', 'on', and 'off'. When set to 'auto', the system will automatically decide whether to apply text normalization (e.g., spelling out numbers). With 'on', text normalization will always be applied, while with 'off', it will be skipped.

        use_pvc_as_ivc : typing.Optional[bool]
            Whether to use the IVC version of a professional voice. This may improve expressiveness and reduce latency.

        previous_request_ids : typing.Optional[typing.Sequence[str]]
            A list of request_ids of dialogue generations that came before this one. Used to condition the model for continuity when splitting a large task into multiple requests. A maximum of 3 request_ids can be sent. The last request_id is the audio which is closest to the current request. Not supported by every model.

        next_request_ids : typing.Optional[typing.Sequence[str]]
            A list of request_ids of dialogue generations that come after this one. Useful for maintaining continuity when regenerating a clip in the middle of a sequence. A maximum of 3 request_ids can be sent. The first request_id is the audio which is closest to the current request. Not supported by every model.

        previous_text : typing.Optional[str]
            The text that comes immediately before this generation, used to condition the model for prosodic continuity. A maximum of 100 characters can be sent. Not supported by every model.

        future_text : typing.Optional[str]
            The text that comes immediately after this generation, used to condition the model for prosodic continuity. A maximum of 100 characters can be sent. Not supported by every model.

        audio_effects : typing.Optional[EffectsSpecInput]
            Audio effects applied to the generated audio. Unknown IDs return 404 with `param` naming the field. Reverb (`environment_id` with `send_level` above 0) and a non-zero `pan` produce stereo audio and are rejected with 400 for `ulaw_*`, `alaw_*`, and `pcm_*` output formats. Effects don't change the cost of the request.

        output_format : typing.Optional[OutputFormatOfTheGeneratedAudio6]
            Output format of the generated audio. Formatted as codec_sample_rate_bitrate. So an mp3 with 22.05kHz sample rate at 32kbs is represented as mp3_22050_32. MP3 with 192kbps bitrate requires you to be subscribed to Creator tier or above. PCM and WAV formats with 44.1kHz sample rate requires you to be subscribed to Pro tier or above. Note that the μ-law format (sometimes written mu-law, often approximated as u-law) is commonly used for Twilio audio inputs.

        enable_logging : typing.Optional[bool]
            When enable_logging is set to false zero retention mode will be used for the request. This will mean history features are unavailable for this request, including request stitching. Zero retention mode may only be used by enterprise customers.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AudioWithTimestampsAndVoiceSegmentsResponseModel
            Successful Response

        Examples
        --------
        import asyncio

        from elevenlabs import AsyncElevenLabs
        from elevenlabs.environment import ElevenLabsEnvironment
        from elevenlabs.types import OutputFormatOfTheGeneratedAudio6

        client = AsyncElevenLabs(
            environment=ElevenLabsEnvironment.PRODUCTION,
        )


        async def main() -> None:
            await client.text_to_dialogue.convert_with_timestamps(
                output_format="alaw_8000",
                enable_logging=True,
                inputs=[
                    {
                        "text": "text",
                        "voice_id": "voice_id"
                    }
                ],
                model_id="eleven_v3",
            )


        asyncio.run(main())
        """
        return to_async(super().convert_with_timestamps)(
            inputs=inputs,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "model_id": model_id,
                        "language_code": language_code,
                        "settings": settings,
                        "pronunciation_dictionary_locators": pronunciation_dictionary_locators,
                        "seed": seed,
                        "apply_text_normalization": apply_text_normalization,
                        "use_pvc_as_ivc": use_pvc_as_ivc,
                        "previous_request_ids": previous_request_ids,
                        "next_request_ids": next_request_ids,
                        "previous_text": previous_text,
                        "future_text": future_text,
                        "audio_effects": audio_effects,
                        "output_format": output_format,
                        "enable_logging": enable_logging,
                    }.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )

    @asynccontextmanager
    async def realtime(  # type: ignore[override]
        self,
        *,
        model_id: Optional[str] = None,
        output_format: Optional[str] = None,
        language_code: Optional[str] = None,
        sync_alignment: Optional[bool] = None,
        apply_text_normalization: Optional[
            TextToDialogueRealtimeApplyTextNormalization
        ] = None,
        seed: Optional[int] = None,
        enable_logging: Optional[bool] = None,
        request_options: Optional[RequestOptions] = None,
    ) -> AsyncIterator["AsyncV1TextToDialogueStreamInputSocketClient"]:
        """
        Open a websocket connection to /v1/text-to-dialogue/stream-input.
        """
        resolved_config = self._get_resolved_config(None, request_options)
        base_url = (
            self._resolve_base_url(resolved_config) or ElevenLabsEnvironment.DEFAULT.url
        )
        ws_url = websocket_url(base_url, "/v1/text-to-dialogue/stream-input")

        ws_url = (
            Serializer(ws_url)
            .add_channel_query("model_id", model_id)
            .add_channel_query("output_format", output_format)
            .add_channel_query("language_code", language_code)
            .add_channel_query("sync_alignment", sync_alignment)
            .add_channel_query("apply_text_normalization", apply_text_normalization)
            .add_channel_query("seed", seed)
            .add_channel_query("enable_logging", enable_logging)
            .serialize()
            .url
        )

        client_headers = merge_handshake_headers(
            (self._service_config or {}).get("additional_headers")
        )
        static_headers: dict[str, str] = {}
        for header in self._default_headers.get_headers():
            static_headers = merge_handshake_headers(
                static_headers, header.get_headers()
            )
        connect_headers = {}
        connect_headers.update((request_options or {}).get("additional_headers") or {})
        global_headers = {
            name: value
            for name, value in self._global_headers.items()
            if value is not None
        }
        identity_headers = {
            "X-Fern-Language": "Python",
            "X-Fern-Runtime": f"python/{_platform.python_version()}",
            "X-Fern-Platform": f"{_platform.system().lower()}/{_platform.release()}",
            "X-Fern-SDK-Name": "elevenlabs",
            "X-Fern-SDK-Version": "3.0.910",
            "User-Agent": "elevenlabs/3.0.910",
        }
        headers = merge_handshake_headers(
            identity_headers, global_headers, client_headers, static_headers
        )
        headers = merge_handshake_headers(headers, connect_headers)

        try:
            async with async_websocket_connect(ws_url, headers=headers) as protocol:
                yield AsyncV1TextToDialogueStreamInputSocketClient(websocket=protocol)
        except InvalidWebSocketUri as exc:
            raise ApiError(redact_url(str(exc))) from None
        except InvalidWebSocketStatus as exc:
            status_code = get_status_code(exc)
            if status_code == 401:
                raise ApiError(
                    status_code=status_code,
                    headers=dict(headers),
                    body="Websocket initialized with invalid credentials.",
                ) from exc
            raise ApiError(
                status_code=status_code,
                headers=dict(headers),
                body="Unexpected error when initializing websocket connection.",
            ) from exc


class AsyncRawTextToDialogueClient:
    """
    Async raw-response client for AsyncTextToDialogueClient.
    """

    def __init__(self, client: AsyncTextToDialogueClient):
        self._client = client
        self._client_wrapper = client._client_wrapper

    def convert(
        self,
        *,
        inputs: List[DialogueInput],
        model_id: Optional[str] = SENTINEL,
        language_code: Union[str, None] = SENTINEL,
        settings: Union[ToDialogueSettingsResponseModel, None] = SENTINEL,
        previous_text: Union[str, None] = SENTINEL,
        future_text: Union[str, None] = SENTINEL,
        pronunciation_dictionary_locators: Union[
            List[PronunciationDictionaryVersionLocator], None
        ] = SENTINEL,
        seed: Union[int, None] = SENTINEL,
        apply_text_normalization: Optional[
            BodyTextToDialogueMultiVoiceV1TextToDialoguePostApplyTextNormalization
        ] = SENTINEL,
        use_pvc_as_ivc: Union[bool, None] = SENTINEL,
        previous_request_ids: Union[List[str], None] = SENTINEL,
        next_request_ids: Union[List[str], None] = SENTINEL,
        audio_effects: Optional[EffectsSpecInput] = SENTINEL,
        output_format: Union[OutputFormatOfTheGeneratedAudio5, None] = SENTINEL,
        enable_logging: Union[bool, None] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[AsyncGenerator[bytes, None]]:
        _call_client = self._client._for_one_call()
        data = AsyncTextToDialogueClient.convert(
            _call_client,
            inputs=inputs,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "model_id": model_id,
                        "language_code": language_code,
                        "settings": settings,
                        "previous_text": previous_text,
                        "future_text": future_text,
                        "pronunciation_dictionary_locators": pronunciation_dictionary_locators,
                        "seed": seed,
                        "apply_text_normalization": apply_text_normalization,
                        "use_pvc_as_ivc": use_pvc_as_ivc,
                        "previous_request_ids": previous_request_ids,
                        "next_request_ids": next_request_ids,
                        "audio_effects": audio_effects,
                        "output_format": output_format,
                        "enable_logging": enable_logging,
                    }.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )
        return HttpResponse(
            data=data, response_source=lambda: _call_client._last_response
        )

    def stream(
        self,
        *,
        inputs: List[DialogueInput],
        model_id: Optional[str] = SENTINEL,
        language_code: Union[str, None] = SENTINEL,
        settings: Optional[ToDialogueSettingsResponseModel] = SENTINEL,
        previous_text: Union[str, None] = SENTINEL,
        future_text: Union[str, None] = SENTINEL,
        pronunciation_dictionary_locators: Union[
            List[PronunciationDictionaryVersionLocator], None
        ] = SENTINEL,
        seed: Union[int, None] = SENTINEL,
        apply_text_normalization: Optional[
            BodyTextToDialogueMultiVoiceStreamingV1TextToDialogueStreamPostApplyTextNormalization
        ] = SENTINEL,
        use_pvc_as_ivc: Union[bool, None] = SENTINEL,
        previous_request_ids: Union[List[str], None] = SENTINEL,
        next_request_ids: Union[List[str], None] = SENTINEL,
        audio_effects: Optional[EffectsSpecInput] = SENTINEL,
        output_format: Union[AllowedOutputFormats, None] = SENTINEL,
        enable_logging: Union[bool, None] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[AsyncGenerator[bytes, None]]:
        _call_client = self._client._for_one_call()
        data = AsyncTextToDialogueClient.stream(
            _call_client,
            inputs=inputs,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "model_id": model_id,
                        "language_code": language_code,
                        "settings": settings,
                        "previous_text": previous_text,
                        "future_text": future_text,
                        "pronunciation_dictionary_locators": pronunciation_dictionary_locators,
                        "seed": seed,
                        "apply_text_normalization": apply_text_normalization,
                        "use_pvc_as_ivc": use_pvc_as_ivc,
                        "previous_request_ids": previous_request_ids,
                        "next_request_ids": next_request_ids,
                        "audio_effects": audio_effects,
                        "output_format": output_format,
                        "enable_logging": enable_logging,
                    }.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )
        return HttpResponse(
            data=data, response_source=lambda: _call_client._last_response
        )

    def stream_with_timestamps(
        self,
        *,
        inputs: List[DialogueInput],
        model_id: Optional[str] = SENTINEL,
        language_code: Union[str, None] = SENTINEL,
        settings: Optional[ToDialogueSettingsResponseModel] = SENTINEL,
        pronunciation_dictionary_locators: Union[
            List[PronunciationDictionaryVersionLocator], None
        ] = SENTINEL,
        seed: Union[int, None] = SENTINEL,
        apply_text_normalization: Optional[
            BodyTextToDialogueStreamWithTimestampsApplyTextNormalization
        ] = SENTINEL,
        use_pvc_as_ivc: Union[bool, None] = SENTINEL,
        previous_request_ids: Union[List[str], None] = SENTINEL,
        next_request_ids: Union[List[str], None] = SENTINEL,
        previous_text: Union[str, None] = SENTINEL,
        future_text: Union[str, None] = SENTINEL,
        audio_effects: Optional[EffectsSpecInput] = SENTINEL,
        output_format: Union[AllowedOutputFormats, None] = SENTINEL,
        enable_logging: Union[bool, None] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[
        AsyncGenerator[
            StreamingAudioChunkWithTimestampsAndVoiceSegmentsResponseModel, None
        ]
    ]:
        _call_client = self._client._for_one_call()
        data = AsyncTextToDialogueClient.stream_with_timestamps(
            _call_client,
            inputs=inputs,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "model_id": model_id,
                        "language_code": language_code,
                        "settings": settings,
                        "pronunciation_dictionary_locators": pronunciation_dictionary_locators,
                        "seed": seed,
                        "apply_text_normalization": apply_text_normalization,
                        "use_pvc_as_ivc": use_pvc_as_ivc,
                        "previous_request_ids": previous_request_ids,
                        "next_request_ids": next_request_ids,
                        "previous_text": previous_text,
                        "future_text": future_text,
                        "audio_effects": audio_effects,
                        "output_format": output_format,
                        "enable_logging": enable_logging,
                    }.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )
        return HttpResponse(
            data=data, response_source=lambda: _call_client._last_response
        )

    async def convert_with_timestamps(
        self,
        *,
        inputs: List[DialogueInput],
        model_id: Optional[str] = SENTINEL,
        language_code: Union[str, None] = SENTINEL,
        settings: Optional[ToDialogueSettingsResponseModel] = SENTINEL,
        pronunciation_dictionary_locators: Union[
            List[PronunciationDictionaryVersionLocator], None
        ] = SENTINEL,
        seed: Union[int, None] = SENTINEL,
        apply_text_normalization: Optional[
            BodyTextToDialogueFullWithTimestampsApplyTextNormalization
        ] = SENTINEL,
        use_pvc_as_ivc: Union[bool, None] = SENTINEL,
        previous_request_ids: Union[List[str], None] = SENTINEL,
        next_request_ids: Union[List[str], None] = SENTINEL,
        previous_text: Union[str, None] = SENTINEL,
        future_text: Union[str, None] = SENTINEL,
        audio_effects: Optional[EffectsSpecInput] = SENTINEL,
        output_format: Union[OutputFormatOfTheGeneratedAudio6, None] = SENTINEL,
        enable_logging: Union[bool, None] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[AudioWithTimestampsAndVoiceSegmentsResponseModel]:
        data = await AsyncTextToDialogueClient.convert_with_timestamps(
            self._client,
            inputs=inputs,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "model_id": model_id,
                        "language_code": language_code,
                        "settings": settings,
                        "pronunciation_dictionary_locators": pronunciation_dictionary_locators,
                        "seed": seed,
                        "apply_text_normalization": apply_text_normalization,
                        "use_pvc_as_ivc": use_pvc_as_ivc,
                        "previous_request_ids": previous_request_ids,
                        "next_request_ids": next_request_ids,
                        "previous_text": previous_text,
                        "future_text": future_text,
                        "audio_effects": audio_effects,
                        "output_format": output_format,
                        "enable_logging": enable_logging,
                    }.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)

    @asynccontextmanager
    async def realtime(
        self,
        *,
        model_id: Optional[str] = None,
        output_format: Optional[str] = None,
        language_code: Optional[str] = None,
        sync_alignment: Optional[bool] = None,
        apply_text_normalization: Optional[
            TextToDialogueRealtimeApplyTextNormalization
        ] = None,
        seed: Optional[int] = None,
        enable_logging: Optional[bool] = None,
        request_options: Optional[RequestOptions] = None,
    ) -> AsyncIterator["AsyncV1TextToDialogueStreamInputSocketClient"]:
        """
        Open a websocket connection to /v1/text-to-dialogue/stream-input, delegating to the client's connect.
        """
        async with self._client.realtime(
            model_id=model_id,
            output_format=output_format,
            language_code=language_code,
            sync_alignment=sync_alignment,
            apply_text_normalization=apply_text_normalization,
            seed=seed,
            enable_logging=enable_logging,
            request_options=request_options,
        ) as socket:
            yield socket
