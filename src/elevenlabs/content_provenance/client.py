from typing import Any, Optional, cast as _typing_cast, Union
from ..services.utils.validator import Validator
from ..services.utils.base_service import BaseService
from ..types.utils.sentinel import SENTINEL
from ..types.utils.cast_models import cast_models
from ..types.utils.base_model import construct_lenient
from ..types.utils.base_model import build_request_model
from ..types import (
    BodyCheckWatermarkV1ContentProvenanceWatermarkPost,
    HttpValidationError,
    WatermarkCheck,
)
from ..net.transport.serializer import Serializer
from ..net.transport.http_response import HttpResponse
from ..net.sdk_config import should_validate_response
from ..net.sdk_config import SdkConfig
from ..net.environment.environment import ElevenLabsEnvironment
from ..core.request_options import RequestOptions
from ..core.file import File as CoreFile
from ..services.async_.utils.to_async import to_async
from typing import Awaitable


class ContentProvenanceClient(BaseService):
    """
    Fern-style resource client for ContentProvenanceClient.
    Exposes this resource's endpoints and, when the resource has sub-resources, lazy
    accessors to its child clients (`client.<parent>.<child>.method(...)`).
    Inherits authentication, base-url and request handling from BaseService.
    """

    def __init__(self, *args, **kwargs):
        """Initialize the resource client, its child clients and method-level configs."""
        super().__init__(*args, **kwargs)
        self._raw_client = self.with_raw_response
        self._watermark_config: SdkConfig = {}

    def set_watermark_config(self, config: SdkConfig):
        """
        Sets method-level configuration for watermark.

        :param SdkConfig config: Configuration dictionary to override service-level defaults.
        :return: The service instance for method chaining.
        """
        self._watermark_config = config
        return self

    @property
    def with_raw_response(self) -> "RawContentProvenanceClient":
        """
        Returns a raw-response client whose methods mirror this resource but return
        ``HttpResponse[T]`` (parsed body plus the raw status code and headers) instead of
        the bare deserialized body.
        """
        return RawContentProvenanceClient(self)

    @cast_models
    def watermark(
        self,
        *,
        file: CoreFile,
        version: Union[str, None] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> WatermarkCheck:
        """
        Check an audio file for an embedded ElevenLabs watermark. This endpoint is in beta and may change.

        Parameters
        ----------
        file : core.File
            Audio file to check for an embedded watermark.

        version : typing.Optional[str]
            Watermark decoder version. Defaults to latest.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        WatermarkCheck
            Successful Response

        Examples
        --------
        from elevenlabs import ElevenLabs
        from elevenlabs.environment import ElevenLabsEnvironment

        client = ElevenLabs(
            environment=ElevenLabsEnvironment.PRODUCTION,
        )
        client.content_provenance.watermark(
            file="file",
        )
        """

        resolved_config = self._get_resolved_config(
            self._watermark_config, request_options
        )

        request_body = build_request_model(
            BodyCheckWatermarkV1ContentProvenanceWatermarkPost,
            file=file,
            **dict[str, Any](
                {k: v for k, v in {"version": version}.items() if v is not SENTINEL}
            ),
        )
        Validator(BodyCheckWatermarkV1ContentProvenanceWatermarkPost).validate(
            request_body, "request_body"
        )
        serialized_request = (
            Serializer(
                f"{self._resolve_base_url(resolved_config) or ElevenLabsEnvironment.DEFAULT.url}/v1/content-provenance/watermark",
                [],
                resolved_config,
            )
            .add_header("xi-api-key", self._global_headers.get("xi-api-key"))
            .serialize()
            .set_method("POST")
            .set_body(request_body, "multipart/form-data")
        )

        response, status, _ = self.send_request(serialized_request)
        return _typing_cast(
            WatermarkCheck,
            (
                None
                if response in (b"", "")
                else (
                    WatermarkCheck.model_validate(response)
                    if should_validate_response(resolved_config)
                    else construct_lenient(WatermarkCheck, response)
                )
            ),
        )


class RawContentProvenanceClient:
    """
    Raw-response client for ContentProvenanceClient.

    Each method delegates to the matching :class:`ContentProvenanceClient` method and wraps the result in
    an ``HttpResponse[T]`` so callers can read ``.data`` alongside ``.status_code`` and
    ``.headers``.
    """

    def __init__(self, client: ContentProvenanceClient):
        self._client = client
        self._client_wrapper = client._client_wrapper

    def watermark(
        self,
        *,
        file: CoreFile,
        version: Union[str, None] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[WatermarkCheck]:
        data = ContentProvenanceClient.watermark(
            self._client,
            file=file,
            **dict[str, Any](
                {k: v for k, v in {"version": version}.items() if v is not SENTINEL}
            ),
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)


class AsyncContentProvenanceClient(ContentProvenanceClient):
    """
    Async wrapper for ContentProvenanceClient. Mirrors the sync client's endpoints (awaitable) and, for a
    resource with sub-resources, its lazy child accessors (returning the async child clients).
    """

    @property
    def with_raw_response(self) -> "AsyncRawContentProvenanceClient":  # type: ignore[override]
        """
        Returns an async raw-response client whose methods mirror this resource but return
        ``HttpResponse[T]`` (parsed body plus the raw status code and headers).
        """
        return AsyncRawContentProvenanceClient(self)

    def watermark(  # type: ignore[override]
        self,
        *,
        file: CoreFile,
        version: Union[str, None] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> Awaitable[WatermarkCheck]:
        """
        Check an audio file for an embedded ElevenLabs watermark. This endpoint is in beta and may change.

        Parameters
        ----------
        file : core.File
            Audio file to check for an embedded watermark.

        version : typing.Optional[str]
            Watermark decoder version. Defaults to latest.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        WatermarkCheck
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
            await client.content_provenance.watermark(
                file="file",
            )


        asyncio.run(main())
        """
        return to_async(super().watermark)(
            file=file,
            **dict[str, Any](
                {k: v for k, v in {"version": version}.items() if v is not SENTINEL}
            ),
            request_options=request_options,
        )


class AsyncRawContentProvenanceClient:
    """
    Async raw-response client for AsyncContentProvenanceClient.
    """

    def __init__(self, client: AsyncContentProvenanceClient):
        self._client = client
        self._client_wrapper = client._client_wrapper

    async def watermark(
        self,
        *,
        file: CoreFile,
        version: Union[str, None] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[WatermarkCheck]:
        data = await AsyncContentProvenanceClient.watermark(
            self._client,
            file=file,
            **dict[str, Any](
                {k: v for k, v in {"version": version}.items() if v is not SENTINEL}
            ),
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)
