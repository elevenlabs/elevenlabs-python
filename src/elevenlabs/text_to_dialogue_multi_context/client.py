import websockets.sync.client as websockets_sync_client
import platform as _platform
from typing import Any, Optional, cast as _typing_cast, Iterator
from contextlib import contextmanager
from ..services.v_1_text_to_dialogue_multi_stream_input_channel import (
    V1TextToDialogueMultiStreamInputSocketClient,
)
from ..services.utils.validator import Validator
from ..services.utils.base_service import BaseService
from ..types.utils.cast_models import cast_models
from ..types import TextToDialogueMultiContextRealtimeApplyTextNormalization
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
from ..net.transport.api_error import ApiError
from ..net.sdk_config import SdkConfig
from ..net.environment.environment import ElevenLabsEnvironment
from ..core.request_options import RequestOptions
from ..services.async_.utils.to_async import to_async
from typing import Awaitable, AsyncIterator
from contextlib import asynccontextmanager
from ..net.transport.websocket_compat import async_websocket_connect, websocket_url
from ..services.v_1_text_to_dialogue_multi_stream_input_channel import (
    AsyncV1TextToDialogueMultiStreamInputSocketClient,
)


class TextToDialogueMultiContextClient(BaseService):
    """
    Fern-style resource client for TextToDialogueMultiContextClient.
    Exposes this resource's endpoints and, when the resource has sub-resources, lazy
    accessors to its child clients (`client.<parent>.<child>.method(...)`).
    Inherits authentication, base-url and request handling from BaseService.
    """

    def __init__(self, *args, **kwargs):
        """Initialize the resource client, its child clients and method-level configs."""
        super().__init__(*args, **kwargs)
        self._raw_client = self.with_raw_response

    @property
    def with_raw_response(self) -> "RawTextToDialogueMultiContextClient":
        """
        Returns a raw-response client whose methods mirror this resource but return
        ``HttpResponse[T]`` (parsed body plus the raw status code and headers) instead of
        the bare deserialized body.
        """
        return RawTextToDialogueMultiContextClient(self)

    @contextmanager
    def realtime(
        self,
        *,
        model_id: Optional[str] = None,
        output_format: Optional[str] = None,
        language_code: Optional[str] = None,
        sync_alignment: Optional[bool] = None,
        apply_text_normalization: Optional[
            TextToDialogueMultiContextRealtimeApplyTextNormalization
        ] = None,
        seed: Optional[int] = None,
        enable_logging: Optional[bool] = None,
        request_options: Optional[RequestOptions] = None,
    ) -> Iterator["V1TextToDialogueMultiStreamInputSocketClient"]:
        """
        Open a websocket connection to /v1/text-to-dialogue/multi-stream-input.

        Yields a :class:`V1TextToDialogueMultiStreamInputSocketClient` for the lifetime of the connection; the socket
        is closed when the context manager exits.
        """
        resolved_config = self._get_resolved_config(None, request_options)
        base_url = (
            self._resolve_base_url(resolved_config) or ElevenLabsEnvironment.DEFAULT.url
        )
        ws_url = websocket_url(base_url, "/v1/text-to-dialogue/multi-stream-input")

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
            "X-Fern-SDK-Version": "3.0.906",
            "User-Agent": "elevenlabs/3.0.906",
        }
        headers = merge_handshake_headers(
            identity_headers, global_headers, client_headers, static_headers
        )
        headers = merge_handshake_headers(headers, connect_headers)

        try:
            with websockets_sync_client.connect(
                ws_url, additional_headers=headers
            ) as protocol:
                yield V1TextToDialogueMultiStreamInputSocketClient(websocket=protocol)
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


