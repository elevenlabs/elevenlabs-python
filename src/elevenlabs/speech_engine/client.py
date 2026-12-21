import websockets.sync.client as websockets_sync_client
import platform as _platform
from typing import Any, Optional, cast as _typing_cast, Iterator, List, Union
from contextlib import contextmanager
from ..services.utils.validator import Validator
from ..services.utils.base_service import BaseService
from ..services.speech_engine_upstream_channel import SpeechEngineUpstreamSocketClient
from ..types.utils.sentinel import SENTINEL
from ..types.utils.cast_models import cast_models
from ..types.utils.base_model import construct_lenient
from ..types.utils.base_model import build_request_model
from ..types import (
    AgentCallLimits,
    AgentSortBy,
    AsrConversationalConfig,
    BaseTurnConfig,
    ConversationConfigInput,
    CreateSpeechEngineRequest,
    DuplicateSpeechEngineRequest,
    HttpValidationError,
    ListSpeechEnginesResponse,
    PrivacyConfigInput,
    SortDirection,
    SpeechEngineAuthConfig,
    SpeechEngineConfig,
    SpeechEngineConversationInitiationClientDataConfig,
    SpeechEngineResponse,
    TtsConversationalConfigInput,
    UpdateSpeechEngineRequest,
    VadConfig,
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
from typing import Awaitable, AsyncIterator
from contextlib import asynccontextmanager
from ..net.transport.websocket_compat import async_websocket_connect, websocket_url
from ..services.speech_engine_upstream_channel import (
    AsyncSpeechEngineUpstreamSocketClient,
)


class SpeechEngineClient(BaseService):
    """
    Fern-style resource client for SpeechEngineClient.
    Exposes this resource's endpoints and, when the resource has sub-resources, lazy
    accessors to its child clients (`client.<parent>.<child>.method(...)`).
    Inherits authentication, base-url and request handling from BaseService.
    """

    def __init__(self, *args, **kwargs):
        """Initialize the resource client, its child clients and method-level configs."""
        super().__init__(*args, **kwargs)
        self._raw_client = self.with_raw_response
        self._list_config: SdkConfig = {}
        self._create_config: SdkConfig = {}
        self._get_config: SdkConfig = {}
        self._update_config: SdkConfig = {}
        self._delete_config: SdkConfig = {}
        self._duplicate_config: SdkConfig = {}

    def set_list_config(self, config: SdkConfig):
        """
        Sets method-level configuration for list.

        :param SdkConfig config: Configuration dictionary to override service-level defaults.
        :return: The service instance for method chaining.
        """
        self._list_config = config
        return self

    def set_create_config(self, config: SdkConfig):
        """
        Sets method-level configuration for create.

        :param SdkConfig config: Configuration dictionary to override service-level defaults.
        :return: The service instance for method chaining.
        """
        self._create_config = config
        return self

    def set_get_config(self, config: SdkConfig):
        """
        Sets method-level configuration for get.

        :param SdkConfig config: Configuration dictionary to override service-level defaults.
        :return: The service instance for method chaining.
        """
        self._get_config = config
        return self

    def set_update_config(self, config: SdkConfig):
        """
        Sets method-level configuration for update.

        :param SdkConfig config: Configuration dictionary to override service-level defaults.
        :return: The service instance for method chaining.
        """
        self._update_config = config
        return self

    def set_delete_config(self, config: SdkConfig):
        """
        Sets method-level configuration for delete.

        :param SdkConfig config: Configuration dictionary to override service-level defaults.
        :return: The service instance for method chaining.
        """
        self._delete_config = config
        return self

    def set_duplicate_config(self, config: SdkConfig):
        """
        Sets method-level configuration for duplicate.

        :param SdkConfig config: Configuration dictionary to override service-level defaults.
        :return: The service instance for method chaining.
        """
        self._duplicate_config = config
        return self

    @property
    def with_raw_response(self) -> "RawSpeechEngineClient":
        """
        Returns a raw-response client whose methods mirror this resource but return
        ``HttpResponse[T]`` (parsed body plus the raw status code and headers) instead of
        the bare deserialized body.
        """
        return RawSpeechEngineClient(self)

    @cast_models
    def list(
        self,
        *,
        page_size: Union[int, None] = SENTINEL,
        search: Union[str, None] = SENTINEL,
        sort_direction: Union[SortDirection, None] = SENTINEL,
        sort_by: Union[AgentSortBy, None] = SENTINEL,
        cursor: Union[str, None] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> ListSpeechEnginesResponse:
        """
        Returns a paginated list of Speech Engine resources.

        Parameters
        ----------
        page_size : typing.Optional[int]
            How many Speech Engines to return at maximum. Can not exceed 100, defaults to 30.

        search : typing.Optional[str]
            Search term to filter Speech Engines by name

        sort_direction : typing.Optional[SortDirection]
            The direction to sort the results

        sort_by : typing.Optional[AgentSortBy]
            The field to sort the results by

        cursor : typing.Optional[str]
            Used for fetching next page. Cursor is returned in the response.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ListSpeechEnginesResponse
            Successful Response

        Examples
        --------
        from elevenlabs import ElevenLabs
        from elevenlabs.environment import ElevenLabsEnvironment
        from elevenlabs.types import SortDirection, AgentSortBy

        client = ElevenLabs(
            environment=ElevenLabsEnvironment.PRODUCTION,
        )
        client.speech_engine.list(
            page_size=30,
            search="search",
            sort_direction="asc",
            sort_by="name",
            cursor="cursor",
        )
        """

        Validator(int).is_optional().is_nullable().validate(page_size, "page_size")
        Validator(str).is_optional().is_nullable().validate(search, "search")
        Validator(SortDirection).is_optional().is_nullable().validate(
            sort_direction, "sort_direction"
        )
        Validator(AgentSortBy).is_optional().is_nullable().validate(sort_by, "sort_by")
        Validator(str).is_optional().is_nullable().validate(cursor, "cursor")

        resolved_config = self._get_resolved_config(self._list_config, request_options)

        serialized_request = (
            Serializer(
                f"{self._resolve_base_url(resolved_config) or ElevenLabsEnvironment.DEFAULT.url}/v1/speech-engine",
                [],
                resolved_config,
            )
            .add_header("xi-api-key", self._global_headers.get("xi-api-key"))
            .add_query("page_size", page_size)
            .add_query("search", search)
            .add_query("sort_direction", sort_direction)
            .add_query("sort_by", sort_by)
            .add_query("cursor", cursor)
            .serialize()
            .set_method("GET")
        )

        response, status, _ = self.send_request(serialized_request)
        return _typing_cast(
            ListSpeechEnginesResponse,
            (
                None
                if response in (b"", "")
                else (
                    ListSpeechEnginesResponse.model_validate(response)
                    if should_validate_response(resolved_config)
                    else construct_lenient(ListSpeechEnginesResponse, response)
                )
            ),
        )

    @cast_models
    def create(
        self,
        *,
        speech_engine: SpeechEngineConfig,
        name: Optional[str] = SENTINEL,
        asr: Optional[AsrConversationalConfig] = SENTINEL,
        tts: Optional[TtsConversationalConfigInput] = SENTINEL,
        turn: Optional[BaseTurnConfig] = SENTINEL,
        vad: Optional[VadConfig] = SENTINEL,
        conversation: Optional[ConversationConfigInput] = SENTINEL,
        privacy: Optional[PrivacyConfigInput] = SENTINEL,
        call_limits: Optional[AgentCallLimits] = SENTINEL,
        auth: Optional[SpeechEngineAuthConfig] = SENTINEL,
        language: Optional[str] = SENTINEL,
        cascade_timeout_seconds: Optional[float] = SENTINEL,
        tags: Optional[List[str]] = SENTINEL,
        overrides: Optional[
            SpeechEngineConversationInitiationClientDataConfig
        ] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> SpeechEngineResponse:
        """
        Create a new Speech Engine resource

        Parameters
        ----------
        speech_engine : SpeechEngineConfig

        name : typing.Optional[str]
            Name of the speech engine

        asr : typing.Optional[AsrConversationalConfig]

        tts : typing.Optional[TtsConversationalConfigInput]

        turn : typing.Optional[BaseTurnConfig]

        vad : typing.Optional[VadConfig]

        conversation : typing.Optional[ConversationConfigInput]

        privacy : typing.Optional[PrivacyConfigInput]

        call_limits : typing.Optional[AgentCallLimits]

        auth : typing.Optional[SpeechEngineAuthConfig]

        language : typing.Optional[str]
            Language for the speech engine

        cascade_timeout_seconds : typing.Optional[float]
            Time in seconds to wait for the upstream speech engine endpoint to respond before the attempt is abandoned and retried. Must be between 2 and 15 seconds.

        tags : typing.Optional[typing.Sequence[str]]
            Tags for categorization

        overrides : typing.Optional[SpeechEngineConversationInitiationClientDataConfig]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SpeechEngineResponse
            Successful Response

        Examples
        --------
        from elevenlabs import ElevenLabs
        from elevenlabs.environment import ElevenLabsEnvironment

        client = ElevenLabs(
            environment=ElevenLabsEnvironment.PRODUCTION,
        )
        client.speech_engine.create(
            name="Speech Engine",
            speech_engine={
                "ws_url": "ws_url"
            },
            tts={
                "voice_id": "cjVigY5qzO86Huf0OWal"
            },
            language="en",
        )
        """

        resolved_config = self._get_resolved_config(
            self._create_config, request_options
        )

        request_body = build_request_model(
            CreateSpeechEngineRequest,
            speech_engine=speech_engine,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "name": name,
                        "asr": asr,
                        "tts": tts,
                        "turn": turn,
                        "vad": vad,
                        "conversation": conversation,
                        "privacy": privacy,
                        "call_limits": call_limits,
                        "auth": auth,
                        "language": language,
                        "cascade_timeout_seconds": cascade_timeout_seconds,
                        "tags": tags,
                        "overrides": overrides,
                    }.items()
                    if v is not SENTINEL
                }
            ),
        )
        Validator(CreateSpeechEngineRequest).validate(request_body, "request_body")
        serialized_request = (
            Serializer(
                f"{self._resolve_base_url(resolved_config) or ElevenLabsEnvironment.DEFAULT.url}/v1/speech-engine",
                [],
                resolved_config,
            )
            .add_header("xi-api-key", self._global_headers.get("xi-api-key"))
            .serialize()
            .set_method("POST")
            .set_body(request_body)
        )

        response, status, _ = self.send_request(serialized_request)
        return _typing_cast(
            SpeechEngineResponse,
            (
                None
                if response in (b"", "")
                else (
                    SpeechEngineResponse.model_validate(response)
                    if should_validate_response(resolved_config)
                    else construct_lenient(SpeechEngineResponse, response)
                )
            ),
        )

    @cast_models
    def get(
        self, speech_engine_id: str, *, request_options: Optional[RequestOptions] = None
    ) -> SpeechEngineResponse:
        """
        Retrieve a Speech Engine resource

        Parameters
        ----------
        speech_engine_id : str
            The speech engine ID (accepts seng_ or agent_ prefix)

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SpeechEngineResponse
            Successful Response

        Examples
        --------
        from elevenlabs import ElevenLabs
        from elevenlabs.environment import ElevenLabsEnvironment

        client = ElevenLabs(
            environment=ElevenLabsEnvironment.PRODUCTION,
        )
        client.speech_engine.get(
            speech_engine_id="seng_3701k3ttaq12ewp8b7qv5rfyszkz",
        )
        """

        Validator(str).validate(speech_engine_id, "speech_engine_id")

        resolved_config = self._get_resolved_config(self._get_config, request_options)

        serialized_request = (
            Serializer(
                f"{self._resolve_base_url(resolved_config) or ElevenLabsEnvironment.DEFAULT.url}/v1/speech-engine/{{speech_engine_id}}",
                [],
                resolved_config,
            )
            .add_header("xi-api-key", self._global_headers.get("xi-api-key"))
            .add_path("speech_engine_id", speech_engine_id)
            .serialize()
            .set_method("GET")
        )

        response, status, _ = self.send_request(serialized_request)
        return _typing_cast(
            SpeechEngineResponse,
            (
                None
                if response in (b"", "")
                else (
                    SpeechEngineResponse.model_validate(response)
                    if should_validate_response(resolved_config)
                    else construct_lenient(SpeechEngineResponse, response)
                )
            ),
        )

    @cast_models
    def update(
        self,
        speech_engine_id: str,
        *,
        name: Union[str, None] = SENTINEL,
        speech_engine: Optional[SpeechEngineConfig] = SENTINEL,
        asr: Optional[AsrConversationalConfig] = SENTINEL,
        tts: Optional[TtsConversationalConfigInput] = SENTINEL,
        turn: Optional[BaseTurnConfig] = SENTINEL,
        vad: Optional[VadConfig] = SENTINEL,
        conversation: Optional[ConversationConfigInput] = SENTINEL,
        privacy: Optional[PrivacyConfigInput] = SENTINEL,
        call_limits: Optional[AgentCallLimits] = SENTINEL,
        auth: Optional[SpeechEngineAuthConfig] = SENTINEL,
        language: Union[str, None] = SENTINEL,
        cascade_timeout_seconds: Union[float, None] = SENTINEL,
        tags: Union[List[str], None] = SENTINEL,
        overrides: Optional[
            SpeechEngineConversationInitiationClientDataConfig
        ] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> SpeechEngineResponse:
        """
        Update a Speech Engine resource (partial update)

        Parameters
        ----------
        speech_engine_id : str
            The speech engine ID (accepts seng_ or agent_ prefix)

        name : typing.Optional[str]

        speech_engine : typing.Optional[SpeechEngineConfig]

        asr : typing.Optional[AsrConversationalConfig]

        tts : typing.Optional[TtsConversationalConfigInput]

        turn : typing.Optional[BaseTurnConfig]

        vad : typing.Optional[VadConfig]

        conversation : typing.Optional[ConversationConfigInput]

        privacy : typing.Optional[PrivacyConfigInput]

        call_limits : typing.Optional[AgentCallLimits]

        auth : typing.Optional[SpeechEngineAuthConfig]
            Who may start a conversation with this speech engine

        language : typing.Optional[str]

        cascade_timeout_seconds : typing.Optional[float]
            Time in seconds to wait for the upstream speech engine endpoint to respond before the attempt is abandoned and retried. Must be between 2 and 15 seconds.

        tags : typing.Optional[typing.Sequence[str]]

        overrides : typing.Optional[SpeechEngineConversationInitiationClientDataConfig]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SpeechEngineResponse
            Successful Response

        Examples
        --------
        from elevenlabs import ElevenLabs
        from elevenlabs.environment import ElevenLabsEnvironment

        client = ElevenLabs(
            environment=ElevenLabsEnvironment.PRODUCTION,
        )
        client.speech_engine.update(
            speech_engine_id="seng_3701k3ttaq12ewp8b7qv5rfyszkz",
            tts={
                "voice_id": "cjVigY5qzO86Huf0OWal"
            },
        )
        """

        Validator(str).validate(speech_engine_id, "speech_engine_id")

        resolved_config = self._get_resolved_config(
            self._update_config, request_options
        )

        request_body = build_request_model(
            UpdateSpeechEngineRequest,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "name": name,
                        "speech_engine": speech_engine,
                        "asr": asr,
                        "tts": tts,
                        "turn": turn,
                        "vad": vad,
                        "conversation": conversation,
                        "privacy": privacy,
                        "call_limits": call_limits,
                        "auth": auth,
                        "language": language,
                        "cascade_timeout_seconds": cascade_timeout_seconds,
                        "tags": tags,
                        "overrides": overrides,
                    }.items()
                    if v is not SENTINEL
                }
            ),
        )
        Validator(UpdateSpeechEngineRequest).validate(request_body, "request_body")
        serialized_request = (
            Serializer(
                f"{self._resolve_base_url(resolved_config) or ElevenLabsEnvironment.DEFAULT.url}/v1/speech-engine/{{speech_engine_id}}",
                [],
                resolved_config,
            )
            .add_header("xi-api-key", self._global_headers.get("xi-api-key"))
            .add_path("speech_engine_id", speech_engine_id)
            .serialize()
            .set_method("PATCH")
            .set_body(request_body)
        )

        response, status, _ = self.send_request(serialized_request)
        return _typing_cast(
            SpeechEngineResponse,
            (
                None
                if response in (b"", "")
                else (
                    SpeechEngineResponse.model_validate(response)
                    if should_validate_response(resolved_config)
                    else construct_lenient(SpeechEngineResponse, response)
                )
            ),
        )

    @cast_models
    def delete(
        self, speech_engine_id: str, *, request_options: Optional[RequestOptions] = None
    ) -> None:
        """
        Delete a Speech Engine resource

        Parameters
        ----------
        speech_engine_id : str
            The speech engine ID (accepts seng_ or agent_ prefix)

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None
            Successful Response

        Examples
        --------
        from elevenlabs import ElevenLabs
        from elevenlabs.environment import ElevenLabsEnvironment

        client = ElevenLabs(
            environment=ElevenLabsEnvironment.PRODUCTION,
        )
        client.speech_engine.delete(
            speech_engine_id="seng_3701k3ttaq12ewp8b7qv5rfyszkz",
        )
        """

        Validator(str).validate(speech_engine_id, "speech_engine_id")

        resolved_config = self._get_resolved_config(
            self._delete_config, request_options
        )

        serialized_request = (
            Serializer(
                f"{self._resolve_base_url(resolved_config) or ElevenLabsEnvironment.DEFAULT.url}/v1/speech-engine/{{speech_engine_id}}",
                [],
                resolved_config,
            )
            .add_header("xi-api-key", self._global_headers.get("xi-api-key"))
            .add_path("speech_engine_id", speech_engine_id)
            .serialize()
            .set_method("DELETE")
        )

        response, status, content = self.send_request(serialized_request)

    @cast_models
    def duplicate(
        self,
        speech_engine_id: str,
        *,
        request: Optional[DuplicateSpeechEngineRequest] = None,
        request_options: Optional[RequestOptions] = None,
    ) -> SpeechEngineResponse:
        """
        Create a new Speech Engine resource by duplicating an existing one

        Parameters
        ----------
        speech_engine_id : str
            The speech engine ID (accepts seng_ or agent_ prefix)

        request : typing.Optional[DuplicateSpeechEngineRequest]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SpeechEngineResponse
            Successful Response

        Examples
        --------
        from elevenlabs import ElevenLabs
        from elevenlabs.environment import ElevenLabsEnvironment
        from elevenlabs.types import DuplicateSpeechEngineRequest

        client = ElevenLabs(
            environment=ElevenLabsEnvironment.PRODUCTION,
        )
        client.speech_engine.duplicate(
            speech_engine_id="seng_3701k3ttaq12ewp8b7qv5rfyszkz",
            request=DuplicateSpeechEngineRequest(

            ),
        )
        """

        Validator(str).validate(speech_engine_id, "speech_engine_id")

        resolved_config = self._get_resolved_config(
            self._duplicate_config, request_options
        )

        request_body = request
        Validator(DuplicateSpeechEngineRequest).is_optional().is_nullable().validate(
            request_body, "request_body"
        )
        serialized_request = (
            Serializer(
                f"{self._resolve_base_url(resolved_config) or ElevenLabsEnvironment.DEFAULT.url}/v1/speech-engine/{{speech_engine_id}}/duplicate",
                [],
                resolved_config,
            )
            .add_header("xi-api-key", self._global_headers.get("xi-api-key"))
            .add_path("speech_engine_id", speech_engine_id)
            .serialize()
            .set_method("POST")
            .set_body(request_body)
        )

        response, status, _ = self.send_request(serialized_request)
        return _typing_cast(
            SpeechEngineResponse,
            (
                None
                if response in (b"", "")
                else (
                    SpeechEngineResponse.model_validate(response)
                    if should_validate_response(resolved_config)
                    else construct_lenient(SpeechEngineResponse, response)
                )
            ),
        )

    @contextmanager
    def upstream(
        self,
        *,
        x_eleven_labs_speech_engine_signature: Optional[str] = None,
        x_eleven_labs_speech_engine_authorization: Optional[str] = None,
        request_options: Optional[RequestOptions] = None,
    ) -> Iterator["SpeechEngineUpstreamSocketClient"]:
        """
        Open a websocket connection to /speech-engine/upstream.

        Yields a :class:`SpeechEngineUpstreamSocketClient` for the lifetime of the connection; the socket
        is closed when the context manager exits.
        """
        resolved_config = self._get_resolved_config(None, request_options)
        base_url = (
            self._resolve_base_url(resolved_config) or ElevenLabsEnvironment.DEFAULT.url
        )
        ws_url = websocket_url(base_url, "/speech-engine/upstream")

        client_headers = merge_handshake_headers(
            (self._service_config or {}).get("additional_headers")
        )
        static_headers: dict[str, str] = {}
        for header in self._default_headers.get_headers():
            static_headers = merge_handshake_headers(
                static_headers, header.get_headers()
            )
        connect_headers = {}
        if x_eleven_labs_speech_engine_signature is not None:
            connect_headers["X-ElevenLabs-Speech-Engine-Signature"] = str(
                getattr(
                    x_eleven_labs_speech_engine_signature,
                    "value",
                    x_eleven_labs_speech_engine_signature,
                )
            )
        if x_eleven_labs_speech_engine_authorization is not None:
            connect_headers["X-ElevenLabs-Speech-Engine-Authorization"] = str(
                getattr(
                    x_eleven_labs_speech_engine_authorization,
                    "value",
                    x_eleven_labs_speech_engine_authorization,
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
            "X-Fern-SDK-Version": "3.0.908",
            "User-Agent": "elevenlabs/3.0.908",
        }
        headers = merge_handshake_headers(
            identity_headers, global_headers, client_headers, static_headers
        )
        headers = merge_handshake_headers(headers, connect_headers)

        try:
            with websockets_sync_client.connect(
                ws_url, additional_headers=headers
            ) as protocol:
                yield SpeechEngineUpstreamSocketClient(websocket=protocol)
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


class RawSpeechEngineClient:
    """
    Raw-response client for SpeechEngineClient.

    Each method delegates to the matching :class:`SpeechEngineClient` method and wraps the result in
    an ``HttpResponse[T]`` so callers can read ``.data`` alongside ``.status_code`` and
    ``.headers``.
    """

    def __init__(self, client: SpeechEngineClient):
        self._client = client
        self._client_wrapper = client._client_wrapper

    def list(
        self,
        *,
        page_size: Union[int, None] = SENTINEL,
        search: Union[str, None] = SENTINEL,
        sort_direction: Union[SortDirection, None] = SENTINEL,
        sort_by: Union[AgentSortBy, None] = SENTINEL,
        cursor: Union[str, None] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[ListSpeechEnginesResponse]:
        data = SpeechEngineClient.list(
            self._client,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "page_size": page_size,
                        "search": search,
                        "sort_direction": sort_direction,
                        "sort_by": sort_by,
                        "cursor": cursor,
                    }.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)

    def create(
        self,
        *,
        speech_engine: SpeechEngineConfig,
        name: Optional[str] = SENTINEL,
        asr: Optional[AsrConversationalConfig] = SENTINEL,
        tts: Optional[TtsConversationalConfigInput] = SENTINEL,
        turn: Optional[BaseTurnConfig] = SENTINEL,
        vad: Optional[VadConfig] = SENTINEL,
        conversation: Optional[ConversationConfigInput] = SENTINEL,
        privacy: Optional[PrivacyConfigInput] = SENTINEL,
        call_limits: Optional[AgentCallLimits] = SENTINEL,
        auth: Optional[SpeechEngineAuthConfig] = SENTINEL,
        language: Optional[str] = SENTINEL,
        cascade_timeout_seconds: Optional[float] = SENTINEL,
        tags: Optional[List[str]] = SENTINEL,
        overrides: Optional[
            SpeechEngineConversationInitiationClientDataConfig
        ] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[SpeechEngineResponse]:
        data = SpeechEngineClient.create(
            self._client,
            speech_engine=speech_engine,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "name": name,
                        "asr": asr,
                        "tts": tts,
                        "turn": turn,
                        "vad": vad,
                        "conversation": conversation,
                        "privacy": privacy,
                        "call_limits": call_limits,
                        "auth": auth,
                        "language": language,
                        "cascade_timeout_seconds": cascade_timeout_seconds,
                        "tags": tags,
                        "overrides": overrides,
                    }.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)

    def get(
        self, speech_engine_id: str, *, request_options: Optional[RequestOptions] = None
    ) -> HttpResponse[SpeechEngineResponse]:
        data = SpeechEngineClient.get(
            self._client, speech_engine_id, request_options=request_options
        )
        return HttpResponse(data=data, response=self._client._last_response)

    def update(
        self,
        speech_engine_id: str,
        *,
        name: Union[str, None] = SENTINEL,
        speech_engine: Optional[SpeechEngineConfig] = SENTINEL,
        asr: Optional[AsrConversationalConfig] = SENTINEL,
        tts: Optional[TtsConversationalConfigInput] = SENTINEL,
        turn: Optional[BaseTurnConfig] = SENTINEL,
        vad: Optional[VadConfig] = SENTINEL,
        conversation: Optional[ConversationConfigInput] = SENTINEL,
        privacy: Optional[PrivacyConfigInput] = SENTINEL,
        call_limits: Optional[AgentCallLimits] = SENTINEL,
        auth: Optional[SpeechEngineAuthConfig] = SENTINEL,
        language: Union[str, None] = SENTINEL,
        cascade_timeout_seconds: Union[float, None] = SENTINEL,
        tags: Union[List[str], None] = SENTINEL,
        overrides: Optional[
            SpeechEngineConversationInitiationClientDataConfig
        ] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[SpeechEngineResponse]:
        data = SpeechEngineClient.update(
            self._client,
            speech_engine_id,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "name": name,
                        "speech_engine": speech_engine,
                        "asr": asr,
                        "tts": tts,
                        "turn": turn,
                        "vad": vad,
                        "conversation": conversation,
                        "privacy": privacy,
                        "call_limits": call_limits,
                        "auth": auth,
                        "language": language,
                        "cascade_timeout_seconds": cascade_timeout_seconds,
                        "tags": tags,
                        "overrides": overrides,
                    }.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)

    def delete(
        self, speech_engine_id: str, *, request_options: Optional[RequestOptions] = None
    ) -> HttpResponse[None]:
        SpeechEngineClient.delete(
            self._client, speech_engine_id, request_options=request_options
        )
        return HttpResponse(data=None, response=self._client._last_response)

    def duplicate(
        self,
        speech_engine_id: str,
        *,
        request: Optional[DuplicateSpeechEngineRequest] = None,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[SpeechEngineResponse]:
        data = SpeechEngineClient.duplicate(
            self._client,
            speech_engine_id,
            request=request,
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)

    @contextmanager
    def upstream(
        self,
        *,
        x_eleven_labs_speech_engine_signature: Optional[str] = None,
        x_eleven_labs_speech_engine_authorization: Optional[str] = None,
        request_options: Optional[RequestOptions] = None,
    ) -> Iterator["SpeechEngineUpstreamSocketClient"]:
        """
        Open a websocket connection to /speech-engine/upstream, delegating to the client's connect.
        """
        with self._client.upstream(
            x_eleven_labs_speech_engine_signature=x_eleven_labs_speech_engine_signature,
            x_eleven_labs_speech_engine_authorization=x_eleven_labs_speech_engine_authorization,
            request_options=request_options,
        ) as socket:
            yield socket


class AsyncSpeechEngineClient(SpeechEngineClient):
    """
    Async wrapper for SpeechEngineClient. Mirrors the sync client's endpoints (awaitable) and, for a
    resource with sub-resources, its lazy child accessors (returning the async child clients).
    """

    @property
    def with_raw_response(self) -> "AsyncRawSpeechEngineClient":  # type: ignore[override]
        """
        Returns an async raw-response client whose methods mirror this resource but return
        ``HttpResponse[T]`` (parsed body plus the raw status code and headers).
        """
        return AsyncRawSpeechEngineClient(self)

    def list(  # type: ignore[override]
        self,
        *,
        page_size: Union[int, None] = SENTINEL,
        search: Union[str, None] = SENTINEL,
        sort_direction: Union[SortDirection, None] = SENTINEL,
        sort_by: Union[AgentSortBy, None] = SENTINEL,
        cursor: Union[str, None] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> Awaitable[ListSpeechEnginesResponse]:
        """
        Returns a paginated list of Speech Engine resources.

        Parameters
        ----------
        page_size : typing.Optional[int]
            How many Speech Engines to return at maximum. Can not exceed 100, defaults to 30.

        search : typing.Optional[str]
            Search term to filter Speech Engines by name

        sort_direction : typing.Optional[SortDirection]
            The direction to sort the results

        sort_by : typing.Optional[AgentSortBy]
            The field to sort the results by

        cursor : typing.Optional[str]
            Used for fetching next page. Cursor is returned in the response.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ListSpeechEnginesResponse
            Successful Response

        Examples
        --------
        import asyncio

        from elevenlabs import AsyncElevenLabs
        from elevenlabs.environment import ElevenLabsEnvironment
        from elevenlabs.types import SortDirection, AgentSortBy

        client = AsyncElevenLabs(
            environment=ElevenLabsEnvironment.PRODUCTION,
        )


        async def main() -> None:
            await client.speech_engine.list(
                page_size=30,
                search="search",
                sort_direction="asc",
                sort_by="name",
                cursor="cursor",
            )


        asyncio.run(main())
        """
        return to_async(super().list)(
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "page_size": page_size,
                        "search": search,
                        "sort_direction": sort_direction,
                        "sort_by": sort_by,
                        "cursor": cursor,
                    }.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )

    def create(  # type: ignore[override]
        self,
        *,
        speech_engine: SpeechEngineConfig,
        name: Optional[str] = SENTINEL,
        asr: Optional[AsrConversationalConfig] = SENTINEL,
        tts: Optional[TtsConversationalConfigInput] = SENTINEL,
        turn: Optional[BaseTurnConfig] = SENTINEL,
        vad: Optional[VadConfig] = SENTINEL,
        conversation: Optional[ConversationConfigInput] = SENTINEL,
        privacy: Optional[PrivacyConfigInput] = SENTINEL,
        call_limits: Optional[AgentCallLimits] = SENTINEL,
        auth: Optional[SpeechEngineAuthConfig] = SENTINEL,
        language: Optional[str] = SENTINEL,
        cascade_timeout_seconds: Optional[float] = SENTINEL,
        tags: Optional[List[str]] = SENTINEL,
        overrides: Optional[
            SpeechEngineConversationInitiationClientDataConfig
        ] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> Awaitable[SpeechEngineResponse]:
        """
        Create a new Speech Engine resource

        Parameters
        ----------
        speech_engine : SpeechEngineConfig

        name : typing.Optional[str]
            Name of the speech engine

        asr : typing.Optional[AsrConversationalConfig]

        tts : typing.Optional[TtsConversationalConfigInput]

        turn : typing.Optional[BaseTurnConfig]

        vad : typing.Optional[VadConfig]

        conversation : typing.Optional[ConversationConfigInput]

        privacy : typing.Optional[PrivacyConfigInput]

        call_limits : typing.Optional[AgentCallLimits]

        auth : typing.Optional[SpeechEngineAuthConfig]

        language : typing.Optional[str]
            Language for the speech engine

        cascade_timeout_seconds : typing.Optional[float]
            Time in seconds to wait for the upstream speech engine endpoint to respond before the attempt is abandoned and retried. Must be between 2 and 15 seconds.

        tags : typing.Optional[typing.Sequence[str]]
            Tags for categorization

        overrides : typing.Optional[SpeechEngineConversationInitiationClientDataConfig]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SpeechEngineResponse
            Successful Response

        Examples
        --------
        import asyncio

        from elevenlabs import AsyncElevenLabs
        from elevenlabs.environment import ElevenLabsEnvironment

        client = AsyncElevenLabs(
            environment=ElevenLabsEnvironment.PRODUCTION,
        )


        async def main() -> None:
            await client.speech_engine.create(
                name="Speech Engine",
                speech_engine={
                    "ws_url": "ws_url"
                },
                tts={
                    "voice_id": "cjVigY5qzO86Huf0OWal"
                },
                language="en",
            )


        asyncio.run(main())
        """
        return to_async(super().create)(
            speech_engine=speech_engine,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "name": name,
                        "asr": asr,
                        "tts": tts,
                        "turn": turn,
                        "vad": vad,
                        "conversation": conversation,
                        "privacy": privacy,
                        "call_limits": call_limits,
                        "auth": auth,
                        "language": language,
                        "cascade_timeout_seconds": cascade_timeout_seconds,
                        "tags": tags,
                        "overrides": overrides,
                    }.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )

    def get(  # type: ignore[override]
        self, speech_engine_id: str, *, request_options: Optional[RequestOptions] = None
    ) -> Awaitable[SpeechEngineResponse]:
        """
        Retrieve a Speech Engine resource

        Parameters
        ----------
        speech_engine_id : str
            The speech engine ID (accepts seng_ or agent_ prefix)

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SpeechEngineResponse
            Successful Response

        Examples
        --------
        import asyncio

        from elevenlabs import AsyncElevenLabs
        from elevenlabs.environment import ElevenLabsEnvironment

        client = AsyncElevenLabs(
            environment=ElevenLabsEnvironment.PRODUCTION,
        )


        async def main() -> None:
            await client.speech_engine.get(
                speech_engine_id="seng_3701k3ttaq12ewp8b7qv5rfyszkz",
            )


        asyncio.run(main())
        """
        return to_async(super().get)(speech_engine_id, request_options=request_options)

    def update(  # type: ignore[override]
        self,
        speech_engine_id: str,
        *,
        name: Union[str, None] = SENTINEL,
        speech_engine: Optional[SpeechEngineConfig] = SENTINEL,
        asr: Optional[AsrConversationalConfig] = SENTINEL,
        tts: Optional[TtsConversationalConfigInput] = SENTINEL,
        turn: Optional[BaseTurnConfig] = SENTINEL,
        vad: Optional[VadConfig] = SENTINEL,
        conversation: Optional[ConversationConfigInput] = SENTINEL,
        privacy: Optional[PrivacyConfigInput] = SENTINEL,
        call_limits: Optional[AgentCallLimits] = SENTINEL,
        auth: Optional[SpeechEngineAuthConfig] = SENTINEL,
        language: Union[str, None] = SENTINEL,
        cascade_timeout_seconds: Union[float, None] = SENTINEL,
        tags: Union[List[str], None] = SENTINEL,
        overrides: Optional[
            SpeechEngineConversationInitiationClientDataConfig
        ] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> Awaitable[SpeechEngineResponse]:
        """
        Update a Speech Engine resource (partial update)

        Parameters
        ----------
        speech_engine_id : str
            The speech engine ID (accepts seng_ or agent_ prefix)

        name : typing.Optional[str]

        speech_engine : typing.Optional[SpeechEngineConfig]

        asr : typing.Optional[AsrConversationalConfig]

        tts : typing.Optional[TtsConversationalConfigInput]

        turn : typing.Optional[BaseTurnConfig]

        vad : typing.Optional[VadConfig]

        conversation : typing.Optional[ConversationConfigInput]

        privacy : typing.Optional[PrivacyConfigInput]

        call_limits : typing.Optional[AgentCallLimits]

        auth : typing.Optional[SpeechEngineAuthConfig]
            Who may start a conversation with this speech engine

        language : typing.Optional[str]

        cascade_timeout_seconds : typing.Optional[float]
            Time in seconds to wait for the upstream speech engine endpoint to respond before the attempt is abandoned and retried. Must be between 2 and 15 seconds.

        tags : typing.Optional[typing.Sequence[str]]

        overrides : typing.Optional[SpeechEngineConversationInitiationClientDataConfig]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SpeechEngineResponse
            Successful Response

        Examples
        --------
        import asyncio

        from elevenlabs import AsyncElevenLabs
        from elevenlabs.environment import ElevenLabsEnvironment

        client = AsyncElevenLabs(
            environment=ElevenLabsEnvironment.PRODUCTION,
        )


        async def main() -> None:
            await client.speech_engine.update(
                speech_engine_id="seng_3701k3ttaq12ewp8b7qv5rfyszkz",
                tts={
                    "voice_id": "cjVigY5qzO86Huf0OWal"
                },
            )


        asyncio.run(main())
        """
        return to_async(super().update)(
            speech_engine_id,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "name": name,
                        "speech_engine": speech_engine,
                        "asr": asr,
                        "tts": tts,
                        "turn": turn,
                        "vad": vad,
                        "conversation": conversation,
                        "privacy": privacy,
                        "call_limits": call_limits,
                        "auth": auth,
                        "language": language,
                        "cascade_timeout_seconds": cascade_timeout_seconds,
                        "tags": tags,
                        "overrides": overrides,
                    }.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )

    def delete(  # type: ignore[override]
        self, speech_engine_id: str, *, request_options: Optional[RequestOptions] = None
    ) -> Awaitable[None]:
        """
        Delete a Speech Engine resource

        Parameters
        ----------
        speech_engine_id : str
            The speech engine ID (accepts seng_ or agent_ prefix)

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None
            Successful Response

        Examples
        --------
        import asyncio

        from elevenlabs import AsyncElevenLabs
        from elevenlabs.environment import ElevenLabsEnvironment

        client = AsyncElevenLabs(
            environment=ElevenLabsEnvironment.PRODUCTION,
        )


        async def main() -> None:
            await client.speech_engine.delete(
                speech_engine_id="seng_3701k3ttaq12ewp8b7qv5rfyszkz",
            )


        asyncio.run(main())
        """
        return to_async(super().delete)(
            speech_engine_id, request_options=request_options
        )

    def duplicate(  # type: ignore[override]
        self,
        speech_engine_id: str,
        *,
        request: Optional[DuplicateSpeechEngineRequest] = None,
        request_options: Optional[RequestOptions] = None,
    ) -> Awaitable[SpeechEngineResponse]:
        """
        Create a new Speech Engine resource by duplicating an existing one

        Parameters
        ----------
        speech_engine_id : str
            The speech engine ID (accepts seng_ or agent_ prefix)

        request : typing.Optional[DuplicateSpeechEngineRequest]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SpeechEngineResponse
            Successful Response

        Examples
        --------
        import asyncio

        from elevenlabs import AsyncElevenLabs
        from elevenlabs.environment import ElevenLabsEnvironment
        from elevenlabs.types import DuplicateSpeechEngineRequest

        client = AsyncElevenLabs(
            environment=ElevenLabsEnvironment.PRODUCTION,
        )


        async def main() -> None:
            await client.speech_engine.duplicate(
                speech_engine_id="seng_3701k3ttaq12ewp8b7qv5rfyszkz",
                request=DuplicateSpeechEngineRequest(

                ),
            )


        asyncio.run(main())
        """
        return to_async(super().duplicate)(
            speech_engine_id, request=request, request_options=request_options
        )

    @asynccontextmanager
    async def upstream(  # type: ignore[override]
        self,
        *,
        x_eleven_labs_speech_engine_signature: Optional[str] = None,
        x_eleven_labs_speech_engine_authorization: Optional[str] = None,
        request_options: Optional[RequestOptions] = None,
    ) -> AsyncIterator["AsyncSpeechEngineUpstreamSocketClient"]:
        """
        Open a websocket connection to /speech-engine/upstream.
        """
        resolved_config = self._get_resolved_config(None, request_options)
        base_url = (
            self._resolve_base_url(resolved_config) or ElevenLabsEnvironment.DEFAULT.url
        )
        ws_url = websocket_url(base_url, "/speech-engine/upstream")

        client_headers = merge_handshake_headers(
            (self._service_config or {}).get("additional_headers")
        )
        static_headers: dict[str, str] = {}
        for header in self._default_headers.get_headers():
            static_headers = merge_handshake_headers(
                static_headers, header.get_headers()
            )
        connect_headers = {}
        if x_eleven_labs_speech_engine_signature is not None:
            connect_headers["X-ElevenLabs-Speech-Engine-Signature"] = str(
                getattr(
                    x_eleven_labs_speech_engine_signature,
                    "value",
                    x_eleven_labs_speech_engine_signature,
                )
            )
        if x_eleven_labs_speech_engine_authorization is not None:
            connect_headers["X-ElevenLabs-Speech-Engine-Authorization"] = str(
                getattr(
                    x_eleven_labs_speech_engine_authorization,
                    "value",
                    x_eleven_labs_speech_engine_authorization,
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
            "X-Fern-SDK-Version": "3.0.908",
            "User-Agent": "elevenlabs/3.0.908",
        }
        headers = merge_handshake_headers(
            identity_headers, global_headers, client_headers, static_headers
        )
        headers = merge_handshake_headers(headers, connect_headers)

        try:
            async with async_websocket_connect(ws_url, headers=headers) as protocol:
                yield AsyncSpeechEngineUpstreamSocketClient(websocket=protocol)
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


class AsyncRawSpeechEngineClient:
    """
    Async raw-response client for AsyncSpeechEngineClient.
    """

    def __init__(self, client: AsyncSpeechEngineClient):
        self._client = client
        self._client_wrapper = client._client_wrapper

    async def list(
        self,
        *,
        page_size: Union[int, None] = SENTINEL,
        search: Union[str, None] = SENTINEL,
        sort_direction: Union[SortDirection, None] = SENTINEL,
        sort_by: Union[AgentSortBy, None] = SENTINEL,
        cursor: Union[str, None] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[ListSpeechEnginesResponse]:
        data = await AsyncSpeechEngineClient.list(
            self._client,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "page_size": page_size,
                        "search": search,
                        "sort_direction": sort_direction,
                        "sort_by": sort_by,
                        "cursor": cursor,
                    }.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)

    async def create(
        self,
        *,
        speech_engine: SpeechEngineConfig,
        name: Optional[str] = SENTINEL,
        asr: Optional[AsrConversationalConfig] = SENTINEL,
        tts: Optional[TtsConversationalConfigInput] = SENTINEL,
        turn: Optional[BaseTurnConfig] = SENTINEL,
        vad: Optional[VadConfig] = SENTINEL,
        conversation: Optional[ConversationConfigInput] = SENTINEL,
        privacy: Optional[PrivacyConfigInput] = SENTINEL,
        call_limits: Optional[AgentCallLimits] = SENTINEL,
        auth: Optional[SpeechEngineAuthConfig] = SENTINEL,
        language: Optional[str] = SENTINEL,
        cascade_timeout_seconds: Optional[float] = SENTINEL,
        tags: Optional[List[str]] = SENTINEL,
        overrides: Optional[
            SpeechEngineConversationInitiationClientDataConfig
        ] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[SpeechEngineResponse]:
        data = await AsyncSpeechEngineClient.create(
            self._client,
            speech_engine=speech_engine,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "name": name,
                        "asr": asr,
                        "tts": tts,
                        "turn": turn,
                        "vad": vad,
                        "conversation": conversation,
                        "privacy": privacy,
                        "call_limits": call_limits,
                        "auth": auth,
                        "language": language,
                        "cascade_timeout_seconds": cascade_timeout_seconds,
                        "tags": tags,
                        "overrides": overrides,
                    }.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)

    async def get(
        self, speech_engine_id: str, *, request_options: Optional[RequestOptions] = None
    ) -> HttpResponse[SpeechEngineResponse]:
        data = await AsyncSpeechEngineClient.get(
            self._client, speech_engine_id, request_options=request_options
        )
        return HttpResponse(data=data, response=self._client._last_response)

    async def update(
        self,
        speech_engine_id: str,
        *,
        name: Union[str, None] = SENTINEL,
        speech_engine: Optional[SpeechEngineConfig] = SENTINEL,
        asr: Optional[AsrConversationalConfig] = SENTINEL,
        tts: Optional[TtsConversationalConfigInput] = SENTINEL,
        turn: Optional[BaseTurnConfig] = SENTINEL,
        vad: Optional[VadConfig] = SENTINEL,
        conversation: Optional[ConversationConfigInput] = SENTINEL,
        privacy: Optional[PrivacyConfigInput] = SENTINEL,
        call_limits: Optional[AgentCallLimits] = SENTINEL,
        auth: Optional[SpeechEngineAuthConfig] = SENTINEL,
        language: Union[str, None] = SENTINEL,
        cascade_timeout_seconds: Union[float, None] = SENTINEL,
        tags: Union[List[str], None] = SENTINEL,
        overrides: Optional[
            SpeechEngineConversationInitiationClientDataConfig
        ] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[SpeechEngineResponse]:
        data = await AsyncSpeechEngineClient.update(
            self._client,
            speech_engine_id,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "name": name,
                        "speech_engine": speech_engine,
                        "asr": asr,
                        "tts": tts,
                        "turn": turn,
                        "vad": vad,
                        "conversation": conversation,
                        "privacy": privacy,
                        "call_limits": call_limits,
                        "auth": auth,
                        "language": language,
                        "cascade_timeout_seconds": cascade_timeout_seconds,
                        "tags": tags,
                        "overrides": overrides,
                    }.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)

    async def delete(
        self, speech_engine_id: str, *, request_options: Optional[RequestOptions] = None
    ) -> HttpResponse[None]:
        await AsyncSpeechEngineClient.delete(
            self._client, speech_engine_id, request_options=request_options
        )
        return HttpResponse(data=None, response=self._client._last_response)

    async def duplicate(
        self,
        speech_engine_id: str,
        *,
        request: Optional[DuplicateSpeechEngineRequest] = None,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[SpeechEngineResponse]:
        data = await AsyncSpeechEngineClient.duplicate(
            self._client,
            speech_engine_id,
            request=request,
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)

    @asynccontextmanager
    async def upstream(
        self,
        *,
        x_eleven_labs_speech_engine_signature: Optional[str] = None,
        x_eleven_labs_speech_engine_authorization: Optional[str] = None,
        request_options: Optional[RequestOptions] = None,
    ) -> AsyncIterator["AsyncSpeechEngineUpstreamSocketClient"]:
        """
        Open a websocket connection to /speech-engine/upstream, delegating to the client's connect.
        """
        async with self._client.upstream(
            x_eleven_labs_speech_engine_signature=x_eleven_labs_speech_engine_signature,
            x_eleven_labs_speech_engine_authorization=x_eleven_labs_speech_engine_authorization,
            request_options=request_options,
        ) as socket:
            yield socket
