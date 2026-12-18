import websockets.sync.client as websockets_sync_client
import platform as _platform
from urllib.parse import quote
from typing import Any, Optional, cast as _typing_cast, Generator, Iterator, List, Union
from contextlib import contextmanager
from ..services.v_1_text_to_speech_voice_id_stream_input_channel import (
    V1TextToSpeechVoiceIdStreamInputSocketClient,
)
from ..services.utils.validator import Validator
from ..services.utils.base_service import BaseService
from ..types.utils.sentinel import SENTINEL
from ..types.utils.cast_models import cast_models
from ..types.utils.base_model import construct_lenient
from ..types.utils.base_model import build_request_model
from ..types import (
    AudioWithTimestampsResponse,
    BodyTextToSpeechFull,
    BodyTextToSpeechFullApplyTextNormalization,
    BodyTextToSpeechFullWithTimestamps,
    BodyTextToSpeechFullWithTimestampsApplyTextNormalization,
    BodyTextToSpeechStream,
    BodyTextToSpeechStreamApplyTextNormalization,
    BodyTextToSpeechStreamWithTimestamps,
    BodyTextToSpeechStreamWithTimestampsApplyTextNormalization,
    EffectsSpecInput,
    HttpValidationError,
    OutputFormatOfTheGeneratedAudio2,
    OutputFormatOfTheGeneratedAudio3,
    OutputFormatOfTheGeneratedAudio4,
    PronunciationDictionaryVersionLocator,
    StreamingAudioChunkWithTimestampsResponse,
    StreamWithTimestampsOutputFormat,
    TextToSpeechRealtimeApplyTextNormalization,
    VoiceSettings,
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
from ..services.v_1_text_to_speech_voice_id_stream_input_channel import (
    AsyncV1TextToSpeechVoiceIdStreamInputSocketClient,
)


class TextToSpeechClient(BaseService):
    """
    Fern-style resource client for TextToSpeechClient.
    Exposes this resource's endpoints and, when the resource has sub-resources, lazy
    accessors to its child clients (`client.<parent>.<child>.method(...)`).
    Inherits authentication, base-url and request handling from BaseService.
    """

    def __init__(self, *args, **kwargs):
        """Initialize the resource client, its child clients and method-level configs."""
        super().__init__(*args, **kwargs)
        self._raw_client = self.with_raw_response
        self._convert_config: SdkConfig = {}
        self._convert_with_timestamps_config: SdkConfig = {}
        self._stream_config: SdkConfig = {}
        self._stream_with_timestamps_config: SdkConfig = {}

    def set_convert_config(self, config: SdkConfig):
        """
        Sets method-level configuration for convert.

        :param SdkConfig config: Configuration dictionary to override service-level defaults.
        :return: The service instance for method chaining.
        """
        self._convert_config = config
        return self

    def set_convert_with_timestamps_config(self, config: SdkConfig):
        """
        Sets method-level configuration for convert_with_timestamps.

        :param SdkConfig config: Configuration dictionary to override service-level defaults.
        :return: The service instance for method chaining.
        """
        self._convert_with_timestamps_config = config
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

    @property
    def with_raw_response(self) -> "RawTextToSpeechClient":
        """
        Returns a raw-response client whose methods mirror this resource but return
        ``HttpResponse[T]`` (parsed body plus the raw status code and headers) instead of
        the bare deserialized body.
        """
        return RawTextToSpeechClient(self)

    @cast_models
    def convert(
        self,
        voice_id: str,
        *,
        text: str,
        model_id: Optional[str] = SENTINEL,
        language_code: Union[str, None] = SENTINEL,
        voice_settings: Union[VoiceSettings, None] = SENTINEL,
        pronunciation_dictionary_locators: Union[
            List[PronunciationDictionaryVersionLocator], None
        ] = SENTINEL,
        seed: Union[int, None] = SENTINEL,
        previous_text: Union[str, None] = SENTINEL,
        next_text: Union[str, None] = SENTINEL,
        previous_request_ids: Union[List[str], None] = SENTINEL,
        next_request_ids: Union[List[str], None] = SENTINEL,
        use_pvc_as_ivc: Union[bool, None] = SENTINEL,
        apply_text_normalization: Optional[
            BodyTextToSpeechFullApplyTextNormalization
        ] = SENTINEL,
        apply_language_text_normalization: Optional[bool] = SENTINEL,
        audio_effects: Union[EffectsSpecInput, None] = SENTINEL,
        enable_logging: Union[bool, None] = SENTINEL,
        optimize_streaming_latency: Union[int, None] = SENTINEL,
        output_format: Union[OutputFormatOfTheGeneratedAudio2, None] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> Generator[bytes, None, None]:
        """
        Converts text into speech using a voice of your choice and returns audio.

        Parameters
        ----------
        voice_id : str
            ID of the voice to be used. Use the [Get voices](/docs/api-reference/voices/search) endpoint list all the available voices.

        text : str
            The text that will get converted into speech.

        model_id : typing.Optional[str]
            Identifier of the model that will be used, you can query them using GET /v1/models. The model needs to have support for text to speech, you can check this using the can_do_text_to_speech property.

        language_code : typing.Optional[str]
            Language code (ISO 639-1) used to enforce a language for the model and text normalization. If the model does not support the provided language code, it will be ignored. This parameter is not supported for multilingual_v2 models.

        voice_settings : typing.Optional[VoiceSettings]
            Voice settings overriding stored settings for the given voice. They are applied only on the given request.

        pronunciation_dictionary_locators : typing.Optional[typing.Sequence[PronunciationDictionaryVersionLocator]]
            A list of pronunciation dictionary locators (id, version_id) to be applied to the text. They will be applied in order. You may have up to 3 locators per request

        seed : typing.Optional[int]
            If specified, our system will make a best effort to sample deterministically, such that repeated requests with the same seed and parameters should return the same result. Determinism is not guaranteed. Must be integer between 0 and 4294967295.

        previous_text : typing.Optional[str]
            The text that came before the text of the current request. Can be used to improve the speech's continuity when concatenating together multiple generations or to influence the speech's continuity in the current generation.

        next_text : typing.Optional[str]
            The text that comes after the text of the current request. Can be used to improve the speech's continuity when concatenating together multiple generations or to influence the speech's continuity in the current generation.

        previous_request_ids : typing.Optional[typing.Sequence[str]]
            A list of request_id of the samples that were generated before this generation. Can be used to improve the speech's continuity when splitting up a large task into multiple requests. The results will be best when the same model is used across the generations. In case both previous_text and previous_request_ids is send, previous_text will be ignored. A maximum of 3 request_ids can be sent.

        next_request_ids : typing.Optional[typing.Sequence[str]]
            A list of request_id of the samples that come after this generation. next_request_ids is especially useful for maintaining the speech's continuity when regenerating a sample that has had some audio quality issues. For example, if you have generated 3 speech clips, and you want to improve clip 2, passing the request id of clip 3 as a next_request_id (and that of clip 1 as a previous_request_id) will help maintain natural flow in the combined speech. The results will be best when the same model is used across the generations. In case both next_text and next_request_ids is send, next_text will be ignored. A maximum of 3 request_ids can be sent.

        use_pvc_as_ivc : typing.Optional[bool]
            Whether to use the IVC version of a professional voice. This may improve expressiveness and reduce latency.

        apply_text_normalization : typing.Optional[BodyTextToSpeechFullApplyTextNormalization]
            This parameter controls text normalization with three modes: 'auto', 'on', and 'off'. When set to 'auto', the system will automatically decide whether to apply text normalization (e.g., spelling out numbers). With 'on', text normalization will always be applied, while with 'off', it will be skipped.

        apply_language_text_normalization : typing.Optional[bool]
            This parameter controls language text normalization. This helps with proper pronunciation of text in some supported languages. WARNING: This parameter can heavily increase the latency of the request. Currently only supported for Japanese.

        audio_effects : typing.Optional[EffectsSpecInput]
            Audio effects applied to the generated audio. Unknown IDs return 404 with `param` naming the field. Reverb (`environment_id` with `send_level` above 0) and a non-zero `pan` produce stereo audio and are rejected with 400 for `ulaw_*`, `alaw_*`, and `pcm_*` output formats. Effects don't change the cost of the request.

        enable_logging : typing.Optional[bool]
            When enable_logging is set to false zero retention mode will be used for the request. This will mean history features are unavailable for this request, including request stitching. Zero retention mode may only be used by enterprise customers.

        optimize_streaming_latency : typing.Optional[int]
            You can turn on latency optimizations at some cost of quality. The best possible final latency varies by model. Possible values:
            0 - default mode (no latency optimizations)
            1 - normal latency optimizations (about 50% of possible latency improvement of option 3)
            2 - strong latency optimizations (about 75% of possible latency improvement of option 3)
            3 - max latency optimizations
            4 - max latency optimizations, but also with text normalizer turned off for even more latency savings (best latency, but can mispronounce eg numbers and dates).

            Defaults to None.

        output_format : typing.Optional[OutputFormatOfTheGeneratedAudio2]
            Output format of the generated audio. Formatted as codec_sample_rate_bitrate. So an mp3 with 22.05kHz sample rate at 32kbs is represented as mp3_22050_32. MP3 with 192kbps bitrate requires you to be subscribed to Creator tier or above. PCM and WAV formats with 44.1kHz sample rate requires you to be subscribed to Pro tier or above. Note that the μ-law format (sometimes written mu-law, often approximated as u-law) is commonly used for Twilio audio inputs.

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
        from elevenlabs.types import OutputFormatOfTheGeneratedAudio2

        client = ElevenLabs(
            environment=ElevenLabsEnvironment.PRODUCTION,
        )
        response = client.text_to_speech.convert(
            voice_id="JBFqnCBsd6RMkjVDRZzb",
            enable_logging=True,
            optimize_streaming_latency=10,
            output_format="mp3_44100_128",
            text="The first move is what sets everything in motion.",
            model_id="eleven_multilingual_v2",
        )
        for chunk in response:
            print(chunk)
        """

        Validator(str).validate(voice_id, "voice_id")
        Validator(bool).is_optional().is_nullable().validate(
            enable_logging, "enable_logging"
        )
        Validator(int).is_optional().is_nullable().validate(
            optimize_streaming_latency, "optimize_streaming_latency"
        )
        Validator(
            OutputFormatOfTheGeneratedAudio2
        ).is_optional().is_nullable().validate(output_format, "output_format")

        resolved_config = self._get_resolved_config(
            self._convert_config, request_options
        )

        request_body = build_request_model(
            BodyTextToSpeechFull,
            text=text,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "model_id": model_id,
                        "language_code": language_code,
                        "voice_settings": voice_settings,
                        "pronunciation_dictionary_locators": pronunciation_dictionary_locators,
                        "seed": seed,
                        "previous_text": previous_text,
                        "next_text": next_text,
                        "previous_request_ids": previous_request_ids,
                        "next_request_ids": next_request_ids,
                        "use_pvc_as_ivc": use_pvc_as_ivc,
                        "apply_text_normalization": apply_text_normalization,
                        "apply_language_text_normalization": apply_language_text_normalization,
                        "audio_effects": audio_effects,
                    }.items()
                    if v is not SENTINEL
                }
            ),
        )
        Validator(BodyTextToSpeechFull).validate(request_body, "request_body")
        serialized_request = (
            Serializer(
                f"{self._resolve_base_url(resolved_config) or ElevenLabsEnvironment.DEFAULT.url}/v1/text-to-speech/{{voice_id}}",
                [],
                resolved_config,
            )
            .add_header("xi-api-key", self._global_headers.get("xi-api-key"))
            .add_path("voice_id", voice_id)
            .add_query("enable_logging", enable_logging)
            .add_query("optimize_streaming_latency", optimize_streaming_latency)
            .add_query("output_format", output_format)
            .serialize()
            .set_method("POST")
            .set_binary_download()
            .set_body(request_body)
        )

        for response, _, _ in self.stream_request(serialized_request):
            yield response

    @cast_models
    def convert_with_timestamps(
        self,
        voice_id: str,
        *,
        text: str,
        model_id: Optional[str] = SENTINEL,
        language_code: Union[str, None] = SENTINEL,
        voice_settings: Optional[VoiceSettings] = SENTINEL,
        pronunciation_dictionary_locators: Optional[
            List[PronunciationDictionaryVersionLocator]
        ] = SENTINEL,
        seed: Union[int, None] = SENTINEL,
        previous_text: Union[str, None] = SENTINEL,
        next_text: Union[str, None] = SENTINEL,
        previous_request_ids: Optional[List[str]] = SENTINEL,
        next_request_ids: Optional[List[str]] = SENTINEL,
        use_pvc_as_ivc: Union[bool, None] = SENTINEL,
        apply_text_normalization: Optional[
            BodyTextToSpeechFullWithTimestampsApplyTextNormalization
        ] = SENTINEL,
        apply_language_text_normalization: Optional[bool] = SENTINEL,
        audio_effects: Optional[EffectsSpecInput] = SENTINEL,
        enable_logging: Union[bool, None] = SENTINEL,
        optimize_streaming_latency: Union[int, None] = SENTINEL,
        output_format: Union[OutputFormatOfTheGeneratedAudio3, None] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> AudioWithTimestampsResponse:
        """
        Generate speech from text with precise character-level timing information for audio-text synchronization.

        Parameters
        ----------
        voice_id : str
            Voice ID to be used, you can use https://api.elevenlabs.io/v1/voices to list all the available voices.

        text : str
            The text that will get converted into speech.

        model_id : typing.Optional[str]
            Identifier of the model that will be used, you can query them using GET /v1/models. The model needs to have support for text to speech, you can check this using the can_do_text_to_speech property.

        language_code : typing.Optional[str]
            Language code (ISO 639-1) used to enforce a language for the model and text normalization. If the model does not support the provided language code, it will be ignored. This parameter is not supported for multilingual_v2 models.

        voice_settings : typing.Optional[VoiceSettings]
            Voice settings overriding stored settings for the given voice. They are applied only on the given request.

        pronunciation_dictionary_locators : typing.Optional[typing.Sequence[PronunciationDictionaryVersionLocator]]
            A list of pronunciation dictionary locators (id, version_id) to be applied to the text. They will be applied in order. You may have up to 3 locators per request

        seed : typing.Optional[int]
            If specified, our system will make a best effort to sample deterministically, such that repeated requests with the same seed and parameters should return the same result. Determinism is not guaranteed. Must be integer between 0 and 4294967295.

        previous_text : typing.Optional[str]
            The text that came before the text of the current request. Can be used to improve the speech's continuity when concatenating together multiple generations or to influence the speech's continuity in the current generation.

        next_text : typing.Optional[str]
            The text that comes after the text of the current request. Can be used to improve the speech's continuity when concatenating together multiple generations or to influence the speech's continuity in the current generation.

        previous_request_ids : typing.Optional[typing.Sequence[str]]
            A list of request_id of the samples that were generated before this generation. Can be used to improve the speech's continuity when splitting up a large task into multiple requests. The results will be best when the same model is used across the generations. In case both previous_text and previous_request_ids is send, previous_text will be ignored. A maximum of 3 request_ids can be sent.

        next_request_ids : typing.Optional[typing.Sequence[str]]
            A list of request_id of the samples that come after this generation. next_request_ids is especially useful for maintaining the speech's continuity when regenerating a sample that has had some audio quality issues. For example, if you have generated 3 speech clips, and you want to improve clip 2, passing the request id of clip 3 as a next_request_id (and that of clip 1 as a previous_request_id) will help maintain natural flow in the combined speech. The results will be best when the same model is used across the generations. In case both next_text and next_request_ids is send, next_text will be ignored. A maximum of 3 request_ids can be sent.

        use_pvc_as_ivc : typing.Optional[bool]
            Whether to use the IVC version of a professional voice. This may improve expressiveness and reduce latency.

        apply_text_normalization : typing.Optional[BodyTextToSpeechFullWithTimestampsApplyTextNormalization]
            This parameter controls text normalization with three modes: 'auto', 'on', and 'off'. When set to 'auto', the system will automatically decide whether to apply text normalization (e.g., spelling out numbers). With 'on', text normalization will always be applied, while with 'off', it will be skipped.

        apply_language_text_normalization : typing.Optional[bool]
            This parameter controls language text normalization. This helps with proper pronunciation of text in some supported languages. WARNING: This parameter can heavily increase the latency of the request. Currently only supported for Japanese.

        audio_effects : typing.Optional[EffectsSpecInput]
            Audio effects applied to the generated audio. Unknown IDs return 404 with `param` naming the field. Reverb (`environment_id` with `send_level` above 0) and a non-zero `pan` produce stereo audio and are rejected with 400 for `ulaw_*`, `alaw_*`, and `pcm_*` output formats. Effects don't change the cost of the request.

        enable_logging : typing.Optional[bool]
            When enable_logging is set to false zero retention mode will be used for the request. This will mean history features are unavailable for this request, including request stitching. Zero retention mode may only be used by enterprise customers.

        optimize_streaming_latency : typing.Optional[int]
            You can turn on latency optimizations at some cost of quality. The best possible final latency varies by model. Possible values:
            0 - default mode (no latency optimizations)
            1 - normal latency optimizations (about 50% of possible latency improvement of option 3)
            2 - strong latency optimizations (about 75% of possible latency improvement of option 3)
            3 - max latency optimizations
            4 - max latency optimizations, but also with text normalizer turned off for even more latency savings (best latency, but can mispronounce eg numbers and dates).

            Defaults to None.

        output_format : typing.Optional[OutputFormatOfTheGeneratedAudio3]
            Output format of the generated audio. Formatted as codec_sample_rate_bitrate. So an mp3 with 22.05kHz sample rate at 32kbs is represented as mp3_22050_32. MP3 with 192kbps bitrate requires you to be subscribed to Creator tier or above. PCM and WAV formats with 44.1kHz sample rate requires you to be subscribed to Pro tier or above. Note that the μ-law format (sometimes written mu-law, often approximated as u-law) is commonly used for Twilio audio inputs.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AudioWithTimestampsResponse
            Successful Response

        Examples
        --------
        from elevenlabs import ElevenLabs
        from elevenlabs.environment import ElevenLabsEnvironment
        from elevenlabs.types import OutputFormatOfTheGeneratedAudio3

        client = ElevenLabs(
            environment=ElevenLabsEnvironment.PRODUCTION,
        )
        client.text_to_speech.convert_with_timestamps(
            voice_id="21m00Tcm4TlvDq8ikWAM",
            enable_logging=True,
            optimize_streaming_latency=6,
            output_format="alaw_8000",
            text="This is a test for the API of ElevenLabs.",
            model_id="eleven_multilingual_v2",
        )
        """

        Validator(str).validate(voice_id, "voice_id")
        Validator(bool).is_optional().is_nullable().validate(
            enable_logging, "enable_logging"
        )
        Validator(int).is_optional().is_nullable().validate(
            optimize_streaming_latency, "optimize_streaming_latency"
        )
        Validator(
            OutputFormatOfTheGeneratedAudio3
        ).is_optional().is_nullable().validate(output_format, "output_format")

        resolved_config = self._get_resolved_config(
            self._convert_with_timestamps_config, request_options
        )

        request_body = build_request_model(
            BodyTextToSpeechFullWithTimestamps,
            text=text,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "model_id": model_id,
                        "language_code": language_code,
                        "voice_settings": voice_settings,
                        "pronunciation_dictionary_locators": pronunciation_dictionary_locators,
                        "seed": seed,
                        "previous_text": previous_text,
                        "next_text": next_text,
                        "previous_request_ids": previous_request_ids,
                        "next_request_ids": next_request_ids,
                        "use_pvc_as_ivc": use_pvc_as_ivc,
                        "apply_text_normalization": apply_text_normalization,
                        "apply_language_text_normalization": apply_language_text_normalization,
                        "audio_effects": audio_effects,
                    }.items()
                    if v is not SENTINEL
                }
            ),
        )
        Validator(BodyTextToSpeechFullWithTimestamps).validate(
            request_body, "request_body"
        )
        serialized_request = (
            Serializer(
                f"{self._resolve_base_url(resolved_config) or ElevenLabsEnvironment.DEFAULT.url}/v1/text-to-speech/{{voice_id}}/with-timestamps",
                [],
                resolved_config,
            )
            .add_header("xi-api-key", self._global_headers.get("xi-api-key"))
            .add_path("voice_id", voice_id)
            .add_query("enable_logging", enable_logging)
            .add_query("optimize_streaming_latency", optimize_streaming_latency)
            .add_query("output_format", output_format)
            .serialize()
            .set_method("POST")
            .set_body(request_body)
        )

        response, status, _ = self.send_request(serialized_request)
        return _typing_cast(
            AudioWithTimestampsResponse,
            (
                None
                if response in (b"", "")
                else (
                    AudioWithTimestampsResponse.model_validate(response)
                    if should_validate_response(resolved_config)
                    else construct_lenient(AudioWithTimestampsResponse, response)
                )
            ),
        )

    @cast_models
    def stream(
        self,
        voice_id: str,
        *,
        text: str,
        model_id: Optional[str] = SENTINEL,
        language_code: Union[str, None] = SENTINEL,
        voice_settings: Optional[VoiceSettings] = SENTINEL,
        pronunciation_dictionary_locators: Union[
            List[PronunciationDictionaryVersionLocator], None
        ] = SENTINEL,
        seed: Union[int, None] = SENTINEL,
        previous_text: Union[str, None] = SENTINEL,
        next_text: Union[str, None] = SENTINEL,
        previous_request_ids: Union[List[str], None] = SENTINEL,
        next_request_ids: Union[List[str], None] = SENTINEL,
        use_pvc_as_ivc: Union[bool, None] = SENTINEL,
        apply_text_normalization: Optional[
            BodyTextToSpeechStreamApplyTextNormalization
        ] = SENTINEL,
        apply_language_text_normalization: Optional[bool] = SENTINEL,
        audio_effects: Optional[EffectsSpecInput] = SENTINEL,
        enable_logging: Union[bool, None] = SENTINEL,
        optimize_streaming_latency: Union[int, None] = SENTINEL,
        output_format: Union[OutputFormatOfTheGeneratedAudio4, None] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> Generator[bytes, None, None]:
        """
        Converts text into speech using a voice of your choice and returns audio as an audio stream.

        Parameters
        ----------
        voice_id : str
            ID of the voice to be used. Use the [Get voices](/docs/api-reference/voices/search) endpoint list all the available voices.

        text : str
            The text that will get converted into speech.

        model_id : typing.Optional[str]
            Identifier of the model that will be used, you can query them using GET /v1/models. The model needs to have support for text to speech, you can check this using the can_do_text_to_speech property.

        language_code : typing.Optional[str]
            Language code (ISO 639-1) used to enforce a language for the model and text normalization. If the model does not support the provided language code, it will be ignored. This parameter is not supported for multilingual_v2 models.

        voice_settings : typing.Optional[VoiceSettings]
            Voice settings overriding stored settings for the given voice. They are applied only on the given request.

        pronunciation_dictionary_locators : typing.Optional[typing.Sequence[PronunciationDictionaryVersionLocator]]
            A list of pronunciation dictionary locators (id, version_id) to be applied to the text. They will be applied in order. You may have up to 3 locators per request

        seed : typing.Optional[int]
            If specified, our system will make a best effort to sample deterministically, such that repeated requests with the same seed and parameters should return the same result. Determinism is not guaranteed. Must be integer between 0 and 4294967295.

        previous_text : typing.Optional[str]
            The text that came before the text of the current request. Can be used to improve the speech's continuity when concatenating together multiple generations or to influence the speech's continuity in the current generation.

        next_text : typing.Optional[str]
            The text that comes after the text of the current request. Can be used to improve the speech's continuity when concatenating together multiple generations or to influence the speech's continuity in the current generation.

        previous_request_ids : typing.Optional[typing.Sequence[str]]
            A list of request_id of the samples that were generated before this generation. Can be used to improve the speech's continuity when splitting up a large task into multiple requests. The results will be best when the same model is used across the generations. In case both previous_text and previous_request_ids is send, previous_text will be ignored. A maximum of 3 request_ids can be sent.

        next_request_ids : typing.Optional[typing.Sequence[str]]
            A list of request_id of the samples that come after this generation. next_request_ids is especially useful for maintaining the speech's continuity when regenerating a sample that has had some audio quality issues. For example, if you have generated 3 speech clips, and you want to improve clip 2, passing the request id of clip 3 as a next_request_id (and that of clip 1 as a previous_request_id) will help maintain natural flow in the combined speech. The results will be best when the same model is used across the generations. In case both next_text and next_request_ids is send, next_text will be ignored. A maximum of 3 request_ids can be sent.

        use_pvc_as_ivc : typing.Optional[bool]
            Whether to use the IVC version of a professional voice. This may improve expressiveness and reduce latency.

        apply_text_normalization : typing.Optional[BodyTextToSpeechStreamApplyTextNormalization]
            This parameter controls text normalization with three modes: 'auto', 'on', and 'off'. When set to 'auto', the system will automatically decide whether to apply text normalization (e.g., spelling out numbers). With 'on', text normalization will always be applied, while with 'off', it will be skipped.

        apply_language_text_normalization : typing.Optional[bool]
            This parameter controls language text normalization. This helps with proper pronunciation of text in some supported languages. WARNING: This parameter can heavily increase the latency of the request. Currently only supported for Japanese.

        audio_effects : typing.Optional[EffectsSpecInput]
            Audio effects applied to the generated audio. Unknown IDs return 404 with `param` naming the field. Reverb (`environment_id` with `send_level` above 0) and a non-zero `pan` produce stereo audio and are rejected with 400 for `ulaw_*`, `alaw_*`, and `pcm_*` output formats. Effects don't change the cost of the request.

        enable_logging : typing.Optional[bool]
            When enable_logging is set to false zero retention mode will be used for the request. This will mean history features are unavailable for this request, including request stitching. Zero retention mode may only be used by enterprise customers.

        optimize_streaming_latency : typing.Optional[int]
            You can turn on latency optimizations at some cost of quality. The best possible final latency varies by model. Possible values:
            0 - default mode (no latency optimizations)
            1 - normal latency optimizations (about 50% of possible latency improvement of option 3)
            2 - strong latency optimizations (about 75% of possible latency improvement of option 3)
            3 - max latency optimizations
            4 - max latency optimizations, but also with text normalizer turned off for even more latency savings (best latency, but can mispronounce eg numbers and dates).

            Defaults to None.

        output_format : typing.Optional[OutputFormatOfTheGeneratedAudio4]
            Output format of the generated audio. Formatted as codec_sample_rate_bitrate. So an mp3 with 22.05kHz sample rate at 32kbs is represented as mp3_22050_32. MP3 with 192kbps bitrate requires you to be subscribed to Creator tier or above. PCM with 44.1kHz sample rate requires you to be subscribed to Pro tier or above. Note that the μ-law format (sometimes written mu-law, often approximated as u-law) is commonly used for Twilio audio inputs.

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
        from elevenlabs.types import OutputFormatOfTheGeneratedAudio4

        client = ElevenLabs(
            environment=ElevenLabsEnvironment.PRODUCTION,
        )
        response = client.text_to_speech.stream(
            voice_id="JBFqnCBsd6RMkjVDRZzb",
            enable_logging=True,
            optimize_streaming_latency=0,
            output_format="mp3_44100_128",
            text="The first move is what sets everything in motion.",
            model_id="eleven_multilingual_v2",
        )
        for chunk in response:
            print(chunk)
        """

        Validator(str).validate(voice_id, "voice_id")
        Validator(bool).is_optional().is_nullable().validate(
            enable_logging, "enable_logging"
        )
        Validator(int).is_optional().is_nullable().validate(
            optimize_streaming_latency, "optimize_streaming_latency"
        )
        Validator(
            OutputFormatOfTheGeneratedAudio4
        ).is_optional().is_nullable().validate(output_format, "output_format")

        resolved_config = self._get_resolved_config(
            self._stream_config, request_options
        )

        request_body = build_request_model(
            BodyTextToSpeechStream,
            text=text,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "model_id": model_id,
                        "language_code": language_code,
                        "voice_settings": voice_settings,
                        "pronunciation_dictionary_locators": pronunciation_dictionary_locators,
                        "seed": seed,
                        "previous_text": previous_text,
                        "next_text": next_text,
                        "previous_request_ids": previous_request_ids,
                        "next_request_ids": next_request_ids,
                        "use_pvc_as_ivc": use_pvc_as_ivc,
                        "apply_text_normalization": apply_text_normalization,
                        "apply_language_text_normalization": apply_language_text_normalization,
                        "audio_effects": audio_effects,
                    }.items()
                    if v is not SENTINEL
                }
            ),
        )
        Validator(BodyTextToSpeechStream).validate(request_body, "request_body")
        serialized_request = (
            Serializer(
                f"{self._resolve_base_url(resolved_config) or ElevenLabsEnvironment.DEFAULT.url}/v1/text-to-speech/{{voice_id}}/stream",
                [],
                resolved_config,
            )
            .add_header("xi-api-key", self._global_headers.get("xi-api-key"))
            .add_path("voice_id", voice_id)
            .add_query("enable_logging", enable_logging)
            .add_query("optimize_streaming_latency", optimize_streaming_latency)
            .add_query("output_format", output_format)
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
        voice_id: str,
        *,
        text: str,
        model_id: Optional[str] = SENTINEL,
        language_code: Union[str, None] = SENTINEL,
        voice_settings: Optional[VoiceSettings] = SENTINEL,
        pronunciation_dictionary_locators: Union[
            List[PronunciationDictionaryVersionLocator], None
        ] = SENTINEL,
        seed: Union[int, None] = SENTINEL,
        previous_text: Union[str, None] = SENTINEL,
        next_text: Union[str, None] = SENTINEL,
        previous_request_ids: Union[List[str], None] = SENTINEL,
        next_request_ids: Union[List[str], None] = SENTINEL,
        use_pvc_as_ivc: Union[bool, None] = SENTINEL,
        apply_text_normalization: Optional[
            BodyTextToSpeechStreamWithTimestampsApplyTextNormalization
        ] = SENTINEL,
        apply_language_text_normalization: Optional[bool] = SENTINEL,
        audio_effects: Optional[EffectsSpecInput] = SENTINEL,
        enable_logging: Union[bool, None] = SENTINEL,
        optimize_streaming_latency: Union[int, None] = SENTINEL,
        output_format: Union[StreamWithTimestampsOutputFormat, None] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> Generator[StreamingAudioChunkWithTimestampsResponse, None, None]:
        """
        Converts text into speech using a voice of your choice and returns a stream of JSONs containing audio as a base64 encoded string together with information on when which character was spoken.

        Parameters
        ----------
        voice_id : str
            ID of the voice to be used. Use the [Get voices](/docs/api-reference/voices/search) endpoint list all the available voices.

        text : str
            The text that will get converted into speech.

        model_id : typing.Optional[str]
            Identifier of the model that will be used, you can query them using GET /v1/models. The model needs to have support for text to speech, you can check this using the can_do_text_to_speech property.

        language_code : typing.Optional[str]
            Language code (ISO 639-1) used to enforce a language for the model and text normalization. If the model does not support the provided language code, it will be ignored. This parameter is not supported for multilingual_v2 models.

        voice_settings : typing.Optional[VoiceSettings]
            Voice settings overriding stored settings for the given voice. They are applied only on the given request.

        pronunciation_dictionary_locators : typing.Optional[typing.Sequence[PronunciationDictionaryVersionLocator]]
            A list of pronunciation dictionary locators (id, version_id) to be applied to the text. They will be applied in order. You may have up to 3 locators per request

        seed : typing.Optional[int]
            If specified, our system will make a best effort to sample deterministically, such that repeated requests with the same seed and parameters should return the same result. Determinism is not guaranteed. Must be integer between 0 and 4294967295.

        previous_text : typing.Optional[str]
            The text that came before the text of the current request. Can be used to improve the speech's continuity when concatenating together multiple generations or to influence the speech's continuity in the current generation.

        next_text : typing.Optional[str]
            The text that comes after the text of the current request. Can be used to improve the speech's continuity when concatenating together multiple generations or to influence the speech's continuity in the current generation.

        previous_request_ids : typing.Optional[typing.Sequence[str]]
            A list of request_id of the samples that were generated before this generation. Can be used to improve the speech's continuity when splitting up a large task into multiple requests. The results will be best when the same model is used across the generations. In case both previous_text and previous_request_ids is send, previous_text will be ignored. A maximum of 3 request_ids can be sent.

        next_request_ids : typing.Optional[typing.Sequence[str]]
            A list of request_id of the samples that come after this generation. next_request_ids is especially useful for maintaining the speech's continuity when regenerating a sample that has had some audio quality issues. For example, if you have generated 3 speech clips, and you want to improve clip 2, passing the request id of clip 3 as a next_request_id (and that of clip 1 as a previous_request_id) will help maintain natural flow in the combined speech. The results will be best when the same model is used across the generations. In case both next_text and next_request_ids is send, next_text will be ignored. A maximum of 3 request_ids can be sent.

        use_pvc_as_ivc : typing.Optional[bool]
            Whether to use the IVC version of a professional voice. This may improve expressiveness and reduce latency.

        apply_text_normalization : typing.Optional[BodyTextToSpeechStreamWithTimestampsApplyTextNormalization]
            This parameter controls text normalization with three modes: 'auto', 'on', and 'off'. When set to 'auto', the system will automatically decide whether to apply text normalization (e.g., spelling out numbers). With 'on', text normalization will always be applied, while with 'off', it will be skipped.

        apply_language_text_normalization : typing.Optional[bool]
            This parameter controls language text normalization. This helps with proper pronunciation of text in some supported languages. WARNING: This parameter can heavily increase the latency of the request. Currently only supported for Japanese.

        audio_effects : typing.Optional[EffectsSpecInput]
            Audio effects applied to the generated audio. Unknown IDs return 404 with `param` naming the field. Reverb (`environment_id` with `send_level` above 0) and a non-zero `pan` produce stereo audio and are rejected with 400 for `ulaw_*`, `alaw_*`, and `pcm_*` output formats. Effects don't change the cost of the request.

        enable_logging : typing.Optional[bool]
            When enable_logging is set to false zero retention mode will be used for the request. This will mean history features are unavailable for this request, including request stitching. Zero retention mode may only be used by enterprise customers.

        optimize_streaming_latency : typing.Optional[int]
            You can turn on latency optimizations at some cost of quality. The best possible final latency varies by model. Possible values:
            0 - default mode (no latency optimizations)
            1 - normal latency optimizations (about 50% of possible latency improvement of option 3)
            2 - strong latency optimizations (about 75% of possible latency improvement of option 3)
            3 - max latency optimizations
            4 - max latency optimizations, but also with text normalizer turned off for even more latency savings (best latency, but can mispronounce eg numbers and dates).

            Defaults to None.

        output_format : typing.Optional[StreamWithTimestampsOutputFormat]
            Output format of the generated audio. Formatted as codec_sample_rate_bitrate. So an mp3 with 22.05kHz sample rate at 32kbs is represented as mp3_22050_32. MP3 with 192kbps bitrate requires you to be subscribed to Creator tier or above. PCM with 44.1kHz sample rate requires you to be subscribed to Pro tier or above. Note that the μ-law format (sometimes written mu-law, often approximated as u-law) is commonly used for Twilio audio inputs.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Iterator[StreamingAudioChunkWithTimestampsResponse]
            Stream of transcription chunks

        Examples
        --------
        from elevenlabs import ElevenLabs
        from elevenlabs.environment import ElevenLabsEnvironment
        from elevenlabs.types import StreamWithTimestampsOutputFormat

        client = ElevenLabs(
            environment=ElevenLabsEnvironment.PRODUCTION,
        )
        response = client.text_to_speech.stream_with_timestamps(
            voice_id="JBFqnCBsd6RMkjVDRZzb",
            enable_logging=True,
            optimize_streaming_latency=8,
            output_format="mp3_44100_128",
            text="The first move is what sets everything in motion.",
            model_id="eleven_multilingual_v2",
        )
        for chunk in response:
            print(chunk)
        """

        Validator(str).validate(voice_id, "voice_id")
        Validator(bool).is_optional().is_nullable().validate(
            enable_logging, "enable_logging"
        )
        Validator(int).is_optional().is_nullable().validate(
            optimize_streaming_latency, "optimize_streaming_latency"
        )
        Validator(
            StreamWithTimestampsOutputFormat
        ).is_optional().is_nullable().validate(output_format, "output_format")

        resolved_config = self._get_resolved_config(
            self._stream_with_timestamps_config, request_options
        )

        request_body = build_request_model(
            BodyTextToSpeechStreamWithTimestamps,
            text=text,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "model_id": model_id,
                        "language_code": language_code,
                        "voice_settings": voice_settings,
                        "pronunciation_dictionary_locators": pronunciation_dictionary_locators,
                        "seed": seed,
                        "previous_text": previous_text,
                        "next_text": next_text,
                        "previous_request_ids": previous_request_ids,
                        "next_request_ids": next_request_ids,
                        "use_pvc_as_ivc": use_pvc_as_ivc,
                        "apply_text_normalization": apply_text_normalization,
                        "apply_language_text_normalization": apply_language_text_normalization,
                        "audio_effects": audio_effects,
                    }.items()
                    if v is not SENTINEL
                }
            ),
        )
        Validator(BodyTextToSpeechStreamWithTimestamps).validate(
            request_body, "request_body"
        )
        serialized_request = (
            Serializer(
                f"{self._resolve_base_url(resolved_config) or ElevenLabsEnvironment.DEFAULT.url}/v1/text-to-speech/{{voice_id}}/stream/with-timestamps",
                [],
                resolved_config,
            )
            .add_header("xi-api-key", self._global_headers.get("xi-api-key"))
            .add_path("voice_id", voice_id)
            .add_query("enable_logging", enable_logging)
            .add_query("optimize_streaming_latency", optimize_streaming_latency)
            .add_query("output_format", output_format)
            .serialize()
            .set_method("POST")
            .set_body(request_body)
        )

        for response, status, _ in self.stream_request(serialized_request):
            yield (
                StreamingAudioChunkWithTimestampsResponse.model_validate(response)
                if should_validate_response(resolved_config)
                else construct_lenient(
                    StreamingAudioChunkWithTimestampsResponse, response
                )
            )

    @contextmanager
    def realtime(
        self,
        voice_id: str,
        *,
        authorization: Optional[str] = None,
        single_use_token: Optional[str] = None,
        model_id: Optional[str] = None,
        language_code: Optional[str] = None,
        enable_logging: Optional[bool] = None,
        output_format: Optional[str] = None,
        inactivity_timeout: Optional[int] = None,
        sync_alignment: Optional[bool] = None,
        auto_mode: Optional[bool] = None,
        apply_text_normalization: Optional[
            TextToSpeechRealtimeApplyTextNormalization
        ] = None,
        seed: Optional[int] = None,
        enable_ssml_parsing: Optional[bool] = None,
        request_options: Optional[RequestOptions] = None,
    ) -> Iterator["V1TextToSpeechVoiceIdStreamInputSocketClient"]:
        """
        Open a websocket connection to /v1/text-to-speech/{voice_id}/stream-input.

        Yields a :class:`V1TextToSpeechVoiceIdStreamInputSocketClient` for the lifetime of the connection; the socket
        is closed when the context manager exits.
        """
        resolved_config = self._get_resolved_config(None, request_options)
        base_url = (
            self._resolve_base_url(resolved_config) or ElevenLabsEnvironment.DEFAULT.url
        )
        ws_url = websocket_url(
            base_url,
            f"/v1/text-to-speech/{quote(str(getattr(voice_id, 'value', voice_id)))}/stream-input",
        )

        ws_url = (
            Serializer(ws_url)
            .add_channel_query("authorization", authorization)
            .add_channel_query("single_use_token", single_use_token)
            .add_channel_query("model_id", model_id)
            .add_channel_query("language_code", language_code)
            .add_channel_query("enable_logging", enable_logging)
            .add_channel_query("output_format", output_format)
            .add_channel_query("inactivity_timeout", inactivity_timeout)
            .add_channel_query("sync_alignment", sync_alignment)
            .add_channel_query("auto_mode", auto_mode)
            .add_channel_query("apply_text_normalization", apply_text_normalization)
            .add_channel_query("seed", seed)
            .add_channel_query("enable_ssml_parsing", enable_ssml_parsing)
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
            "X-Fern-SDK-Version": "3.0.904",
            "User-Agent": "elevenlabs/3.0.904",
        }
        headers = merge_handshake_headers(
            identity_headers, global_headers, client_headers, static_headers
        )
        headers = merge_handshake_headers(headers, connect_headers)

        try:
            with websockets_sync_client.connect(
                ws_url, additional_headers=headers
            ) as protocol:
                yield V1TextToSpeechVoiceIdStreamInputSocketClient(websocket=protocol)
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