class RawTextToDialogueMultiContextClient:
    """
    Raw-response client for TextToDialogueMultiContextClient.

    Each method delegates to the matching :class:`TextToDialogueMultiContextClient` method and wraps the result in
    an ``HttpResponse[T]`` so callers can read ``.data`` alongside ``.status_code`` and
    ``.headers``.
    """

    def __init__(self, client: TextToDialogueMultiContextClient):
        self._client = client
        self._client_wrapper = client._client_wrapper

    @contextmanager
    def realtime(
        self,
        *,
        model_id: Optional[str] = None,
        output_format: Optional[str] = None,
        language_code: Optional[str] = None,
        sync_alignment: Optional[bool] = None,
        apply_text_normalization: Optional[
            TextToDialogueMultiContextRealtimeApplyTextNormalization
        ] = None,
        seed: Optional[int] = None,
        enable_logging: Optional[bool] = None,
        request_options: Optional[RequestOptions] = None,
    ) -> Iterator["V1TextToDialogueMultiStreamInputSocketClient"]:
        """
        Open a websocket connection to /v1/text-to-dialogue/multi-stream-input, delegating to the client's connect.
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


class AsyncTextToDialogueMultiContextClient(TextToDialogueMultiContextClient):
    """
    Async wrapper for TextToDialogueMultiContextClient. Mirrors the sync client's endpoints (awaitable) and, for a
    resource with sub-resources, its lazy child accessors (returning the async child clients).
    """

    @property
    def with_raw_response(self) -> "AsyncRawTextToDialogueMultiContextClient":  # type: ignore[override]
        """
        Returns an async raw-response client whose methods mirror this resource but return
        ``HttpResponse[T]`` (parsed body plus the raw status code and headers).
        """
        return AsyncRawTextToDialogueMultiContextClient(self)

    @asynccontextmanager
    async def realtime(  # type: ignore[override]
        self,
        *,
        model_id: Optional[str] = None,
        output_format: Optional[str] = None,
        language_code: Optional[str] = None,
        sync_alignment: Optional[bool] = None,
        apply_text_normalization: Optional[
            TextToDialogueMultiContextRealtimeApplyTextNormalization
        ] = None,
        seed: Optional[int] = None,
        enable_logging: Optional[bool] = None,
        request_options: Optional[RequestOptions] = None,
    ) -> AsyncIterator["AsyncV1TextToDialogueMultiStreamInputSocketClient"]:
        """
        Open a websocket connection to /v1/text-to-dialogue/multi-stream-input.
        """
        resolved_config = self._get_resolved_config(None, request_options)
        base_url = (
            self._resolve_base_url(resolved_config) or ElevenLabsEnvironment.DEFAULT.url
        )
        ws_url = websocket_url(base_url, "/v1/text-to-dialogue/multi-stream-input")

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
            "X-Fern-SDK-Version": "3.0.906",
            "User-Agent": "elevenlabs/3.0.906",
        }
        headers = merge_handshake_headers(
            identity_headers, global_headers, client_headers, static_headers
        )
        headers = merge_handshake_headers(headers, connect_headers)

        try:
            async with async_websocket_connect(ws_url, headers=headers) as protocol:
                yield AsyncV1TextToDialogueMultiStreamInputSocketClient(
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


class AsyncRawTextToDialogueMultiContextClient:
    """
    Async raw-response client for AsyncTextToDialogueMultiContextClient.
    """

    def __init__(self, client: AsyncTextToDialogueMultiContextClient):
        self._client = client
        self._client_wrapper = client._client_wrapper

    @asynccontextmanager
    async def realtime(
        self,
        *,
        model_id: Optional[str] = None,
        output_format: Optional[str] = None,
        language_code: Optional[str] = None,
        sync_alignment: Optional[bool] = None,
        apply_text_normalization: Optional[
            TextToDialogueMultiContextRealtimeApplyTextNormalization
        ] = None,
        seed: Optional[int] = None,
        enable_logging: Optional[bool] = None,
        request_options: Optional[RequestOptions] = None,
    ) -> AsyncIterator["AsyncV1TextToDialogueMultiStreamInputSocketClient"]:
        """
        Open a websocket connection to /v1/text-to-dialogue/multi-stream-input, delegating to the client's connect.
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
