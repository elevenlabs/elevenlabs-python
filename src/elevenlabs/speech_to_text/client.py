import websockets.sync.client as websockets_sync_client
import platform as _platform
from typing import Any, Optional, cast as _typing_cast, Iterator, List, Union
from contextlib import contextmanager
from ..services.v_1_speech_to_text_realtime_channel import (
    V1SpeechToTextRealtimeSocketClient,
)
from ..services.utils.validator import Validator
from ..services.utils.base_service import BaseService
from ..types.utils.sentinel import SENTINEL
from ..types.utils.cast_models import cast_models
from ..types.utils.base_model import construct_lenient
from ..types.utils.base_model import build_request_model
from ..types.convert_speech_to_text_response import ConvertSpeechToTextResponse_adapter
from ..types import (
    BodySpeechToTextV1SpeechToTextPost,
    BodySpeechToTextV1SpeechToTextPostEntityDetection,
    BodySpeechToTextV1SpeechToTextPostEntityRedaction,
    BodySpeechToTextV1SpeechToTextPostFileFormat,
    BodySpeechToTextV1SpeechToTextPostMultichannelOutputStyle,
    BodySpeechToTextV1SpeechToTextPostNumbersFormat,
    BodySpeechToTextV1SpeechToTextPostTimestampsGranularity,
    BodySpeechToTextV1SpeechToTextPostWebhookMetadata,
    ConvertSpeechToTextResponse,
    EntityDetection,
    EntityRedaction,
    ExportOptions,
    HttpValidationError,
    SpeechToTextRealtimeCommitStrategy,
    SpeechToTextRealtimeEntityRedactionMode,
    SpeechToTextRealtimeModelId,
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
from ..core.file import File as CoreFile
from ..services.async_.utils.to_async import to_async
from typing import Awaitable, AsyncIterator
from contextlib import asynccontextmanager
from ..net.transport.websocket_compat import async_websocket_connect, websocket_url
from ..services.v_1_speech_to_text_realtime_channel import (
    AsyncV1SpeechToTextRealtimeSocketClient,
)
from typing import Union
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from .transcripts.client import (
        TranscriptsClient as _TranscriptsClient,
        AsyncTranscriptsClient as _AsyncTranscriptsClient,
    )


class SpeechToTextClient(BaseService):
    """
    Fern-style resource client for SpeechToTextClient.
    Exposes this resource's endpoints and, when the resource has sub-resources, lazy
    accessors to its child clients (`client.<parent>.<child>.method(...)`).
    Inherits authentication, base-url and request handling from BaseService.
    """

    def __init__(self, *args, **kwargs):
        """Initialize the resource client, its child clients and method-level configs."""
        super().__init__(*args, **kwargs)
        self._raw_client = self.with_raw_response
        self._transcripts: Any = None
        self._convert_config: SdkConfig = {}

    @property
    def transcripts(self) -> "_TranscriptsClient":
        """Lazily construct and return the transcripts sub-resource client."""
        if self._transcripts is None:
            from .transcripts.client import TranscriptsClient

            _child = TranscriptsClient(base_url=self.base_url)
            _child._default_headers = self._default_headers.copy()
            _child._global_headers = self._global_headers
            _child._timeout = self._timeout
            _child._service_config = self._service_config
            _child._update_request_handler()
            self._transcripts = _child
        return self._transcripts

    def set_base_url(self, base_url: Union[ElevenLabsEnvironment, str]):
        """
        Sets the base URL for this resource client and every sub-resource client already built.

        A child is constructed with a COPY of this client's base URL and then cached, so the
        inherited setter -- which only rebinds the receiver -- left an already-materialised child
        routing to the old host. Switching environment after one call had built a child kept
        sending that child's requests to the previous server, silently and with no error.

        :param base_url: The base URL to be set, as a string or an ElevenLabsEnvironment enum member.
        :return: The resource client.
        """
        super().set_base_url(base_url)
        if self._transcripts is not None:
            self._transcripts.set_base_url(base_url)

        return self

    def set_config(self, config: SdkConfig):
        """
        Sets service-level configuration for this resource client and every sub-resource client
        already built.

        A child is constructed holding a reference to this client's config and is then cached,
        and both this setter and `set_retry` REBIND `_service_config` rather than mutating it --
        so an already-materialised child kept the config it was born with. The parent wins:
        last writer overwrites, the same rule `set_base_url` and `set_timeout` follow, which keeps
        a client and its children in exact agreement. Narrower scopes are untouched, because
        method-level config (`set_<method>_config`) and per-call `request_options` live in their
        own attributes and are never overwritten by this.

        :param SdkConfig config: Configuration dictionary to override SDK-level defaults.
        :return: The resource client.
        """
        super().set_config(config)
        if self._transcripts is not None:
            self._transcripts.set_config(config)

        return self

    def set_timeout(self, timeout: float):
        """
        Sets the timeout for this resource client and every sub-resource client already built.

        A child is constructed with a COPY of this client's timeout and its request handler is
        built from it, so the inherited setter -- which only rebinds the receiver and rebuilds the
        receiver's handler -- left an already-materialised child on the old timeout.

        :param float timeout: The timeout (in seconds) to be set.
        :return: The resource client.
        """
        super().set_timeout(timeout)
        if self._transcripts is not None:
            self._transcripts.set_timeout(timeout)

        return self

    def set_convert_config(self, config: SdkConfig):
        """
        Sets method-level configuration for convert.

        :param SdkConfig config: Configuration dictionary to override service-level defaults.
        :return: The service instance for method chaining.
        """
        self._convert_config = config
        return self

    @property
    def with_raw_response(self) -> "RawSpeechToTextClient":
        """
        Returns a raw-response client whose methods mirror this resource but return
        ``HttpResponse[T]`` (parsed body plus the raw status code and headers) instead of
        the bare deserialized body.
        """
        return RawSpeechToTextClient(self)

    @cast_models
    def convert(
        self,
        *,
        model_id: str,
        file: Union[CoreFile, None] = SENTINEL,
        language_code: Union[str, None] = SENTINEL,
        secondary_language_codes: Union[List[str], None] = SENTINEL,
        numbers_format: Union[
            BodySpeechToTextV1SpeechToTextPostNumbersFormat, None
        ] = SENTINEL,
        transcript_edit: Union[str, None] = SENTINEL,
        tag_audio_events: Optional[bool] = SENTINEL,
        num_speakers: Union[int, None] = SENTINEL,
        timestamps_granularity: Optional[
            BodySpeechToTextV1SpeechToTextPostTimestampsGranularity
        ] = SENTINEL,
        diarize: Optional[bool] = SENTINEL,
        diarization_threshold: Union[float, None] = SENTINEL,
        additional_formats: Optional[List[ExportOptions]] = SENTINEL,
        file_format: Optional[BodySpeechToTextV1SpeechToTextPostFileFormat] = SENTINEL,
        source_url: Union[str, None] = SENTINEL,
        webhook: Optional[bool] = SENTINEL,
        webhook_id: Union[str, None] = SENTINEL,
        temperature: Union[float, None] = SENTINEL,
        seed: Union[int, None] = SENTINEL,
        use_multi_channel: Optional[bool] = SENTINEL,
        multichannel_output_style: Optional[
            BodySpeechToTextV1SpeechToTextPostMultichannelOutputStyle
        ] = SENTINEL,
        webhook_metadata: Union[
            BodySpeechToTextV1SpeechToTextPostWebhookMetadata, None
        ] = SENTINEL,
        entity_detection: Union[
            BodySpeechToTextV1SpeechToTextPostEntityDetection, None
        ] = SENTINEL,
        no_verbatim: Optional[bool] = SENTINEL,
        use_speaker_library: Optional[bool] = SENTINEL,
        detect_speaker_roles: Optional[bool] = SENTINEL,
        infer_speaker_names: Optional[bool] = SENTINEL,
        entity_redaction: Union[
            BodySpeechToTextV1SpeechToTextPostEntityRedaction, None
        ] = SENTINEL,
        entity_redaction_mode: Optional[str] = SENTINEL,
        keyterms: Optional[List[str]] = SENTINEL,
        token: Union[str, None] = SENTINEL,
        enable_logging: Union[bool, None] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> Union[ConvertSpeechToTextResponse, Any]:
        """
        Transcribe an audio or video file. If webhook is set to true, the request will be processed asynchronously and results sent to configured webhooks. When use_multi_channel is true and the provided audio has multiple channels, a 'transcripts' object with separate transcripts for each channel is returned; set multichannel_output_style='combined' to instead receive a single transcript with all channels merged and sorted by time. Otherwise, returns a single transcript. The optional webhook_metadata parameter allows you to attach custom data that will be included in webhook responses for request correlation and tracking.

        Parameters
        ----------
        model_id : str
            The ID of the model to use for transcription.

        file : typing.Optional[core.File]
            The file to transcribe (100ms minimum audio length). All major audio and video formats are supported. Exactly one of the file or cloud_storage_url parameters must be provided. The file size must be less than 5.0GB.

        language_code : typing.Optional[str]
            An ISO-639-1 or ISO-639-3 language_code corresponding to the language of the audio file. Can sometimes improve transcription performance if known beforehand. Defaults to null, in this case the language is predicted automatically.

        secondary_language_codes : typing.Optional[typing.Sequence[str]]
            Additional ISO-639-1 or ISO-639-3 language codes that may be present in the audio, alongside language_code. Improves transcription accuracy for multilingual audio. Supported by scribe_v3.

        numbers_format : typing.Optional[BodySpeechToTextV1SpeechToTextPostNumbersFormat]
            How numbers are formatted in the transcript: 'digits' (e.g. '42') or 'words' (e.g. 'forty-two'). Supported by scribe_v3.

        transcript_edit : typing.Optional[str]
            Natural-language instruction applied to the final transcript (max 2000 characters). The edited text is returned in 'edited_transcript' alongside the original transcript. Cannot be combined with entity_detection, entity_redaction or use_multi_channel. Usage of this parameter will incur an additional 30% surcharge on the base transcription cost, billed for at least 10 seconds of audio.

        tag_audio_events : typing.Optional[bool]
            Whether to tag audio events like (laughter), (footsteps), etc. in the transcription.

        num_speakers : typing.Optional[int]
            The maximum amount of speakers talking in the uploaded file. Can help with predicting who speaks when. The maximum amount of speakers that can be predicted is 32. Defaults to null, in this case the amount of speakers is set to the maximum value the model supports.

        timestamps_granularity : typing.Optional[BodySpeechToTextV1SpeechToTextPostTimestampsGranularity]
            The granularity of the timestamps in the transcription. 'word' provides word-level timestamps and 'character' provides character-level timestamps per word.

        diarize : typing.Optional[bool]
            Whether to annotate which speaker is currently talking in the uploaded file.

        diarization_threshold : typing.Optional[float]
            Diarization threshold to apply during speaker diarization. A higher value means there will be a lower chance of one speaker being diarized as two different speakers but also a higher chance of two different speakers being diarized as one speaker (less total speakers predicted). A low value means there will be a higher chance of one speaker being diarized as two different speakers but also a lower chance of two different speakers being diarized as one speaker (more total speakers predicted). Can only be set when diarize=True and num_speakers=None. Defaults to None, in which case we will choose a threshold based on the model_id (0.22 usually).

        additional_formats : typing.Optional[typing.Sequence[ExportOptions]]

        file_format : typing.Optional[BodySpeechToTextV1SpeechToTextPostFileFormat]
            The format of input audio. Options are 'pcm_s16le_16' or 'other' For `pcm_s16le_16`, the input audio must be 16-bit PCM at a 16kHz sample rate, single channel (mono), and little-endian byte order. Latency will be lower than with passing an encoded waveform.

        source_url : typing.Optional[str]
            The URL of an audio or video file to transcribe. Supports hosted video or audio files, YouTube video URLs, TikTok video URLs, and other video hosting services.

        webhook : typing.Optional[bool]
            Whether to send the transcription result to configured speech-to-text webhooks.  If set the request will return early without the transcription, which will be delivered later via webhook.

        webhook_id : typing.Optional[str]
            Optional specific webhook ID to send the transcription result to. Only valid when webhook is set to true. If not provided, transcription will be sent to all configured speech-to-text webhooks.

        temperature : typing.Optional[float]
            Controls the randomness of the transcription output. Accepts values between 0.0 and 2.0, where higher values result in more diverse and less deterministic results. If omitted, we will use a temperature based on the model you selected which is usually 0.

        seed : typing.Optional[int]
            If specified, our system will make a best effort to sample deterministically, such that repeated requests with the same seed and parameters should return the same result. Determinism is not guaranteed. Must be an integer between 0 and 2147483647.

        use_multi_channel : typing.Optional[bool]
            Whether the audio file contains multiple channels where each channel contains a single speaker. When enabled, each channel is transcribed independently. By default a separate transcript is returned per channel; set multichannel_output_style='combined' to instead receive a single transcript with all channels merged and sorted by time. Each word in the response includes a 'channel_index' field indicating which channel it was spoken on. A maximum of 5 channels is supported. Each channel is billed independently at the full audio duration, so cost scales linearly with the number of channels.

        multichannel_output_style : typing.Optional[BodySpeechToTextV1SpeechToTextPostMultichannelOutputStyle]
            Controls the response shape when use_multi_channel is enabled. 'separate' (default) returns one transcript per channel under 'transcripts'. 'combined' merges all channels into a single transcript whose words are sorted by start time, each carrying a 'channel_index' - matching the single-channel response shape. 'combined' requires timestamps (timestamps_granularity must not be 'none') and does not support entity detection or redaction.

        webhook_metadata : typing.Optional[BodySpeechToTextV1SpeechToTextPostWebhookMetadata]
            Optional metadata to be included in the webhook response. This should be a JSON string representing an object with a maximum depth of 2 levels and maximum size of 16KB. Useful for tracking internal IDs, job references, or other contextual information.

        entity_detection : typing.Optional[BodySpeechToTextV1SpeechToTextPostEntityDetection]
            Detect entities in the transcript. Can be 'all' to detect all entities, a single entity type or category string, or a list of entity types/categories. Categories include 'pii', 'phi', 'pci', 'other', 'offensive_language'. When enabled, detected entities will be returned in the 'entities' field with their text, type, and character positions.

        no_verbatim : typing.Optional[bool]
            If true, the transcription will not have any filler words, false starts and non-speech sounds. Supported by scribe_v2, scribe_v2_medical and scribe_v3.

        use_speaker_library : typing.Optional[bool]
            Whether to use the speaker library for identifying known speakers during diarization. When enabled and diarize is true, detected speakers will be matched against registered speakers in the workspace's speaker library.

        detect_speaker_roles : typing.Optional[bool]
            Whether to detect speaker roles (agent vs customer). Requires diarize=true. Cannot be used with use_multi_channel=true. When enabled, speaker_id values will be 'agent' and 'customer' instead of 'speaker_0', 'speaker_1', etc. Usage incurs an additional 10% surcharge on base transcription cost.

        infer_speaker_names : typing.Optional[bool]
            Whether to infer the names of diarized speakers from the conversation (introductions, greetings, people addressed by name). Requires diarize=true. Cannot be used with detect_speaker_roles, use_speaker_library or entity_redaction. Not available in data residency environments. When enabled, speaker_names maps each named speaker_id to the inferred name, and additional_formats exports label named speakers by name.

        entity_redaction : typing.Optional[BodySpeechToTextV1SpeechToTextPostEntityRedaction]
            Redact entities from the transcript text. Accepts the same format as entity_detection: 'all', a category ('pii', 'phi'), or specific entity types. Must be a subset of entity_detection. When redaction is enabled, the entities field will not be returned.

        entity_redaction_mode : typing.Optional[str]
            How to format redacted entities. 'redacted' replaces with {REDACTED}, 'entity_type' replaces with {ENTITY_TYPE}, 'enumerated_entity_type' replaces with {ENTITY_TYPE_N} where N enumerates each occurrence. Only used when entity_redaction is set.

        keyterms : typing.Optional[typing.Sequence[str]]
            A list of keyterms to bias the transcription towards.           The keyterms are words or phrases you want the model to recognise more accurately.           The number of keyterms cannot exceed 1000.           The length of each keyterm must be at most 50 characters.           Keyterms can contain at most 5 words (after normalisation).           For example ["hello", "world", "technical term"].           The following characters are not supported: `<`, `>`, `{`, `}`, `[`, `]`, `\\`.           Usage of this parameter will incur an additional 20% surcharge on the base transcription cost.           When more than 100 keyterms are provided, a minimum billable duration of 20 seconds applies per request.

        token : typing.Optional[str]
            A single-use authentication token created via POST /v1/single-use-token/batch_scribe. This token can only be used once and expires after 15 minutes. Alternative to API key or bearer token authentication for frontend clients.

        enable_logging : typing.Optional[bool]
            When enable_logging is set to false zero retention mode will be used for the request. This will mean log and transcript storage features are unavailable for this request. Zero retention mode may only be used by enterprise customers.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Union[ConvertSpeechToTextResponse, typing.Any]
            Synchronous transcription result

        Examples
        --------
        from elevenlabs import ElevenLabs
        from elevenlabs.environment import ElevenLabsEnvironment

        client = ElevenLabs(
            environment=ElevenLabsEnvironment.PRODUCTION,
        )
        client.speech_to_text.convert(
            token="token",
            enable_logging=True,
            model_id="scribe_v2",
        )
        """

        Validator(str).is_optional().is_nullable().validate(token, "token")
        Validator(bool).is_optional().is_nullable().validate(
            enable_logging, "enable_logging"
        )

        resolved_config = self._get_resolved_config(
            self._convert_config, request_options
        )

        request_body = build_request_model(
            BodySpeechToTextV1SpeechToTextPost,
            model_id=model_id,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "file": file,
                        "language_code": language_code,
                        "secondary_language_codes": secondary_language_codes,
                        "numbers_format": numbers_format,
                        "transcript_edit": transcript_edit,
                        "tag_audio_events": tag_audio_events,
                        "num_speakers": num_speakers,
                        "timestamps_granularity": timestamps_granularity,
                        "diarize": diarize,
                        "diarization_threshold": diarization_threshold,
                        "additional_formats": additional_formats,
                        "file_format": file_format,
                        "source_url": source_url,
                        "webhook": webhook,
                        "webhook_id": webhook_id,
                        "temperature": temperature,
                        "seed": seed,
                        "use_multi_channel": use_multi_channel,
                        "multichannel_output_style": multichannel_output_style,
                        "webhook_metadata": webhook_metadata,
                        "entity_detection": entity_detection,
                        "no_verbatim": no_verbatim,
                        "use_speaker_library": use_speaker_library,
                        "detect_speaker_roles": detect_speaker_roles,
                        "infer_speaker_names": infer_speaker_names,
                        "entity_redaction": entity_redaction,
                        "entity_redaction_mode": entity_redaction_mode,
                        "keyterms": keyterms,
                    }.items()
                    if v is not SENTINEL
                }
            ),
        )
        Validator(BodySpeechToTextV1SpeechToTextPost).validate(
            request_body, "request_body"
        )
        serialized_request = (
            Serializer(
                f"{self._resolve_base_url(resolved_config) or ElevenLabsEnvironment.DEFAULT.url}/v1/speech-to-text",
                [],
                resolved_config,
            )
            .add_header("xi-api-key", self._global_headers.get("xi-api-key"))
            .add_query("token", token)
            .add_query("enable_logging", enable_logging)
            .serialize()
            .set_method("POST")
            .set_body(request_body, "multipart/form-data")
        )

        response, status, _ = self.send_request(serialized_request)
        if status in {200, 202} and response in (b"", ""):
            return _typing_cast(Union[ConvertSpeechToTextResponse, Any], None)
        if status == 200:
            return _typing_cast(
                Union[ConvertSpeechToTextResponse, Any],
                (
                    None
                    if response in (b"", "")
                    else (
                        ConvertSpeechToTextResponse_adapter.validate_python(response)
                        if should_validate_response(resolved_config)
                        else construct_lenient(ConvertSpeechToTextResponse, response)
                    )
                ),
            )
        if status == 202:
            return _typing_cast(Union[ConvertSpeechToTextResponse, Any], response)
        raise ApiError("Error on deserializing the response.", status, response)

    @contextmanager
    def realtime(
        self,
        *,
        model_id: SpeechToTextRealtimeModelId,
        token: Optional[str] = None,
        audio_format: Optional[str] = None,
        num_channels: Optional[int] = None,
        use_multi_channel: Optional[bool] = None,
        language_code: Optional[str] = None,
        secondary_languages: Optional[List[str]] = None,
        commit_strategy: Optional[SpeechToTextRealtimeCommitStrategy] = None,
        end_of_turn_threshold: Optional[float] = None,
        eager_end_of_turn_threshold: Optional[float] = None,
        end_of_turn_silence_ms: Optional[int] = None,
        vad_threshold: Optional[float] = None,
        vad_silence_threshold_secs: Optional[float] = None,
        min_speech_duration_ms: Optional[int] = None,
        min_silence_duration_ms: Optional[int] = None,
        include_timestamps: Optional[bool] = None,
        include_language_detection: Optional[bool] = None,
        keyterms: Optional[List[str]] = None,
        no_verbatim: Optional[bool] = None,
        multilang_mode: Optional[bool] = None,
        diarize: Optional[bool] = None,
        infer_speaker_names: Optional[bool] = None,
        entity_detection: Optional[EntityDetection] = None,
        entity_redaction: Optional[EntityRedaction] = None,
        entity_redaction_mode: Optional[SpeechToTextRealtimeEntityRedactionMode] = None,
        transcript_edit: Optional[str] = None,
        filter_background_audio: Optional[bool] = None,
        keepalive_interval_ms: Optional[int] = None,
        enable_logging: Optional[bool] = None,
        enable_session_resume: Optional[bool] = None,
        xi_session_id: Optional[str] = None,
        xi_resume_token: Optional[str] = None,
        xi_resume_last_segment_index: Optional[int] = None,
        request_options: Optional[RequestOptions] = None,
    ) -> Iterator["V1SpeechToTextRealtimeSocketClient"]:
        """
        Open a websocket connection to /v1/speech-to-text/realtime.

        Yields a :class:`V1SpeechToTextRealtimeSocketClient` for the lifetime of the connection; the socket
        is closed when the context manager exits.
        """
        resolved_config = self._get_resolved_config(None, request_options)
        base_url = (
            self._resolve_base_url(resolved_config) or ElevenLabsEnvironment.DEFAULT.url
        )
        ws_url = websocket_url(base_url, "/v1/speech-to-text/realtime")

        ws_url = (
            Serializer(ws_url)
            .add_channel_query("model_id", model_id)
            .add_channel_query("token", token)
            .add_channel_query("audio_format", audio_format)
            .add_channel_query("num_channels", num_channels)
            .add_channel_query("use_multi_channel", use_multi_channel)
            .add_channel_query("language_code", language_code)
            .add_channel_query("secondary_languages", secondary_languages)
            .add_channel_query("commit_strategy", commit_strategy)
            .add_channel_query("end_of_turn_threshold", end_of_turn_threshold)
            .add_channel_query(
                "eager_end_of_turn_threshold", eager_end_of_turn_threshold
            )
            .add_channel_query("end_of_turn_silence_ms", end_of_turn_silence_ms)
            .add_channel_query("vad_threshold", vad_threshold)
            .add_channel_query("vad_silence_threshold_secs", vad_silence_threshold_secs)
            .add_channel_query("min_speech_duration_ms", min_speech_duration_ms)
            .add_channel_query("min_silence_duration_ms", min_silence_duration_ms)
            .add_channel_query("include_timestamps", include_timestamps)
            .add_channel_query("include_language_detection", include_language_detection)
            .add_channel_query("keyterms", keyterms)
            .add_channel_query("no_verbatim", no_verbatim)
            .add_channel_query("multilang_mode", multilang_mode)
            .add_channel_query("diarize", diarize)
            .add_channel_query("infer_speaker_names", infer_speaker_names)
            .add_channel_query("entity_detection", entity_detection)
            .add_channel_query("entity_redaction", entity_redaction)
            .add_channel_query("entity_redaction_mode", entity_redaction_mode)
            .add_channel_query("transcript_edit", transcript_edit)
            .add_channel_query("filter_background_audio", filter_background_audio)
            .add_channel_query("keepalive_interval_ms", keepalive_interval_ms)
            .add_channel_query("enable_logging", enable_logging)
            .add_channel_query("enable_session_resume", enable_session_resume)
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
        if xi_session_id is not None:
            connect_headers["xi-session-id"] = str(
                getattr(xi_session_id, "value", xi_session_id)
            )
        if xi_resume_token is not None:
            connect_headers["xi-resume-token"] = str(
                getattr(xi_resume_token, "value", xi_resume_token)
            )
        if xi_resume_last_segment_index is not None:
            connect_headers["xi-resume-last-segment-index"] = str(
                getattr(
                    xi_resume_last_segment_index, "value", xi_resume_last_segment_index
                )
            )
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
                yield V1SpeechToTextRealtimeSocketClient(websocket=protocol)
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


class RawSpeechToTextClient:
    """
    Raw-response client for SpeechToTextClient.

    Each method delegates to the matching :class:`SpeechToTextClient` method and wraps the result in
    an ``HttpResponse[T]`` so callers can read ``.data`` alongside ``.status_code`` and
    ``.headers``.
    """

    def __init__(self, client: SpeechToTextClient):
        self._client = client
        self._client_wrapper = client._client_wrapper

    def convert(
        self,
        *,
        model_id: str,
        file: Union[CoreFile, None] = SENTINEL,
        language_code: Union[str, None] = SENTINEL,
        secondary_language_codes: Union[List[str], None] = SENTINEL,
        numbers_format: Union[
            BodySpeechToTextV1SpeechToTextPostNumbersFormat, None
        ] = SENTINEL,
        transcript_edit: Union[str, None] = SENTINEL,
        tag_audio_events: Optional[bool] = SENTINEL,
        num_speakers: Union[int, None] = SENTINEL,
        timestamps_granularity: Optional[
            BodySpeechToTextV1SpeechToTextPostTimestampsGranularity
        ] = SENTINEL,
        diarize: Optional[bool] = SENTINEL,
        diarization_threshold: Union[float, None] = SENTINEL,
        additional_formats: Optional[List[ExportOptions]] = SENTINEL,
        file_format: Optional[BodySpeechToTextV1SpeechToTextPostFileFormat] = SENTINEL,
        source_url: Union[str, None] = SENTINEL,
        webhook: Optional[bool] = SENTINEL,
        webhook_id: Union[str, None] = SENTINEL,
        temperature: Union[float, None] = SENTINEL,
        seed: Union[int, None] = SENTINEL,
        use_multi_channel: Optional[bool] = SENTINEL,
        multichannel_output_style: Optional[
            BodySpeechToTextV1SpeechToTextPostMultichannelOutputStyle
        ] = SENTINEL,
        webhook_metadata: Union[
            BodySpeechToTextV1SpeechToTextPostWebhookMetadata, None
        ] = SENTINEL,
        entity_detection: Union[
            BodySpeechToTextV1SpeechToTextPostEntityDetection, None
        ] = SENTINEL,
        no_verbatim: Optional[bool] = SENTINEL,
        use_speaker_library: Optional[bool] = SENTINEL,
        detect_speaker_roles: Optional[bool] = SENTINEL,
        infer_speaker_names: Optional[bool] = SENTINEL,
        entity_redaction: Union[
            BodySpeechToTextV1SpeechToTextPostEntityRedaction, None
        ] = SENTINEL,
        entity_redaction_mode: Optional[str] = SENTINEL,
        keyterms: Optional[List[str]] = SENTINEL,
        token: Union[str, None] = SENTINEL,
        enable_logging: Union[bool, None] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[Union[ConvertSpeechToTextResponse, Any]]:
        data = SpeechToTextClient.convert(
            self._client,
            model_id=model_id,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "file": file,
                        "language_code": language_code,
                        "secondary_language_codes": secondary_language_codes,
                        "numbers_format": numbers_format,
                        "transcript_edit": transcript_edit,
                        "tag_audio_events": tag_audio_events,
                        "num_speakers": num_speakers,
                        "timestamps_granularity": timestamps_granularity,
                        "diarize": diarize,
                        "diarization_threshold": diarization_threshold,
                        "additional_formats": additional_formats,
                        "file_format": file_format,
                        "source_url": source_url,
                        "webhook": webhook,
                        "webhook_id": webhook_id,
                        "temperature": temperature,
                        "seed": seed,
                        "use_multi_channel": use_multi_channel,
                        "multichannel_output_style": multichannel_output_style,
                        "webhook_metadata": webhook_metadata,
                        "entity_detection": entity_detection,
                        "no_verbatim": no_verbatim,
                        "use_speaker_library": use_speaker_library,
                        "detect_speaker_roles": detect_speaker_roles,
                        "infer_speaker_names": infer_speaker_names,
                        "entity_redaction": entity_redaction,
                        "entity_redaction_mode": entity_redaction_mode,
                        "keyterms": keyterms,
                        "token": token,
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
        model_id: SpeechToTextRealtimeModelId,
        token: Optional[str] = None,
        audio_format: Optional[str] = None,
        num_channels: Optional[int] = None,
        use_multi_channel: Optional[bool] = None,
        language_code: Optional[str] = None,
        secondary_languages: Optional[List[str]] = None,
        commit_strategy: Optional[SpeechToTextRealtimeCommitStrategy] = None,
        end_of_turn_threshold: Optional[float] = None,
        eager_end_of_turn_threshold: Optional[float] = None,
        end_of_turn_silence_ms: Optional[int] = None,
        vad_threshold: Optional[float] = None,
        vad_silence_threshold_secs: Optional[float] = None,
        min_speech_duration_ms: Optional[int] = None,
        min_silence_duration_ms: Optional[int] = None,
        include_timestamps: Optional[bool] = None,
        include_language_detection: Optional[bool] = None,
        keyterms: Optional[List[str]] = None,
        no_verbatim: Optional[bool] = None,
        multilang_mode: Optional[bool] = None,
        diarize: Optional[bool] = None,
        infer_speaker_names: Optional[bool] = None,
        entity_detection: Optional[EntityDetection] = None,
        entity_redaction: Optional[EntityRedaction] = None,
        entity_redaction_mode: Optional[SpeechToTextRealtimeEntityRedactionMode] = None,
        transcript_edit: Optional[str] = None,
        filter_background_audio: Optional[bool] = None,
        keepalive_interval_ms: Optional[int] = None,
        enable_logging: Optional[bool] = None,
        enable_session_resume: Optional[bool] = None,
        xi_session_id: Optional[str] = None,
        xi_resume_token: Optional[str] = None,
        xi_resume_last_segment_index: Optional[int] = None,
        request_options: Optional[RequestOptions] = None,
    ) -> Iterator["V1SpeechToTextRealtimeSocketClient"]:
        """
        Open a websocket connection to /v1/speech-to-text/realtime, delegating to the client's connect.
        """
        with self._client.realtime(
            model_id=model_id,
            token=token,
            audio_format=audio_format,
            num_channels=num_channels,
            use_multi_channel=use_multi_channel,
            language_code=language_code,
            secondary_languages=secondary_languages,
            commit_strategy=commit_strategy,
            end_of_turn_threshold=end_of_turn_threshold,
            eager_end_of_turn_threshold=eager_end_of_turn_threshold,
            end_of_turn_silence_ms=end_of_turn_silence_ms,
            vad_threshold=vad_threshold,
            vad_silence_threshold_secs=vad_silence_threshold_secs,
            min_speech_duration_ms=min_speech_duration_ms,
            min_silence_duration_ms=min_silence_duration_ms,
            include_timestamps=include_timestamps,
            include_language_detection=include_language_detection,
            keyterms=keyterms,
            no_verbatim=no_verbatim,
            multilang_mode=multilang_mode,
            diarize=diarize,
            infer_speaker_names=infer_speaker_names,
            entity_detection=entity_detection,
            entity_redaction=entity_redaction,
            entity_redaction_mode=entity_redaction_mode,
            transcript_edit=transcript_edit,
            filter_background_audio=filter_background_audio,
            keepalive_interval_ms=keepalive_interval_ms,
            enable_logging=enable_logging,
            enable_session_resume=enable_session_resume,
            xi_session_id=xi_session_id,
            xi_resume_token=xi_resume_token,
            xi_resume_last_segment_index=xi_resume_last_segment_index,
            request_options=request_options,
        ) as socket:
            yield socket


class AsyncSpeechToTextClient(SpeechToTextClient):
    """
    Async wrapper for SpeechToTextClient. Mirrors the sync client's endpoints (awaitable) and, for a
    resource with sub-resources, its lazy child accessors (returning the async child clients).
    """

    @property
    def transcripts(self) -> "_AsyncTranscriptsClient":
        """Lazily construct and return the async transcripts sub-resource client."""
        if self._transcripts is None:
            from .transcripts.client import AsyncTranscriptsClient

            _child = AsyncTranscriptsClient(base_url=self.base_url)
            _child._default_headers = self._default_headers.copy()
            _child._global_headers = self._global_headers
            _child._timeout = self._timeout
            _child._service_config = self._service_config
            _child._update_request_handler()
            self._transcripts = _child
        return self._transcripts

    @property
    def with_raw_response(self) -> "AsyncRawSpeechToTextClient":  # type: ignore[override]
        """
        Returns an async raw-response client whose methods mirror this resource but return
        ``HttpResponse[T]`` (parsed body plus the raw status code and headers).
        """
        return AsyncRawSpeechToTextClient(self)

    def convert(  # type: ignore[override]
        self,
        *,
        model_id: str,
        file: Union[CoreFile, None] = SENTINEL,
        language_code: Union[str, None] = SENTINEL,
        secondary_language_codes: Union[List[str], None] = SENTINEL,
        numbers_format: Union[
            BodySpeechToTextV1SpeechToTextPostNumbersFormat, None
        ] = SENTINEL,
        transcript_edit: Union[str, None] = SENTINEL,
        tag_audio_events: Optional[bool] = SENTINEL,
        num_speakers: Union[int, None] = SENTINEL,
        timestamps_granularity: Optional[
            BodySpeechToTextV1SpeechToTextPostTimestampsGranularity
        ] = SENTINEL,
        diarize: Optional[bool] = SENTINEL,
        diarization_threshold: Union[float, None] = SENTINEL,
        additional_formats: Optional[List[ExportOptions]] = SENTINEL,
        file_format: Optional[BodySpeechToTextV1SpeechToTextPostFileFormat] = SENTINEL,
        source_url: Union[str, None] = SENTINEL,
        webhook: Optional[bool] = SENTINEL,
        webhook_id: Union[str, None] = SENTINEL,
        temperature: Union[float, None] = SENTINEL,
        seed: Union[int, None] = SENTINEL,
        use_multi_channel: Optional[bool] = SENTINEL,
        multichannel_output_style: Optional[
            BodySpeechToTextV1SpeechToTextPostMultichannelOutputStyle
        ] = SENTINEL,
        webhook_metadata: Union[
            BodySpeechToTextV1SpeechToTextPostWebhookMetadata, None
        ] = SENTINEL,
        entity_detection: Union[
            BodySpeechToTextV1SpeechToTextPostEntityDetection, None
        ] = SENTINEL,
        no_verbatim: Optional[bool] = SENTINEL,
        use_speaker_library: Optional[bool] = SENTINEL,
        detect_speaker_roles: Optional[bool] = SENTINEL,
        infer_speaker_names: Optional[bool] = SENTINEL,
        entity_redaction: Union[
            BodySpeechToTextV1SpeechToTextPostEntityRedaction, None
        ] = SENTINEL,
        entity_redaction_mode: Optional[str] = SENTINEL,
        keyterms: Optional[List[str]] = SENTINEL,
        token: Union[str, None] = SENTINEL,
        enable_logging: Union[bool, None] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> Awaitable[Union[ConvertSpeechToTextResponse, Any]]:
        """
        Transcribe an audio or video file. If webhook is set to true, the request will be processed asynchronously and results sent to configured webhooks. When use_multi_channel is true and the provided audio has multiple channels, a 'transcripts' object with separate transcripts for each channel is returned; set multichannel_output_style='combined' to instead receive a single transcript with all channels merged and sorted by time. Otherwise, returns a single transcript. The optional webhook_metadata parameter allows you to attach custom data that will be included in webhook responses for request correlation and tracking.

        Parameters
        ----------
        model_id : str
            The ID of the model to use for transcription.

        file : typing.Optional[core.File]
            The file to transcribe (100ms minimum audio length). All major audio and video formats are supported. Exactly one of the file or cloud_storage_url parameters must be provided. The file size must be less than 5.0GB.

        language_code : typing.Optional[str]
            An ISO-639-1 or ISO-639-3 language_code corresponding to the language of the audio file. Can sometimes improve transcription performance if known beforehand. Defaults to null, in this case the language is predicted automatically.

        secondary_language_codes : typing.Optional[typing.Sequence[str]]
            Additional ISO-639-1 or ISO-639-3 language codes that may be present in the audio, alongside language_code. Improves transcription accuracy for multilingual audio. Supported by scribe_v3.

        numbers_format : typing.Optional[BodySpeechToTextV1SpeechToTextPostNumbersFormat]
            How numbers are formatted in the transcript: 'digits' (e.g. '42') or 'words' (e.g. 'forty-two'). Supported by scribe_v3.

        transcript_edit : typing.Optional[str]
            Natural-language instruction applied to the final transcript (max 2000 characters). The edited text is returned in 'edited_transcript' alongside the original transcript. Cannot be combined with entity_detection, entity_redaction or use_multi_channel. Usage of this parameter will incur an additional 30% surcharge on the base transcription cost, billed for at least 10 seconds of audio.

        tag_audio_events : typing.Optional[bool]
            Whether to tag audio events like (laughter), (footsteps), etc. in the transcription.

        num_speakers : typing.Optional[int]
            The maximum amount of speakers talking in the uploaded file. Can help with predicting who speaks when. The maximum amount of speakers that can be predicted is 32. Defaults to null, in this case the amount of speakers is set to the maximum value the model supports.

        timestamps_granularity : typing.Optional[BodySpeechToTextV1SpeechToTextPostTimestampsGranularity]
            The granularity of the timestamps in the transcription. 'word' provides word-level timestamps and 'character' provides character-level timestamps per word.

        diarize : typing.Optional[bool]
            Whether to annotate which speaker is currently talking in the uploaded file.

        diarization_threshold : typing.Optional[float]
            Diarization threshold to apply during speaker diarization. A higher value means there will be a lower chance of one speaker being diarized as two different speakers but also a higher chance of two different speakers being diarized as one speaker (less total speakers predicted). A low value means there will be a higher chance of one speaker being diarized as two different speakers but also a lower chance of two different speakers being diarized as one speaker (more total speakers predicted). Can only be set when diarize=True and num_speakers=None. Defaults to None, in which case we will choose a threshold based on the model_id (0.22 usually).

        additional_formats : typing.Optional[typing.Sequence[ExportOptions]]

        file_format : typing.Optional[BodySpeechToTextV1SpeechToTextPostFileFormat]
            The format of input audio. Options are 'pcm_s16le_16' or 'other' For `pcm_s16le_16`, the input audio must be 16-bit PCM at a 16kHz sample rate, single channel (mono), and little-endian byte order. Latency will be lower than with passing an encoded waveform.

        source_url : typing.Optional[str]
            The URL of an audio or video file to transcribe. Supports hosted video or audio files, YouTube video URLs, TikTok video URLs, and other video hosting services.

        webhook : typing.Optional[bool]
            Whether to send the transcription result to configured speech-to-text webhooks.  If set the request will return early without the transcription, which will be delivered later via webhook.

        webhook_id : typing.Optional[str]
            Optional specific webhook ID to send the transcription result to. Only valid when webhook is set to true. If not provided, transcription will be sent to all configured speech-to-text webhooks.

        temperature : typing.Optional[float]
            Controls the randomness of the transcription output. Accepts values between 0.0 and 2.0, where higher values result in more diverse and less deterministic results. If omitted, we will use a temperature based on the model you selected which is usually 0.

        seed : typing.Optional[int]
            If specified, our system will make a best effort to sample deterministically, such that repeated requests with the same seed and parameters should return the same result. Determinism is not guaranteed. Must be an integer between 0 and 2147483647.

        use_multi_channel : typing.Optional[bool]
            Whether the audio file contains multiple channels where each channel contains a single speaker. When enabled, each channel is transcribed independently. By default a separate transcript is returned per channel; set multichannel_output_style='combined' to instead receive a single transcript with all channels merged and sorted by time. Each word in the response includes a 'channel_index' field indicating which channel it was spoken on. A maximum of 5 channels is supported. Each channel is billed independently at the full audio duration, so cost scales linearly with the number of channels.

        multichannel_output_style : typing.Optional[BodySpeechToTextV1SpeechToTextPostMultichannelOutputStyle]
            Controls the response shape when use_multi_channel is enabled. 'separate' (default) returns one transcript per channel under 'transcripts'. 'combined' merges all channels into a single transcript whose words are sorted by start time, each carrying a 'channel_index' - matching the single-channel response shape. 'combined' requires timestamps (timestamps_granularity must not be 'none') and does not support entity detection or redaction.

        webhook_metadata : typing.Optional[BodySpeechToTextV1SpeechToTextPostWebhookMetadata]
            Optional metadata to be included in the webhook response. This should be a JSON string representing an object with a maximum depth of 2 levels and maximum size of 16KB. Useful for tracking internal IDs, job references, or other contextual information.

        entity_detection : typing.Optional[BodySpeechToTextV1SpeechToTextPostEntityDetection]
            Detect entities in the transcript. Can be 'all' to detect all entities, a single entity type or category string, or a list of entity types/categories. Categories include 'pii', 'phi', 'pci', 'other', 'offensive_language'. When enabled, detected entities will be returned in the 'entities' field with their text, type, and character positions.

        no_verbatim : typing.Optional[bool]
            If true, the transcription will not have any filler words, false starts and non-speech sounds. Supported by scribe_v2, scribe_v2_medical and scribe_v3.

        use_speaker_library : typing.Optional[bool]
            Whether to use the speaker library for identifying known speakers during diarization. When enabled and diarize is true, detected speakers will be matched against registered speakers in the workspace's speaker library.

        detect_speaker_roles : typing.Optional[bool]
            Whether to detect speaker roles (agent vs customer). Requires diarize=true. Cannot be used with use_multi_channel=true. When enabled, speaker_id values will be 'agent' and 'customer' instead of 'speaker_0', 'speaker_1', etc. Usage incurs an additional 10% surcharge on base transcription cost.

        infer_speaker_names : typing.Optional[bool]
            Whether to infer the names of diarized speakers from the conversation (introductions, greetings, people addressed by name). Requires diarize=true. Cannot be used with detect_speaker_roles, use_speaker_library or entity_redaction. Not available in data residency environments. When enabled, speaker_names maps each named speaker_id to the inferred name, and additional_formats exports label named speakers by name.

        entity_redaction : typing.Optional[BodySpeechToTextV1SpeechToTextPostEntityRedaction]
            Redact entities from the transcript text. Accepts the same format as entity_detection: 'all', a category ('pii', 'phi'), or specific entity types. Must be a subset of entity_detection. When redaction is enabled, the entities field will not be returned.

        entity_redaction_mode : typing.Optional[str]
            How to format redacted entities. 'redacted' replaces with {REDACTED}, 'entity_type' replaces with {ENTITY_TYPE}, 'enumerated_entity_type' replaces with {ENTITY_TYPE_N} where N enumerates each occurrence. Only used when entity_redaction is set.

        keyterms : typing.Optional[typing.Sequence[str]]
            A list of keyterms to bias the transcription towards.           The keyterms are words or phrases you want the model to recognise more accurately.           The number of keyterms cannot exceed 1000.           The length of each keyterm must be at most 50 characters.           Keyterms can contain at most 5 words (after normalisation).           For example ["hello", "world", "technical term"].           The following characters are not supported: `<`, `>`, `{`, `}`, `[`, `]`, `\\`.           Usage of this parameter will incur an additional 20% surcharge on the base transcription cost.           When more than 100 keyterms are provided, a minimum billable duration of 20 seconds applies per request.

        token : typing.Optional[str]
            A single-use authentication token created via POST /v1/single-use-token/batch_scribe. This token can only be used once and expires after 15 minutes. Alternative to API key or bearer token authentication for frontend clients.

        enable_logging : typing.Optional[bool]
            When enable_logging is set to false zero retention mode will be used for the request. This will mean log and transcript storage features are unavailable for this request. Zero retention mode may only be used by enterprise customers.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Union[ConvertSpeechToTextResponse, typing.Any]
            Synchronous transcription result

        Examples
        --------
        import asyncio

        from elevenlabs import AsyncElevenLabs
        from elevenlabs.environment import ElevenLabsEnvironment

        client = AsyncElevenLabs(
            environment=ElevenLabsEnvironment.PRODUCTION,
        )


        async def main() -> None:
            await client.speech_to_text.convert(
                token="token",
                enable_logging=True,
                model_id="scribe_v2",
            )


        asyncio.run(main())
        """
        return to_async(super().convert)(
            model_id=model_id,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "file": file,
                        "language_code": language_code,
                        "secondary_language_codes": secondary_language_codes,
                        "numbers_format": numbers_format,
                        "transcript_edit": transcript_edit,
                        "tag_audio_events": tag_audio_events,
                        "num_speakers": num_speakers,
                        "timestamps_granularity": timestamps_granularity,
                        "diarize": diarize,
                        "diarization_threshold": diarization_threshold,
                        "additional_formats": additional_formats,
                        "file_format": file_format,
                        "source_url": source_url,
                        "webhook": webhook,
                        "webhook_id": webhook_id,
                        "temperature": temperature,
                        "seed": seed,
                        "use_multi_channel": use_multi_channel,
                        "multichannel_output_style": multichannel_output_style,
                        "webhook_metadata": webhook_metadata,
                        "entity_detection": entity_detection,
                        "no_verbatim": no_verbatim,
                        "use_speaker_library": use_speaker_library,
                        "detect_speaker_roles": detect_speaker_roles,
                        "infer_speaker_names": infer_speaker_names,
                        "entity_redaction": entity_redaction,
                        "entity_redaction_mode": entity_redaction_mode,
                        "keyterms": keyterms,
                        "token": token,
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
        model_id: SpeechToTextRealtimeModelId,
        token: Optional[str] = None,
        audio_format: Optional[str] = None,
        num_channels: Optional[int] = None,
        use_multi_channel: Optional[bool] = None,
        language_code: Optional[str] = None,
        secondary_languages: Optional[List[str]] = None,
        commit_strategy: Optional[SpeechToTextRealtimeCommitStrategy] = None,
        end_of_turn_threshold: Optional[float] = None,
        eager_end_of_turn_threshold: Optional[float] = None,
        end_of_turn_silence_ms: Optional[int] = None,
        vad_threshold: Optional[float] = None,
        vad_silence_threshold_secs: Optional[float] = None,
        min_speech_duration_ms: Optional[int] = None,
        min_silence_duration_ms: Optional[int] = None,
        include_timestamps: Optional[bool] = None,
        include_language_detection: Optional[bool] = None,
        keyterms: Optional[List[str]] = None,
        no_verbatim: Optional[bool] = None,
        multilang_mode: Optional[bool] = None,
        diarize: Optional[bool] = None,
        infer_speaker_names: Optional[bool] = None,
        entity_detection: Optional[EntityDetection] = None,
        entity_redaction: Optional[EntityRedaction] = None,
        entity_redaction_mode: Optional[SpeechToTextRealtimeEntityRedactionMode] = None,
        transcript_edit: Optional[str] = None,
        filter_background_audio: Optional[bool] = None,
        keepalive_interval_ms: Optional[int] = None,
        enable_logging: Optional[bool] = None,
        enable_session_resume: Optional[bool] = None,
        xi_session_id: Optional[str] = None,
        xi_resume_token: Optional[str] = None,
        xi_resume_last_segment_index: Optional[int] = None,
        request_options: Optional[RequestOptions] = None,
    ) -> AsyncIterator["AsyncV1SpeechToTextRealtimeSocketClient"]:
        """
        Open a websocket connection to /v1/speech-to-text/realtime.
        """
        resolved_config = self._get_resolved_config(None, request_options)
        base_url = (
            self._resolve_base_url(resolved_config) or ElevenLabsEnvironment.DEFAULT.url
        )
        ws_url = websocket_url(base_url, "/v1/speech-to-text/realtime")

        ws_url = (
            Serializer(ws_url)
            .add_channel_query("model_id", model_id)
            .add_channel_query("token", token)
            .add_channel_query("audio_format", audio_format)
            .add_channel_query("num_channels", num_channels)
            .add_channel_query("use_multi_channel", use_multi_channel)
            .add_channel_query("language_code", language_code)
            .add_channel_query("secondary_languages", secondary_languages)
            .add_channel_query("commit_strategy", commit_strategy)
            .add_channel_query("end_of_turn_threshold", end_of_turn_threshold)
            .add_channel_query(
                "eager_end_of_turn_threshold", eager_end_of_turn_threshold
            )
            .add_channel_query("end_of_turn_silence_ms", end_of_turn_silence_ms)
            .add_channel_query("vad_threshold", vad_threshold)
            .add_channel_query("vad_silence_threshold_secs", vad_silence_threshold_secs)
            .add_channel_query("min_speech_duration_ms", min_speech_duration_ms)
            .add_channel_query("min_silence_duration_ms", min_silence_duration_ms)
            .add_channel_query("include_timestamps", include_timestamps)
            .add_channel_query("include_language_detection", include_language_detection)
            .add_channel_query("keyterms", keyterms)
            .add_channel_query("no_verbatim", no_verbatim)
            .add_channel_query("multilang_mode", multilang_mode)
            .add_channel_query("diarize", diarize)
            .add_channel_query("infer_speaker_names", infer_speaker_names)
            .add_channel_query("entity_detection", entity_detection)
            .add_channel_query("entity_redaction", entity_redaction)
            .add_channel_query("entity_redaction_mode", entity_redaction_mode)
            .add_channel_query("transcript_edit", transcript_edit)
            .add_channel_query("filter_background_audio", filter_background_audio)
            .add_channel_query("keepalive_interval_ms", keepalive_interval_ms)
            .add_channel_query("enable_logging", enable_logging)
            .add_channel_query("enable_session_resume", enable_session_resume)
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
        if xi_session_id is not None:
            connect_headers["xi-session-id"] = str(
                getattr(xi_session_id, "value", xi_session_id)
            )
        if xi_resume_token is not None:
            connect_headers["xi-resume-token"] = str(
                getattr(xi_resume_token, "value", xi_resume_token)
            )
        if xi_resume_last_segment_index is not None:
            connect_headers["xi-resume-last-segment-index"] = str(
                getattr(
                    xi_resume_last_segment_index, "value", xi_resume_last_segment_index
                )
            )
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
                yield AsyncV1SpeechToTextRealtimeSocketClient(websocket=protocol)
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


class AsyncRawSpeechToTextClient:
    """
    Async raw-response client for AsyncSpeechToTextClient.
    """

    def __init__(self, client: AsyncSpeechToTextClient):
        self._client = client
        self._client_wrapper = client._client_wrapper

    async def convert(
        self,
        *,
        model_id: str,
        file: Union[CoreFile, None] = SENTINEL,
        language_code: Union[str, None] = SENTINEL,
        secondary_language_codes: Union[List[str], None] = SENTINEL,
        numbers_format: Union[
            BodySpeechToTextV1SpeechToTextPostNumbersFormat, None
        ] = SENTINEL,
        transcript_edit: Union[str, None] = SENTINEL,
        tag_audio_events: Optional[bool] = SENTINEL,
        num_speakers: Union[int, None] = SENTINEL,
        timestamps_granularity: Optional[
            BodySpeechToTextV1SpeechToTextPostTimestampsGranularity
        ] = SENTINEL,
        diarize: Optional[bool] = SENTINEL,
        diarization_threshold: Union[float, None] = SENTINEL,
        additional_formats: Optional[List[ExportOptions]] = SENTINEL,
        file_format: Optional[BodySpeechToTextV1SpeechToTextPostFileFormat] = SENTINEL,
        source_url: Union[str, None] = SENTINEL,
        webhook: Optional[bool] = SENTINEL,
        webhook_id: Union[str, None] = SENTINEL,
        temperature: Union[float, None] = SENTINEL,
        seed: Union[int, None] = SENTINEL,
        use_multi_channel: Optional[bool] = SENTINEL,
        multichannel_output_style: Optional[
            BodySpeechToTextV1SpeechToTextPostMultichannelOutputStyle
        ] = SENTINEL,
        webhook_metadata: Union[
            BodySpeechToTextV1SpeechToTextPostWebhookMetadata, None
        ] = SENTINEL,
        entity_detection: Union[
            BodySpeechToTextV1SpeechToTextPostEntityDetection, None
        ] = SENTINEL,
        no_verbatim: Optional[bool] = SENTINEL,
        use_speaker_library: Optional[bool] = SENTINEL,
        detect_speaker_roles: Optional[bool] = SENTINEL,
        infer_speaker_names: Optional[bool] = SENTINEL,
        entity_redaction: Union[
            BodySpeechToTextV1SpeechToTextPostEntityRedaction, None
        ] = SENTINEL,
        entity_redaction_mode: Optional[str] = SENTINEL,
        keyterms: Optional[List[str]] = SENTINEL,
        token: Union[str, None] = SENTINEL,
        enable_logging: Union[bool, None] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[Union[ConvertSpeechToTextResponse, Any]]:
        data = await AsyncSpeechToTextClient.convert(
            self._client,
            model_id=model_id,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "file": file,
                        "language_code": language_code,
                        "secondary_language_codes": secondary_language_codes,
                        "numbers_format": numbers_format,
                        "transcript_edit": transcript_edit,
                        "tag_audio_events": tag_audio_events,
                        "num_speakers": num_speakers,
                        "timestamps_granularity": timestamps_granularity,
                        "diarize": diarize,
                        "diarization_threshold": diarization_threshold,
                        "additional_formats": additional_formats,
                        "file_format": file_format,
                        "source_url": source_url,
                        "webhook": webhook,
                        "webhook_id": webhook_id,
                        "temperature": temperature,
                        "seed": seed,
                        "use_multi_channel": use_multi_channel,
                        "multichannel_output_style": multichannel_output_style,
                        "webhook_metadata": webhook_metadata,
                        "entity_detection": entity_detection,
                        "no_verbatim": no_verbatim,
                        "use_speaker_library": use_speaker_library,
                        "detect_speaker_roles": detect_speaker_roles,
                        "infer_speaker_names": infer_speaker_names,
                        "entity_redaction": entity_redaction,
                        "entity_redaction_mode": entity_redaction_mode,
                        "keyterms": keyterms,
                        "token": token,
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
        model_id: SpeechToTextRealtimeModelId,
        token: Optional[str] = None,
        audio_format: Optional[str] = None,
        num_channels: Optional[int] = None,
        use_multi_channel: Optional[bool] = None,
        language_code: Optional[str] = None,
        secondary_languages: Optional[List[str]] = None,
        commit_strategy: Optional[SpeechToTextRealtimeCommitStrategy] = None,
        end_of_turn_threshold: Optional[float] = None,
        eager_end_of_turn_threshold: Optional[float] = None,
        end_of_turn_silence_ms: Optional[int] = None,
        vad_threshold: Optional[float] = None,
        vad_silence_threshold_secs: Optional[float] = None,
        min_speech_duration_ms: Optional[int] = None,
        min_silence_duration_ms: Optional[int] = None,
        include_timestamps: Optional[bool] = None,
        include_language_detection: Optional[bool] = None,
        keyterms: Optional[List[str]] = None,
        no_verbatim: Optional[bool] = None,
        multilang_mode: Optional[bool] = None,
        diarize: Optional[bool] = None,
        infer_speaker_names: Optional[bool] = None,
        entity_detection: Optional[EntityDetection] = None,
        entity_redaction: Optional[EntityRedaction] = None,
        entity_redaction_mode: Optional[SpeechToTextRealtimeEntityRedactionMode] = None,
        transcript_edit: Optional[str] = None,
        filter_background_audio: Optional[bool] = None,
        keepalive_interval_ms: Optional[int] = None,
        enable_logging: Optional[bool] = None,
        enable_session_resume: Optional[bool] = None,
        xi_session_id: Optional[str] = None,
        xi_resume_token: Optional[str] = None,
        xi_resume_last_segment_index: Optional[int] = None,
        request_options: Optional[RequestOptions] = None,
    ) -> AsyncIterator["AsyncV1SpeechToTextRealtimeSocketClient"]:
        """
        Open a websocket connection to /v1/speech-to-text/realtime, delegating to the client's connect.
        """
        async with self._client.realtime(
            model_id=model_id,
            token=token,
            audio_format=audio_format,
            num_channels=num_channels,
            use_multi_channel=use_multi_channel,
            language_code=language_code,
            secondary_languages=secondary_languages,
            commit_strategy=commit_strategy,
            end_of_turn_threshold=end_of_turn_threshold,
            eager_end_of_turn_threshold=eager_end_of_turn_threshold,
            end_of_turn_silence_ms=end_of_turn_silence_ms,
            vad_threshold=vad_threshold,
            vad_silence_threshold_secs=vad_silence_threshold_secs,
            min_speech_duration_ms=min_speech_duration_ms,
            min_silence_duration_ms=min_silence_duration_ms,
            include_timestamps=include_timestamps,
            include_language_detection=include_language_detection,
            keyterms=keyterms,
            no_verbatim=no_verbatim,
            multilang_mode=multilang_mode,
            diarize=diarize,
            infer_speaker_names=infer_speaker_names,
            entity_detection=entity_detection,
            entity_redaction=entity_redaction,
            entity_redaction_mode=entity_redaction_mode,
            transcript_edit=transcript_edit,
            filter_background_audio=filter_background_audio,
            keepalive_interval_ms=keepalive_interval_ms,
            enable_logging=enable_logging,
            enable_session_resume=enable_session_resume,
            xi_session_id=xi_session_id,
            xi_resume_token=xi_resume_token,
            xi_resume_last_segment_index=xi_resume_last_segment_index,
            request_options=request_options,
        ) as socket:
            yield socket