class RawTextToSpeechClient:
    """
    Raw-response client for TextToSpeechClient.

    Each method delegates to the matching :class:`TextToSpeechClient` method and wraps the result in
    an ``HttpResponse[T]`` so callers can read ``.data`` alongside ``.status_code`` and
    ``.headers``.
    """

    def __init__(self, client: TextToSpeechClient):
        self._client = client
        self._client_wrapper = client._client_wrapper

    def convert(
        self,
        voice_id: str,
        *,
        text: str,
        model_id: Optional[str] = SENTINEL,
        language_code: Union[str, None] = SENTINEL,
        voice_settings: Union[VoiceSettings, None] = SENTINEL,
        pronunciation_dictionary_locators: Union[
            List[PronunciationDictionaryVersionLocator], None
        ] = SENTINEL,
        seed: Union[int, None] = SENTINEL,
        previous_text: Union[str, None] = SENTINEL,
        next_text: Union[str, None] = SENTINEL,
        previous_request_ids: Union[List[str], None] = SENTINEL,
        next_request_ids: Union[List[str], None] = SENTINEL,
        use_pvc_as_ivc: Union[bool, None] = SENTINEL,
        apply_text_normalization: Optional[
            BodyTextToSpeechFullApplyTextNormalization
        ] = SENTINEL,
        apply_language_text_normalization: Optional[bool] = SENTINEL,
        audio_effects: Union[EffectsSpecInput, None] = SENTINEL,
        enable_logging: Union[bool, None] = SENTINEL,
        optimize_streaming_latency: Union[int, None] = SENTINEL,
        output_format: Union[OutputFormatOfTheGeneratedAudio2, None] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[Generator[bytes, None, None]]:
        _call_client = self._client._for_one_call()
        data = TextToSpeechClient.convert(
            _call_client,
            voice_id,
            text=text,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "model_id": model_id,
                        "language_code": language_code,
                        "voice_settings": voice_settings,
                        "pronunciation_dictionary_locators": pronunciation_dictionary_locators,
                        "seed": seed,
                        "previous_text": previous_text,
                        "next_text": next_text,
                        "previous_request_ids": previous_request_ids,
                        "next_request_ids": next_request_ids,
                        "use_pvc_as_ivc": use_pvc_as_ivc,
                        "apply_text_normalization": apply_text_normalization,
                        "apply_language_text_normalization": apply_language_text_normalization,
                        "audio_effects": audio_effects,
                        "enable_logging": enable_logging,
                        "optimize_streaming_latency": optimize_streaming_latency,
                        "output_format": output_format,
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
        voice_id: str,
        *,
        text: str,
        model_id: Optional[str] = SENTINEL,
        language_code: Union[str, None] = SENTINEL,
        voice_settings: Optional[VoiceSettings] = SENTINEL,
        pronunciation_dictionary_locators: Optional[
            List[PronunciationDictionaryVersionLocator]
        ] = SENTINEL,
        seed: Union[int, None] = SENTINEL,
        previous_text: Union[str, None] = SENTINEL,
        next_text: Union[str, None] = SENTINEL,
        previous_request_ids: Optional[List[str]] = SENTINEL,
        next_request_ids: Optional[List[str]] = SENTINEL,
        use_pvc_as_ivc: Union[bool, None] = SENTINEL,
        apply_text_normalization: Optional[
            BodyTextToSpeechFullWithTimestampsApplyTextNormalization
        ] = SENTINEL,
        apply_language_text_normalization: Optional[bool] = SENTINEL,
        audio_effects: Optional[EffectsSpecInput] = SENTINEL,
        enable_logging: Union[bool, None] = SENTINEL,
        optimize_streaming_latency: Union[int, None] = SENTINEL,
        output_format: Union[OutputFormatOfTheGeneratedAudio3, None] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[AudioWithTimestampsResponse]:
        data = TextToSpeechClient.convert_with_timestamps(
            self._client,
            voice_id,
            text=text,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "model_id": model_id,
                        "language_code": language_code,
                        "voice_settings": voice_settings,
                        "pronunciation_dictionary_locators": pronunciation_dictionary_locators,
                        "seed": seed,
                        "previous_text": previous_text,
                        "next_text": next_text,
                        "previous_request_ids": previous_request_ids,
                        "next_request_ids": next_request_ids,
                        "use_pvc_as_ivc": use_pvc_as_ivc,
                        "apply_text_normalization": apply_text_normalization,
                        "apply_language_text_normalization": apply_language_text_normalization,
                        "audio_effects": audio_effects,
                        "enable_logging": enable_logging,
                        "optimize_streaming_latency": optimize_streaming_latency,
                        "output_format": output_format,
                    }.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)

    def stream(
        self,
        voice_id: str,
        *,
        text: str,
        model_id: Optional[str] = SENTINEL,
        language_code: Union[str, None] = SENTINEL,
        voice_settings: Optional[VoiceSettings] = SENTINEL,
        pronunciation_dictionary_locators: Union[
            List[PronunciationDictionaryVersionLocator], None
        ] = SENTINEL,
        seed: Union[int, None] = SENTINEL,
        previous_text: Union[str, None] = SENTINEL,
        next_text: Union[str, None] = SENTINEL,
        previous_request_ids: Union[List[str], None] = SENTINEL,
        next_request_ids: Union[List[str], None] = SENTINEL,
        use_pvc_as_ivc: Union[bool, None] = SENTINEL,
        apply_text_normalization: Optional[
            BodyTextToSpeechStreamApplyTextNormalization
        ] = SENTINEL,
        apply_language_text_normalization: Optional[bool] = SENTINEL,
        audio_effects: Optional[EffectsSpecInput] = SENTINEL,
        enable_logging: Union[bool, None] = SENTINEL,
        optimize_streaming_latency: Union[int, None] = SENTINEL,
        output_format: Union[OutputFormatOfTheGeneratedAudio4, None] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[Generator[bytes, None, None]]:
        _call_client = self._client._for_one_call()
        data = TextToSpeechClient.stream(
            _call_client,
            voice_id,
            text=text,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "model_id": model_id,
                        "language_code": language_code,
                        "voice_settings": voice_settings,
                        "pronunciation_dictionary_locators": pronunciation_dictionary_locators,
                        "seed": seed,
                        "previous_text": previous_text,
                        "next_text": next_text,
                        "previous_request_ids": previous_request_ids,
                        "next_request_ids": next_request_ids,
                        "use_pvc_as_ivc": use_pvc_as_ivc,
                        "apply_text_normalization": apply_text_normalization,
                        "apply_language_text_normalization": apply_language_text_normalization,
                        "audio_effects": audio_effects,
                        "enable_logging": enable_logging,
                        "optimize_streaming_latency": optimize_streaming_latency,
                        "output_format": output_format,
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
        voice_id: str,
        *,
        text: str,
        model_id: Optional[str] = SENTINEL,
        language_code: Union[str, None] = SENTINEL,
        voice_settings: Optional[VoiceSettings] = SENTINEL,
        pronunciation_dictionary_locators: Union[
            List[PronunciationDictionaryVersionLocator], None
        ] = SENTINEL,
        seed: Union[int, None] = SENTINEL,
        previous_text: Union[str, None] = SENTINEL,
        next_text: Union[str, None] = SENTINEL,
        previous_request_ids: Union[List[str], None] = SENTINEL,
        next_request_ids: Union[List[str], None] = SENTINEL,
        use_pvc_as_ivc: Union[bool, None] = SENTINEL,
        apply_text_normalization: Optional[
            BodyTextToSpeechStreamWithTimestampsApplyTextNormalization
        ] = SENTINEL,
        apply_language_text_normalization: Optional[bool] = SENTINEL,
        audio_effects: Optional[EffectsSpecInput] = SENTINEL,
        enable_logging: Union[bool, None] = SENTINEL,
        optimize_streaming_latency: Union[int, None] = SENTINEL,
        output_format: Union[StreamWithTimestampsOutputFormat, None] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[Generator[StreamingAudioChunkWithTimestampsResponse, None, None]]:
        _call_client = self._client._for_one_call()
        data = TextToSpeechClient.stream_with_timestamps(
            _call_client,
            voice_id,
            text=text,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "model_id": model_id,
                        "language_code": language_code,
                        "voice_settings": voice_settings,
                        "pronunciation_dictionary_locators": pronunciation_dictionary_locators,
                        "seed": seed,
                        "previous_text": previous_text,
                        "next_text": next_text,
                        "previous_request_ids": previous_request_ids,
                        "next_request_ids": next_request_ids,
                        "use_pvc_as_ivc": use_pvc_as_ivc,
                        "apply_text_normalization": apply_text_normalization,
                        "apply_language_text_normalization": apply_language_text_normalization,
                        "audio_effects": audio_effects,
                        "enable_logging": enable_logging,
                        "optimize_streaming_latency": optimize_streaming_latency,
                        "output_format": output_format,
                    }.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )
        return HttpResponse(
            data=data, response_source=lambda: _call_client._last_response
        )

    @contextmanager
    def realtime(
        self,
        voice_id: str,
        *,
        authorization: Optional[str] = None,
        single_use_token: Optional[str] = None,
        model_id: Optional[str] = None,
        language_code: Optional[str] = None,
        enable_logging: Optional[bool] = None,
        output_format: Optional[str] = None,
        inactivity_timeout: Optional[int] = None,
        sync_alignment: Optional[bool] = None,
        auto_mode: Optional[bool] = None,
        apply_text_normalization: Optional[
            TextToSpeechRealtimeApplyTextNormalization
        ] = None,
        seed: Optional[int] = None,
        enable_ssml_parsing: Optional[bool] = None,
        request_options: Optional[RequestOptions] = None,
    ) -> Iterator["V1TextToSpeechVoiceIdStreamInputSocketClient"]:
        """
        Open a websocket connection to /v1/text-to-speech/{voice_id}/stream-input, delegating to the client's connect.
        """
        with self._client.realtime(
            voice_id,
            authorization=authorization,
            single_use_token=single_use_token,
            model_id=model_id,
            language_code=language_code,
            enable_logging=enable_logging,
            output_format=output_format,
            inactivity_timeout=inactivity_timeout,
            sync_alignment=sync_alignment,
            auto_mode=auto_mode,
            apply_text_normalization=apply_text_normalization,
            seed=seed,
            enable_ssml_parsing=enable_ssml_parsing,
            request_options=request_options,
        ) as socket:
            yield socket


class AsyncTextToSpeechClient(TextToSpeechClient):
    """
    Async wrapper for TextToSpeechClient. Mirrors the sync client's endpoints (awaitable) and, for a
    resource with sub-resources, its lazy child accessors (returning the async child clients).
    """

    @property
    def with_raw_response(self) -> "AsyncRawTextToSpeechClient":  # type: ignore[override]
        """
        Returns an async raw-response client whose methods mirror this resource but return
        ``HttpResponse[T]`` (parsed body plus the raw status code and headers).
        """
        return AsyncRawTextToSpeechClient(self)

    def convert(  # type: ignore[override]
        self,
        voice_id: str,
        *,
        text: str,
        model_id: Optional[str] = SENTINEL,
        language_code: Union[str, None] = SENTINEL,
        voice_settings: Union[VoiceSettings, None] = SENTINEL,
        pronunciation_dictionary_locators: Union[
            List[PronunciationDictionaryVersionLocator], None
        ] = SENTINEL,
        seed: Union[int, None] = SENTINEL,
        previous_text: Union[str, None] = SENTINEL,
        next_text: Union[str, None] = SENTINEL,
        previous_request_ids: Union[List[str], None] = SENTINEL,
        next_request_ids: Union[List[str], None] = SENTINEL,
        use_pvc_as_ivc: Union[bool, None] = SENTINEL,
        apply_text_normalization: Optional[
            BodyTextToSpeechFullApplyTextNormalization
        ] = SENTINEL,
        apply_language_text_normalization: Optional[bool] = SENTINEL,
        audio_effects: Union[EffectsSpecInput, None] = SENTINEL,
        enable_logging: Union[bool, None] = SENTINEL,
        optimize_streaming_latency: Union[int, None] = SENTINEL,
        output_format: Union[OutputFormatOfTheGeneratedAudio2, None] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> AsyncGenerator[bytes, None]:
        """
        Converts text into speech using a voice of your choice and returns audio.

        Parameters
        ----------
        voice_id : str
            ID of the voice to be used. Use the [Get voices](/docs/api-reference/voices/search) endpoint list all the available voices.

        text : str
            The text that will get converted into speech.

        model_id : typing.Optional[str]
            Identifier of the model that will be used, you can query them using GET /v1/models. The model needs to have support for text to speech, you can check this using the can_do_text_to_speech property.

        language_code : typing.Optional[str]
            Language code (ISO 639-1) used to enforce a language for the model and text normalization. If the model does not support the provided language code, it will be ignored. This parameter is not supported for multilingual_v2 models.

        voice_settings : typing.Optional[VoiceSettings]
            Voice settings overriding stored settings for the given voice. They are applied only on the given request.

        pronunciation_dictionary_locators : typing.Optional[typing.Sequence[PronunciationDictionaryVersionLocator]]
            A list of pronunciation dictionary locators (id, version_id) to be applied to the text. They will be applied in order. You may have up to 3 locators per request

        seed : typing.Optional[int]
            If specified, our system will make a best effort to sample deterministically, such that repeated requests with the same seed and parameters should return the same result. Determinism is not guaranteed. Must be integer between 0 and 4294967295.

        previous_text : typing.Optional[str]
            The text that came before the text of the current request. Can be used to improve the speech's continuity when concatenating together multiple generations or to influence the speech's continuity in the current generation.

        next_text : typing.Optional[str]
            The text that comes after the text of the current request. Can be used to improve the speech's continuity when concatenating together multiple generations or to influence the speech's continuity in the current generation.

        previous_request_ids : typing.Optional[typing.Sequence[str]]
            A list of request_id of the samples that were generated before this generation. Can be used to improve the speech's continuity when splitting up a large task into multiple requests. The results will be best when the same model is used across the generations. In case both previous_text and previous_request_ids is send, previous_text will be ignored. A maximum of 3 request_ids can be sent.

        next_request_ids : typing.Optional[typing.Sequence[str]]
            A list of request_id of the samples that come after this generation. next_request_ids is especially useful for maintaining the speech's continuity when regenerating a sample that has had some audio quality issues. For example, if you have generated 3 speech clips, and you want to improve clip 2, passing the request id of clip 3 as a next_request_id (and that of clip 1 as a previous_request_id) will help maintain natural flow in the combined speech. The results will be best when the same model is used across the generations. In case both next_text and next_request_ids is send, next_text will be ignored. A maximum of 3 request_ids can be sent.

        use_pvc_as_ivc : typing.Optional[bool]
            Whether to use the IVC version of a professional voice. This may improve expressiveness and reduce latency.

        apply_text_normalization : typing.Optional[BodyTextToSpeechFullApplyTextNormalization]
            This parameter controls text normalization with three modes: 'auto', 'on', and 'off'. When set to 'auto', the system will automatically decide whether to apply text normalization (e.g., spelling out numbers). With 'on', text normalization will always be applied, while with 'off', it will be skipped.

        apply_language_text_normalization : typing.Optional[bool]
            This parameter controls language text normalization. This helps with proper pronunciation of text in some supported languages. WARNING: This parameter can heavily increase the latency of the request. Currently only supported for Japanese.

        audio_effects : typing.Optional[EffectsSpecInput]
            Audio effects applied to the generated audio. Unknown IDs return 404 with `param` naming the field. Reverb (`environment_id` with `send_level` above 0) and a non-zero `pan` produce stereo audio and are rejected with 400 for `ulaw_*`, `alaw_*`, and `pcm_*` output formats. Effects don't change the cost of the request.

        enable_logging : typing.Optional[bool]
            When enable_logging is set to false zero retention mode will be used for the request. This will mean history features are unavailable for this request, including request stitching. Zero retention mode may only be used by enterprise customers.

        optimize_streaming_latency : typing.Optional[int]
            You can turn on latency optimizations at some cost of quality. The best possible final latency varies by model. Possible values:
            0 - default mode (no latency optimizations)
            1 - normal latency optimizations (about 50% of possible latency improvement of option 3)
            2 - strong latency optimizations (about 75% of possible latency improvement of option 3)
            3 - max latency optimizations
            4 - max latency optimizations, but also with text normalizer turned off for even more latency savings (best latency, but can mispronounce eg numbers and dates).

            Defaults to None.

        output_format : typing.Optional[OutputFormatOfTheGeneratedAudio2]
            Output format of the generated audio. Formatted as codec_sample_rate_bitrate. So an mp3 with 22.05kHz sample rate at 32kbs is represented as mp3_22050_32. MP3 with 192kbps bitrate requires you to be subscribed to Creator tier or above. PCM and WAV formats with 44.1kHz sample rate requires you to be subscribed to Pro tier or above. Note that the μ-law format (sometimes written mu-law, often approximated as u-law) is commonly used for Twilio audio inputs.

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
        from elevenlabs.types import OutputFormatOfTheGeneratedAudio2

        client = AsyncElevenLabs(
            environment=ElevenLabsEnvironment.PRODUCTION,
        )


        async def main() -> None:
            async for chunk in client.text_to_speech.convert(
                voice_id="JBFqnCBsd6RMkjVDRZzb",
                enable_logging=True,
                optimize_streaming_latency=10,
                output_format="mp3_44100_128",
                text="The first move is what sets everything in motion.",
                model_id="eleven_multilingual_v2",
            ):
                print(chunk)


        asyncio.run(main())
        """
        sync_generator = super().convert(
            voice_id,
            text=text,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "model_id": model_id,
                        "language_code": language_code,
                        "voice_settings": voice_settings,
                        "pronunciation_dictionary_locators": pronunciation_dictionary_locators,
                        "seed": seed,
                        "previous_text": previous_text,
                        "next_text": next_text,
                        "previous_request_ids": previous_request_ids,
                        "next_request_ids": next_request_ids,
                        "use_pvc_as_ivc": use_pvc_as_ivc,
                        "apply_text_normalization": apply_text_normalization,
                        "apply_language_text_normalization": apply_language_text_normalization,
                        "audio_effects": audio_effects,
                        "enable_logging": enable_logging,
                        "optimize_streaming_latency": optimize_streaming_latency,
                        "output_format": output_format,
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
        voice_id: str,
        *,
        text: str,
        model_id: Optional[str] = SENTINEL,
        language_code: Union[str, None] = SENTINEL,
        voice_settings: Optional[VoiceSettings] = SENTINEL,
        pronunciation_dictionary_locators: Optional[
            List[PronunciationDictionaryVersionLocator]
        ] = SENTINEL,
        seed: Union[int, None] = SENTINEL,
        previous_text: Union[str, None] = SENTINEL,
        next_text: Union[str, None] = SENTINEL,
        previous_request_ids: Optional[List[str]] = SENTINEL,
        next_request_ids: Optional[List[str]] = SENTINEL,
        use_pvc_as_ivc: Union[bool, None] = SENTINEL,
        apply_text_normalization: Optional[
            BodyTextToSpeechFullWithTimestampsApplyTextNormalization
        ] = SENTINEL,
        apply_language_text_normalization: Optional[bool] = SENTINEL,
        audio_effects: Optional[EffectsSpecInput] = SENTINEL,
        enable_logging: Union[bool, None] = SENTINEL,
        optimize_streaming_latency: Union[int, None] = SENTINEL,
        output_format: Union[OutputFormatOfTheGeneratedAudio3, None] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> Awaitable[AudioWithTimestampsResponse]:
        """
        Generate speech from text with precise character-level timing information for audio-text synchronization.

        Parameters
        ----------
        voice_id : str
            Voice ID to be used, you can use https://api.elevenlabs.io/v1/voices to list all the available voices.

        text : str
            The text that will get converted into speech.

        model_id : typing.Optional[str]
            Identifier of the model that will be used, you can query them using GET /v1/models. The model needs to have support for text to speech, you can check this using the can_do_text_to_speech property.

        language_code : typing.Optional[str]
            Language code (ISO 639-1) used to enforce a language for the model and text normalization. If the model does not support the provided language code, it will be ignored. This parameter is not supported for multilingual_v2 models.

        voice_settings : typing.Optional[VoiceSettings]
            Voice settings overriding stored settings for the given voice. They are applied only on the given request.

        pronunciation_dictionary_locators : typing.Optional[typing.Sequence[PronunciationDictionaryVersionLocator]]
            A list of pronunciation dictionary locators (id, version_id) to be applied to the text. They will be applied in order. You may have up to 3 locators per request

        seed : typing.Optional[int]
            If specified, our system will make a best effort to sample deterministically, such that repeated requests with the same seed and parameters should return the same result. Determinism is not guaranteed. Must be integer between 0 and 4294967295.

        previous_text : typing.Optional[str]
            The text that came before the text of the current request. Can be used to improve the speech's continuity when concatenating together multiple generations or to influence the speech's continuity in the current generation.

        next_text : typing.Optional[str]
            The text that comes after the text of the current request. Can be used to improve the speech's continuity when concatenating together multiple generations or to influence the speech's continuity in the current generation.

        previous_request_ids : typing.Optional[typing.Sequence[str]]
            A list of request_id of the samples that were generated before this generation. Can be used to improve the speech's continuity when splitting up a large task into multiple requests. The results will be best when the same model is used across the generations. In case both previous_text and previous_request_ids is send, previous_text will be ignored. A maximum of 3 request_ids can be sent.

        next_request_ids : typing.Optional[typing.Sequence[str]]
            A list of request_id of the samples that come after this generation. next_request_ids is especially useful for maintaining the speech's continuity when regenerating a sample that has had some audio quality issues. For example, if you have generated 3 speech clips, and you want to improve clip 2, passing the request id of clip 3 as a next_request_id (and that of clip 1 as a previous_request_id) will help maintain natural flow in the combined speech. The results will be best when the same model is used across the generations. In case both next_text and next_request_ids is send, next_text will be ignored. A maximum of 3 request_ids can be sent.

        use_pvc_as_ivc : typing.Optional[bool]
            Whether to use the IVC version of a professional voice. This may improve expressiveness and reduce latency.

        apply_text_normalization : typing.Optional[BodyTextToSpeechFullWithTimestampsApplyTextNormalization]
            This parameter controls text normalization with three modes: 'auto', 'on', and 'off'. When set to 'auto', the system will automatically decide whether to apply text normalization (e.g., spelling out numbers). With 'on', text normalization will always be applied, while with 'off', it will be skipped.

        apply_language_text_normalization : typing.Optional[bool]
            This parameter controls language text normalization. This helps with proper pronunciation of text in some supported languages. WARNING: This parameter can heavily increase the latency of the request. Currently only supported for Japanese.

        audio_effects : typing.Optional[EffectsSpecInput]
            Audio effects applied to the generated audio. Unknown IDs return 404 with `param` naming the field. Reverb (`environment_id` with `send_level` above 0) and a non-zero `pan` produce stereo audio and are rejected with 400 for `ulaw_*`, `alaw_*`, and `pcm_*` output formats. Effects don't change the cost of the request.

        enable_logging : typing.Optional[bool]
            When enable_logging is set to false zero retention mode will be used for the request. This will mean history features are unavailable for this request, including request stitching. Zero retention mode may only be used by enterprise customers.

        optimize_streaming_latency : typing.Optional[int]
            You can turn on latency optimizations at some cost of quality. The best possible final latency varies by model. Possible values:
            0 - default mode (no latency optimizations)
            1 - normal latency optimizations (about 50% of possible latency improvement of option 3)
            2 - strong latency optimizations (about 75% of possible latency improvement of option 3)
            3 - max latency optimizations
            4 - max latency optimizations, but also with text normalizer turned off for even more latency savings (best latency, but can mispronounce eg numbers and dates).

            Defaults to None.

        output_format : typing.Optional[OutputFormatOfTheGeneratedAudio3]
            Output format of the generated audio. Formatted as codec_sample_rate_bitrate. So an mp3 with 22.05kHz sample rate at 32kbs is represented as mp3_22050_32. MP3 with 192kbps bitrate requires you to be subscribed to Creator tier or above. PCM and WAV formats with 44.1kHz sample rate requires you to be subscribed to Pro tier or above. Note that the μ-law format (sometimes written mu-law, often approximated as u-law) is commonly used for Twilio audio inputs.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AudioWithTimestampsResponse
            Successful Response

        Examples
        --------
        import asyncio

        from elevenlabs import AsyncElevenLabs
        from elevenlabs.environment import ElevenLabsEnvironment
        from elevenlabs.types import OutputFormatOfTheGeneratedAudio3

        client = AsyncElevenLabs(
            environment=ElevenLabsEnvironment.PRODUCTION,
        )


        async def main() -> None:
            await client.text_to_speech.convert_with_timestamps(
                voice_id="21m00Tcm4TlvDq8ikWAM",
                enable_logging=True,
                optimize_streaming_latency=6,
                output_format="alaw_8000",
                text="This is a test for the API of ElevenLabs.",
                model_id="eleven_multilingual_v2",
            )


        asyncio.run(main())
        """
        return to_async(super().convert_with_timestamps)(
            voice_id,
            text=text,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "model_id": model_id,
                        "language_code": language_code,
                        "voice_settings": voice_settings,
                        "pronunciation_dictionary_locators": pronunciation_dictionary_locators,
                        "seed": seed,
                        "previous_text": previous_text,
                        "next_text": next_text,
                        "previous_request_ids": previous_request_ids,
                        "next_request_ids": next_request_ids,
                        "use_pvc_as_ivc": use_pvc_as_ivc,
                        "apply_text_normalization": apply_text_normalization,
                        "apply_language_text_normalization": apply_language_text_normalization,
                        "audio_effects": audio_effects,
                        "enable_logging": enable_logging,
                        "optimize_streaming_latency": optimize_streaming_latency,
                        "output_format": output_format,
                    }.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )

    def stream(  # type: ignore[override]
        self,
        voice_id: str,
        *,
        text: str,
        model_id: Optional[str] = SENTINEL,
        language_code: Union[str, None] = SENTINEL,
        voice_settings: Optional[VoiceSettings] = SENTINEL,
        pronunciation_dictionary_locators: Union[
            List[PronunciationDictionaryVersionLocator], None
        ] = SENTINEL,
        seed: Union[int, None] = SENTINEL,
        previous_text: Union[str, None] = SENTINEL,
        next_text: Union[str, None] = SENTINEL,
        previous_request_ids: Union[List[str], None] = SENTINEL,
        next_request_ids: Union[List[str], None] = SENTINEL,
        use_pvc_as_ivc: Union[bool, None] = SENTINEL,
        apply_text_normalization: Optional[
            BodyTextToSpeechStreamApplyTextNormalization
        ] = SENTINEL,
        apply_language_text_normalization: Optional[bool] = SENTINEL,
        audio_effects: Optional[EffectsSpecInput] = SENTINEL,
        enable_logging: Union[bool, None] = SENTINEL,
        optimize_streaming_latency: Union[int, None] = SENTINEL,
        output_format: Union[OutputFormatOfTheGeneratedAudio4, None] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> AsyncGenerator[bytes, None]:
        """
        Converts text into speech using a voice of your choice and returns audio as an audio stream.

        Parameters
        ----------
        voice_id : str
            ID of the voice to be used. Use the [Get voices](/docs/api-reference/voices/search) endpoint list all the available voices.

        text : str
            The text that will get converted into speech.

        model_id : typing.Optional[str]
            Identifier of the model that will be used, you can query them using GET /v1/models. The model needs to have support for text to speech, you can check this using the can_do_text_to_speech property.

        language_code : typing.Optional[str]
            Language code (ISO 639-1) used to enforce a language for the model and text normalization. If the model does not support the provided language code, it will be ignored. This parameter is not supported for multilingual_v2 models.

        voice_settings : typing.Optional[VoiceSettings]
            Voice settings overriding stored settings for the given voice. They are applied only on the given request.

        pronunciation_dictionary_locators : typing.Optional[typing.Sequence[PronunciationDictionaryVersionLocator]]
            A list of pronunciation dictionary locators (id, version_id) to be applied to the text. They will be applied in order. You may have up to 3 locators per request

        seed : typing.Optional[int]
            If specified, our system will make a best effort to sample deterministically, such that repeated requests with the same seed and parameters should return the same result. Determinism is not guaranteed. Must be integer between 0 and 4294967295.

        previous_text : typing.Optional[str]
            The text that came before the text of the current request. Can be used to improve the speech's continuity when concatenating together multiple generations or to influence the speech's continuity in the current generation.

        next_text : typing.Optional[str]
            The text that comes after the text of the current request. Can be used to improve the speech's continuity when concatenating together multiple generations or to influence the speech's continuity in the current generation.

        previous_request_ids : typing.Optional[typing.Sequence[str]]
            A list of request_id of the samples that were generated before this generation. Can be used to improve the speech's continuity when splitting up a large task into multiple requests. The results will be best when the same model is used across the generations. In case both previous_text and previous_request_ids is send, previous_text will be ignored. A maximum of 3 request_ids can be sent.

        next_request_ids : typing.Optional[typing.Sequence[str]]
            A list of request_id of the samples that come after this generation. next_request_ids is especially useful for maintaining the speech's continuity when regenerating a sample that has had some audio quality issues. For example, if you have generated 3 speech clips, and you want to improve clip 2, passing the request id of clip 3 as a next_request_id (and that of clip 1 as a previous_request_id) will help maintain natural flow in the combined speech. The results will be best when the same model is used across the generations. In case both next_text and next_request_ids is send, next_text will be ignored. A maximum of 3 request_ids can be sent.

        use_pvc_as_ivc : typing.Optional[bool]
            Whether to use the IVC version of a professional voice. This may improve expressiveness and reduce latency.

        apply_text_normalization : typing.Optional[BodyTextToSpeechStreamApplyTextNormalization]
            This parameter controls text normalization with three modes: 'auto', 'on', and 'off'. When set to 'auto', the system will automatically decide whether to apply text normalization (e.g., spelling out numbers). With 'on', text normalization will always be applied, while with 'off', it will be skipped.

        apply_language_text_normalization : typing.Optional[bool]
            This parameter controls language text normalization. This helps with proper pronunciation of text in some supported languages. WARNING: This parameter can heavily increase the latency of the request. Currently only supported for Japanese.

        audio_effects : typing.Optional[EffectsSpecInput]
            Audio effects applied to the generated audio. Unknown IDs return 404 with `param` naming the field. Reverb (`environment_id` with `send_level` above 0) and a non-zero `pan` produce stereo audio and are rejected with 400 for `ulaw_*`, `alaw_*`, and `pcm_*` output formats. Effects don't change the cost of the request.

        enable_logging : typing.Optional[bool]
            When enable_logging is set to false zero retention mode will be used for the request. This will mean history features are unavailable for this request, including request stitching. Zero retention mode may only be used by enterprise customers.

        optimize_streaming_latency : typing.Optional[int]
            You can turn on latency optimizations at some cost of quality. The best possible final latency varies by model. Possible values:
            0 - default mode (no latency optimizations)
            1 - normal latency optimizations (about 50% of possible latency improvement of option 3)
            2 - strong latency optimizations (about 75% of possible latency improvement of option 3)
            3 - max latency optimizations
            4 - max latency optimizations, but also with text normalizer turned off for even more latency savings (best latency, but can mispronounce eg numbers and dates).

            Defaults to None.

        output_format : typing.Optional[OutputFormatOfTheGeneratedAudio4]
            Output format of the generated audio. Formatted as codec_sample_rate_bitrate. So an mp3 with 22.05kHz sample rate at 32kbs is represented as mp3_22050_32. MP3 with 192kbps bitrate requires you to be subscribed to Creator tier or above. PCM with 44.1kHz sample rate requires you to be subscribed to Pro tier or above. Note that the μ-law format (sometimes written mu-law, often approximated as u-law) is commonly used for Twilio audio inputs.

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
        from elevenlabs.types import OutputFormatOfTheGeneratedAudio4

        client = AsyncElevenLabs(
            environment=ElevenLabsEnvironment.PRODUCTION,
        )


        async def main() -> None:
            async for chunk in client.text_to_speech.stream(
                voice_id="JBFqnCBsd6RMkjVDRZzb",
                enable_logging=True,
                optimize_streaming_latency=0,
                output_format="mp3_44100_128",
                text="The first move is what sets everything in motion.",
                model_id="eleven_multilingual_v2",
            ):
                print(chunk)


        asyncio.run(main())
        """
        sync_generator = super().stream(
            voice_id,
            text=text,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "model_id": model_id,
                        "language_code": language_code,
                        "voice_settings": voice_settings,
                        "pronunciation_dictionary_locators": pronunciation_dictionary_locators,
                        "seed": seed,
                        "previous_text": previous_text,
                        "next_text": next_text,
                        "previous_request_ids": previous_request_ids,
                        "next_request_ids": next_request_ids,
                        "use_pvc_as_ivc": use_pvc_as_ivc,
                        "apply_text_normalization": apply_text_normalization,
                        "apply_language_text_normalization": apply_language_text_normalization,
                        "audio_effects": audio_effects,
                        "enable_logging": enable_logging,
                        "optimize_streaming_latency": optimize_streaming_latency,
                        "output_format": output_format,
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
        voice_id: str,
        *,
        text: str,
        model_id: Optional[str] = SENTINEL,
        language_code: Union[str, None] = SENTINEL,
        voice_settings: Optional[VoiceSettings] = SENTINEL,
        pronunciation_dictionary_locators: Union[
            List[PronunciationDictionaryVersionLocator], None
        ] = SENTINEL,
        seed: Union[int, None] = SENTINEL,
        previous_text: Union[str, None] = SENTINEL,
        next_text: Union[str, None] = SENTINEL,
        previous_request_ids: Union[List[str], None] = SENTINEL,
        next_request_ids: Union[List[str], None] = SENTINEL,
        use_pvc_as_ivc: Union[bool, None] = SENTINEL,
        apply_text_normalization: Optional[
            BodyTextToSpeechStreamWithTimestampsApplyTextNormalization
        ] = SENTINEL,
        apply_language_text_normalization: Optional[bool] = SENTINEL,
        audio_effects: Optional[EffectsSpecInput] = SENTINEL,
        enable_logging: Union[bool, None] = SENTINEL,
        optimize_streaming_latency: Union[int, None] = SENTINEL,
        output_format: Union[StreamWithTimestampsOutputFormat, None] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> AsyncGenerator[StreamingAudioChunkWithTimestampsResponse, None]:
        """
        Converts text into speech using a voice of your choice and returns a stream of JSONs containing audio as a base64 encoded string together with information on when which character was spoken.

        Parameters
        ----------
        voice_id : str
            ID of the voice to be used. Use the [Get voices](/docs/api-reference/voices/search) endpoint list all the available voices.

        text : str
            The text that will get converted into speech.

        model_id : typing.Optional[str]
            Identifier of the model that will be used, you can query them using GET /v1/models. The model needs to have support for text to speech, you can check this using the can_do_text_to_speech property.

        language_code : typing.Optional[str]
            Language code (ISO 639-1) used to enforce a language for the model and text normalization. If the model does not support the provided language code, it will be ignored. This parameter is not supported for multilingual_v2 models.

        voice_settings : typing.Optional[VoiceSettings]
            Voice settings overriding stored settings for the given voice. They are applied only on the given request.

        pronunciation_dictionary_locators : typing.Optional[typing.Sequence[PronunciationDictionaryVersionLocator]]
            A list of pronunciation dictionary locators (id, version_id) to be applied to the text. They will be applied in order. You may have up to 3 locators per request

        seed : typing.Optional[int]
            If specified, our system will make a best effort to sample deterministically, such that repeated requests with the same seed and parameters should return the same result. Determinism is not guaranteed. Must be integer between 0 and 4294967295.

        previous_text : typing.Optional[str]
            The text that came before the text of the current request. Can be used to improve the speech's continuity when concatenating together multiple generations or to influence the speech's continuity in the current generation.

        next_text : typing.Optional[str]
            The text that comes after the text of the current request. Can be used to improve the speech's continuity when concatenating together multiple generations or to influence the speech's continuity in the current generation.

        previous_request_ids : typing.Optional[typing.Sequence[str]]
            A list of request_id of the samples that were generated before this generation. Can be used to improve the speech's continuity when splitting up a large task into multiple requests. The results will be best when the same model is used across the generations. In case both previous_text and previous_request_ids is send, previous_text will be ignored. A maximum of 3 request_ids can be sent.

        next_request_ids : typing.Optional[typing.Sequence[str]]
            A list of request_id of the samples that come after this generation. next_request_ids is especially useful for maintaining the speech's continuity when regenerating a sample that has had some audio quality issues. For example, if you have generated 3 speech clips, and you want to improve clip 2, passing the request id of clip 3 as a next_request_id (and that of clip 1 as a previous_request_id) will help maintain natural flow in the combined speech. The results will be best when the same model is used across the generations. In case both next_text and next_request_ids is send, next_text will be ignored. A maximum of 3 request_ids can be sent.

        use_pvc_as_ivc : typing.Optional[bool]
            Whether to use the IVC version of a professional voice. This may improve expressiveness and reduce latency.

        apply_text_normalization : typing.Optional[BodyTextToSpeechStreamWithTimestampsApplyTextNormalization]
            This parameter controls text normalization with three modes: 'auto', 'on', and 'off'. When set to 'auto', the system will automatically decide whether to apply text normalization (e.g., spelling out numbers). With 'on', text normalization will always be applied, while with 'off', it will be skipped.

        apply_language_text_normalization : typing.Optional[bool]
            This parameter controls language text normalization. This helps with proper pronunciation of text in some supported languages. WARNING: This parameter can heavily increase the latency of the request. Currently only supported for Japanese.

        audio_effects : typing.Optional[EffectsSpecInput]
            Audio effects applied to the generated audio. Unknown IDs return 404 with `param` naming the field. Reverb (`environment_id` with `send_level` above 0) and a non-zero `pan` produce stereo audio and are rejected with 400 for `ulaw_*`, `alaw_*`, and `pcm_*` output formats. Effects don't change the cost of the request.

        enable_logging : typing.Optional[bool]
            When enable_logging is set to false zero retention mode will be used for the request. This will mean history features are unavailable for this request, including request stitching. Zero retention mode may only be used by enterprise customers.

        optimize_streaming_latency : typing.Optional[int]
            You can turn on latency optimizations at some cost of quality. The best possible final latency varies by model. Possible values:
            0 - default mode (no latency optimizations)
            1 - normal latency optimizations (about 50% of possible latency improvement of option 3)
            2 - strong latency optimizations (about 75% of possible latency improvement of option 3)
            3 - max latency optimizations
            4 - max latency optimizations, but also with text normalizer turned off for even more latency savings (best latency, but can mispronounce eg numbers and dates).

            Defaults to None.

        output_format : typing.Optional[StreamWithTimestampsOutputFormat]
            Output format of the generated audio. Formatted as codec_sample_rate_bitrate. So an mp3 with 22.05kHz sample rate at 32kbs is represented as mp3_22050_32. MP3 with 192kbps bitrate requires you to be subscribed to Creator tier or above. PCM with 44.1kHz sample rate requires you to be subscribed to Pro tier or above. Note that the μ-law format (sometimes written mu-law, often approximated as u-law) is commonly used for Twilio audio inputs.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.AsyncIterator[StreamingAudioChunkWithTimestampsResponse]
            Stream of transcription chunks

        Examples
        --------
        import asyncio

        from elevenlabs import AsyncElevenLabs
        from elevenlabs.environment import ElevenLabsEnvironment
        from elevenlabs.types import StreamWithTimestampsOutputFormat

        client = AsyncElevenLabs(
            environment=ElevenLabsEnvironment.PRODUCTION,
        )


        async def main() -> None:
            async for chunk in client.text_to_speech.stream_with_timestamps(
                voice_id="JBFqnCBsd6RMkjVDRZzb",
                enable_logging=True,
                optimize_streaming_latency=8,
                output_format="mp3_44100_128",
                text="The first move is what sets everything in motion.",
                model_id="eleven_multilingual_v2",
            ):
                print(chunk)


        asyncio.run(main())
        """
        sync_generator = super().stream_with_timestamps(
            voice_id,
            text=text,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "model_id": model_id,
                        "language_code": language_code,
                        "voice_settings": voice_settings,
                        "pronunciation_dictionary_locators": pronunciation_dictionary_locators,
                        "seed": seed,
                        "previous_text": previous_text,
                        "next_text": next_text,
                        "previous_request_ids": previous_request_ids,
                        "next_request_ids": next_request_ids,
                        "use_pvc_as_ivc": use_pvc_as_ivc,
                        "apply_text_normalization": apply_text_normalization,
                        "apply_language_text_normalization": apply_language_text_normalization,
                        "audio_effects": audio_effects,
                        "enable_logging": enable_logging,
                        "optimize_streaming_latency": optimize_streaming_latency,
                        "output_format": output_format,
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

    @asynccontextmanager
    async def realtime(  # type: ignore[override]
        self,
        voice_id: str,
        *,
        authorization: Optional[str] = None,
        single_use_token: Optional[str] = None,
        model_id: Optional[str] = None,
        language_code: Optional[str] = None,
        enable_logging: Optional[bool] = None,
        output_format: Optional[str] = None,
        inactivity_timeout: Optional[int] = None,
        sync_alignment: Optional[bool] = None,
        auto_mode: Optional[bool] = None,
        apply_text_normalization: Optional[
            TextToSpeechRealtimeApplyTextNormalization
        ] = None,
        seed: Optional[int] = None,
        enable_ssml_parsing: Optional[bool] = None,
        request_options: Optional[RequestOptions] = None,
    ) -> AsyncIterator["AsyncV1TextToSpeechVoiceIdStreamInputSocketClient"]:
        """
        Open a websocket connection to /v1/text-to-speech/{voice_id}/stream-input.
        """
        resolved_config = self._get_resolved_config(None, request_options)
        base_url = (
            self._resolve_base_url(resolved_config) or ElevenLabsEnvironment.DEFAULT.url
        )
        ws_url = websocket_url(
            base_url,
            f"/v1/text-to-speech/{quote(str(getattr(voice_id, 'value', voice_id)))}/stream-input",
        )

        ws_url = (
            Serializer(ws_url)
            .add_channel_query("authorization", authorization)
            .add_channel_query("single_use_token", single_use_token)
            .add_channel_query("model_id", model_id)
            .add_channel_query("language_code", language_code)
            .add_channel_query("enable_logging", enable_logging)
            .add_channel_query("output_format", output_format)
            .add_channel_query("inactivity_timeout", inactivity_timeout)
            .add_channel_query("sync_alignment", sync_alignment)
            .add_channel_query("auto_mode", auto_mode)
            .add_channel_query("apply_text_normalization", apply_text_normalization)
            .add_channel_query("seed", seed)
            .add_channel_query("enable_ssml_parsing", enable_ssml_parsing)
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
            "X-Fern-SDK-Version": "3.0.904",
            "User-Agent": "elevenlabs/3.0.904",
        }
        headers = merge_handshake_headers(
            identity_headers, global_headers, client_headers, static_headers
        )
        headers = merge_handshake_headers(headers, connect_headers)

        try:
            async with async_websocket_connect(ws_url, headers=headers) as protocol:
                yield AsyncV1TextToSpeechVoiceIdStreamInputSocketClient(
                    websocket=protocol
                )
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


class AsyncRawTextToSpeechClient:
    """
    Async raw-response client for AsyncTextToSpeechClient.
    """

    def __init__(self, client: AsyncTextToSpeechClient):
        self._client = client
        self._client_wrapper = client._client_wrapper

    def convert(
        self,
        voice_id: str,
        *,
        text: str,
        model_id: Optional[str] = SENTINEL,
        language_code: Union[str, None] = SENTINEL,
        voice_settings: Union[VoiceSettings, None] = SENTINEL,
        pronunciation_dictionary_locators: Union[
            List[PronunciationDictionaryVersionLocator], None
        ] = SENTINEL,
        seed: Union[int, None] = SENTINEL,
        previous_text: Union[str, None] = SENTINEL,
        next_text: Union[str, None] = SENTINEL,
        previous_request_ids: Union[List[str], None] = SENTINEL,
        next_request_ids: Union[List[str], None] = SENTINEL,
        use_pvc_as_ivc: Union[bool, None] = SENTINEL,
        apply_text_normalization: Optional[
            BodyTextToSpeechFullApplyTextNormalization
        ] = SENTINEL,
        apply_language_text_normalization: Optional[bool] = SENTINEL,
        audio_effects: Union[EffectsSpecInput, None] = SENTINEL,
        enable_logging: Union[bool, None] = SENTINEL,
        optimize_streaming_latency: Union[int, None] = SENTINEL,
        output_format: Union[OutputFormatOfTheGeneratedAudio2, None] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[AsyncGenerator[bytes, None]]:
        _call_client = self._client._for_one_call()
        data = AsyncTextToSpeechClient.convert(
            _call_client,
            voice_id,
            text=text,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "model_id": model_id,
                        "language_code": language_code,
                        "voice_settings": voice_settings,
                        "pronunciation_dictionary_locators": pronunciation_dictionary_locators,
                        "seed": seed,
                        "previous_text": previous_text,
                        "next_text": next_text,
                        "previous_request_ids": previous_request_ids,
                        "next_request_ids": next_request_ids,
                        "use_pvc_as_ivc": use_pvc_as_ivc,
                        "apply_text_normalization": apply_text_normalization,
                        "apply_language_text_normalization": apply_language_text_normalization,
                        "audio_effects": audio_effects,
                        "enable_logging": enable_logging,
                        "optimize_streaming_latency": optimize_streaming_latency,
                        "output_format": output_format,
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
        voice_id: str,
        *,
        text: str,
        model_id: Optional[str] = SENTINEL,
        language_code: Union[str, None] = SENTINEL,
        voice_settings: Optional[VoiceSettings] = SENTINEL,
        pronunciation_dictionary_locators: Optional[
            List[PronunciationDictionaryVersionLocator]
        ] = SENTINEL,
        seed: Union[int, None] = SENTINEL,
        previous_text: Union[str, None] = SENTINEL,
        next_text: Union[str, None] = SENTINEL,
        previous_request_ids: Optional[List[str]] = SENTINEL,
        next_request_ids: Optional[List[str]] = SENTINEL,
        use_pvc_as_ivc: Union[bool, None] = SENTINEL,
        apply_text_normalization: Optional[
            BodyTextToSpeechFullWithTimestampsApplyTextNormalization
        ] = SENTINEL,
        apply_language_text_normalization: Optional[bool] = SENTINEL,
        audio_effects: Optional[EffectsSpecInput] = SENTINEL,
        enable_logging: Union[bool, None] = SENTINEL,
        optimize_streaming_latency: Union[int, None] = SENTINEL,
        output_format: Union[OutputFormatOfTheGeneratedAudio3, None] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[AudioWithTimestampsResponse]:
        data = await AsyncTextToSpeechClient.convert_with_timestamps(
            self._client,
            voice_id,
            text=text,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "model_id": model_id,
                        "language_code": language_code,
                        "voice_settings": voice_settings,
                        "pronunciation_dictionary_locators": pronunciation_dictionary_locators,
                        "seed": seed,
                        "previous_text": previous_text,
                        "next_text": next_text,
                        "previous_request_ids": previous_request_ids,
                        "next_request_ids": next_request_ids,
                        "use_pvc_as_ivc": use_pvc_as_ivc,
                        "apply_text_normalization": apply_text_normalization,
                        "apply_language_text_normalization": apply_language_text_normalization,
                        "audio_effects": audio_effects,
                        "enable_logging": enable_logging,
                        "optimize_streaming_latency": optimize_streaming_latency,
                        "output_format": output_format,
                    }.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)

    def stream(
        self,
        voice_id: str,
        *,
        text: str,
        model_id: Optional[str] = SENTINEL,
        language_code: Union[str, None] = SENTINEL,
        voice_settings: Optional[VoiceSettings] = SENTINEL,
        pronunciation_dictionary_locators: Union[
            List[PronunciationDictionaryVersionLocator], None
        ] = SENTINEL,
        seed: Union[int, None] = SENTINEL,
        previous_text: Union[str, None] = SENTINEL,
        next_text: Union[str, None] = SENTINEL,
        previous_request_ids: Union[List[str], None] = SENTINEL,
        next_request_ids: Union[List[str], None] = SENTINEL,
        use_pvc_as_ivc: Union[bool, None] = SENTINEL,
        apply_text_normalization: Optional[
            BodyTextToSpeechStreamApplyTextNormalization
        ] = SENTINEL,
        apply_language_text_normalization: Optional[bool] = SENTINEL,
        audio_effects: Optional[EffectsSpecInput] = SENTINEL,
        enable_logging: Union[bool, None] = SENTINEL,
        optimize_streaming_latency: Union[int, None] = SENTINEL,
        output_format: Union[OutputFormatOfTheGeneratedAudio4, None] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[AsyncGenerator[bytes, None]]:
        _call_client = self._client._for_one_call()
        data = AsyncTextToSpeechClient.stream(
            _call_client,
            voice_id,
            text=text,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "model_id": model_id,
                        "language_code": language_code,
                        "voice_settings": voice_settings,
                        "pronunciation_dictionary_locators": pronunciation_dictionary_locators,
                        "seed": seed,
                        "previous_text": previous_text,
                        "next_text": next_text,
                        "previous_request_ids": previous_request_ids,
                        "next_request_ids": next_request_ids,
                        "use_pvc_as_ivc": use_pvc_as_ivc,
                        "apply_text_normalization": apply_text_normalization,
                        "apply_language_text_normalization": apply_language_text_normalization,
                        "audio_effects": audio_effects,
                        "enable_logging": enable_logging,
                        "optimize_streaming_latency": optimize_streaming_latency,
                        "output_format": output_format,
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
        voice_id: str,
        *,
        text: str,
        model_id: Optional[str] = SENTINEL,
        language_code: Union[str, None] = SENTINEL,
        voice_settings: Optional[VoiceSettings] = SENTINEL,
        pronunciation_dictionary_locators: Union[
            List[PronunciationDictionaryVersionLocator], None
        ] = SENTINEL,
        seed: Union[int, None] = SENTINEL,
        previous_text: Union[str, None] = SENTINEL,
        next_text: Union[str, None] = SENTINEL,
        previous_request_ids: Union[List[str], None] = SENTINEL,
        next_request_ids: Union[List[str], None] = SENTINEL,
        use_pvc_as_ivc: Union[bool, None] = SENTINEL,
        apply_text_normalization: Optional[
            BodyTextToSpeechStreamWithTimestampsApplyTextNormalization
        ] = SENTINEL,
        apply_language_text_normalization: Optional[bool] = SENTINEL,
        audio_effects: Optional[EffectsSpecInput] = SENTINEL,
        enable_logging: Union[bool, None] = SENTINEL,
        optimize_streaming_latency: Union[int, None] = SENTINEL,
        output_format: Union[StreamWithTimestampsOutputFormat, None] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[AsyncGenerator[StreamingAudioChunkWithTimestampsResponse, None]]:
        _call_client = self._client._for_one_call()
        data = AsyncTextToSpeechClient.stream_with_timestamps(
            _call_client,
            voice_id,
            text=text,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "model_id": model_id,
                        "language_code": language_code,
                        "voice_settings": voice_settings,
                        "pronunciation_dictionary_locators": pronunciation_dictionary_locators,
                        "seed": seed,
                        "previous_text": previous_text,
                        "next_text": next_text,
                        "previous_request_ids": previous_request_ids,
                        "next_request_ids": next_request_ids,
                        "use_pvc_as_ivc": use_pvc_as_ivc,
                        "apply_text_normalization": apply_text_normalization,
                        "apply_language_text_normalization": apply_language_text_normalization,
                        "audio_effects": audio_effects,
                        "enable_logging": enable_logging,
                        "optimize_streaming_latency": optimize_streaming_latency,
                        "output_format": output_format,
                    }.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )
        return HttpResponse(
            data=data, response_source=lambda: _call_client._last_response
        )

    @asynccontextmanager
    async def realtime(
        self,
        voice_id: str,
        *,
        authorization: Optional[str] = None,
        single_use_token: Optional[str] = None,
        model_id: Optional[str] = None,
        language_code: Optional[str] = None,
        enable_logging: Optional[bool] = None,
        output_format: Optional[str] = None,
        inactivity_timeout: Optional[int] = None,
        sync_alignment: Optional[bool] = None,
        auto_mode: Optional[bool] = None,
        apply_text_normalization: Optional[
            TextToSpeechRealtimeApplyTextNormalization
        ] = None,
        seed: Optional[int] = None,
        enable_ssml_parsing: Optional[bool] = None,
        request_options: Optional[RequestOptions] = None,
    ) -> AsyncIterator["AsyncV1TextToSpeechVoiceIdStreamInputSocketClient"]:
        """
        Open a websocket connection to /v1/text-to-speech/{voice_id}/stream-input, delegating to the client's connect.
        """
        async with self._client.realtime(
            voice_id,
            authorization=authorization,
            single_use_token=single_use_token,
            model_id=model_id,
            language_code=language_code,
            enable_logging=enable_logging,
            output_format=output_format,
            inactivity_timeout=inactivity_timeout,
            sync_alignment=sync_alignment,
            auto_mode=auto_mode,
            apply_text_normalization=apply_text_normalization,
            seed=seed,
            enable_ssml_parsing=enable_ssml_parsing,
            request_options=request_options,
        ) as socket:
            yield socket
