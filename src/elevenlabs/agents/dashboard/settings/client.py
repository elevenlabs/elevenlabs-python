from typing import Any, Optional, cast as _typing_cast, List, Union
from ....services.utils.validator import Validator
from ....services.utils.base_service import BaseService
from ....types.utils.sentinel import SENTINEL
from ....types.utils.cast_models import cast_models
from ....types.utils.base_model import construct_lenient
from ....types.utils.base_model import build_request_model
from ....types import (
    GetConvAiDashboardSettingsResponseModel,
    HttpValidationError,
    PatchConvAiDashboardSettingsRequest,
    PatchConvAiDashboardSettingsRequestChartsItem,
)
from ....net.transport.serializer import Serializer
from ....net.transport.http_response import HttpResponse
from ....net.sdk_config import should_validate_response
from ....net.sdk_config import SdkConfig
from ....net.environment.environment import ElevenLabsEnvironment
from ....core.request_options import RequestOptions
from ....services.async_.utils.to_async import to_async
from typing import Awaitable


class SettingsClient(BaseService):
    """
    Fern-style resource client for SettingsClient.
    Exposes this resource's endpoints and, when the resource has sub-resources, lazy
    accessors to its child clients (`client.<parent>.<child>.method(...)`).
    Inherits authentication, base-url and request handling from BaseService.
    """

    def __init__(self, *args, **kwargs):
        """Initialize the resource client, its child clients and method-level configs."""
        super().__init__(*args, **kwargs)
        self._raw_client = self.with_raw_response
        self._get_config: SdkConfig = {}
        self._update_config: SdkConfig = {}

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

    @property
    def with_raw_response(self) -> "RawSettingsClient":
        """
        Returns a raw-response client whose methods mirror this resource but return
        ``HttpResponse[T]`` (parsed body plus the raw status code and headers) instead of
        the bare deserialized body.
        """
        return RawSettingsClient(self)

    @cast_models
    def get(
        self, *, request_options: Optional[RequestOptions] = None
    ) -> GetConvAiDashboardSettingsResponseModel:
        """
        Retrieve Convai dashboard settings for the workspace

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetConvAiDashboardSettingsResponseModel
            Successful Response

        Examples
        --------
        from elevenlabs import ElevenLabs
        from elevenlabs.environment import ElevenLabsEnvironment

        client = ElevenLabs(
            environment=ElevenLabsEnvironment.PRODUCTION,
        )
        client.agents.dashboard.settings.get()
        """

        resolved_config = self._get_resolved_config(self._get_config, request_options)

        serialized_request = (
            Serializer(
                f"{self._resolve_base_url(resolved_config) or ElevenLabsEnvironment.DEFAULT.url}/v1/convai/settings/dashboard",
                [],
                resolved_config,
            )
            .add_header("xi-api-key", self._global_headers.get("xi-api-key"))
            .serialize()
            .set_method("GET")
        )

        response, status, _ = self.send_request(serialized_request)
        return _typing_cast(
            GetConvAiDashboardSettingsResponseModel,
            (
                None
                if response in (b"", "")
                else (
                    GetConvAiDashboardSettingsResponseModel.model_validate(response)
                    if should_validate_response(resolved_config)
                    else construct_lenient(
                        GetConvAiDashboardSettingsResponseModel, response
                    )
                )
            ),
        )

    @cast_models
    def update(
        self,
        *,
        charts: Optional[
            List[PatchConvAiDashboardSettingsRequestChartsItem]
        ] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> GetConvAiDashboardSettingsResponseModel:
        """
        Update Convai dashboard settings for the workspace

        Parameters
        ----------
        charts : typing.Optional[typing.Sequence[PatchConvAiDashboardSettingsRequestChartsItem]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetConvAiDashboardSettingsResponseModel
            Successful Response

        Examples
        --------
        from elevenlabs import ElevenLabs
        from elevenlabs.environment import ElevenLabsEnvironment

        client = ElevenLabs(
            environment=ElevenLabsEnvironment.PRODUCTION,
        )
        client.agents.dashboard.settings.update()
        """

        resolved_config = self._get_resolved_config(
            self._update_config, request_options
        )

        request_body = build_request_model(
            PatchConvAiDashboardSettingsRequest,
            **dict[str, Any](
                {k: v for k, v in {"charts": charts}.items() if v is not SENTINEL}
            ),
        )
        Validator(PatchConvAiDashboardSettingsRequest).validate(
            request_body, "request_body"
        )
        serialized_request = (
            Serializer(
                f"{self._resolve_base_url(resolved_config) or ElevenLabsEnvironment.DEFAULT.url}/v1/convai/settings/dashboard",
                [],
                resolved_config,
            )
            .add_header("xi-api-key", self._global_headers.get("xi-api-key"))
            .serialize()
            .set_method("PATCH")
            .set_body(request_body)
        )

        response, status, _ = self.send_request(serialized_request)
        return _typing_cast(
            GetConvAiDashboardSettingsResponseModel,
            (
                None
                if response in (b"", "")
                else (
                    GetConvAiDashboardSettingsResponseModel.model_validate(response)
                    if should_validate_response(resolved_config)
                    else construct_lenient(
                        GetConvAiDashboardSettingsResponseModel, response
                    )
                )
            ),
        )


class RawSettingsClient:
    """
    Raw-response client for SettingsClient.

    Each method delegates to the matching :class:`SettingsClient` method and wraps the result in
    an ``HttpResponse[T]`` so callers can read ``.data`` alongside ``.status_code`` and
    ``.headers``.
    """

    def __init__(self, client: SettingsClient):
        self._client = client
        self._client_wrapper = client._client_wrapper

    def get(
        self, *, request_options: Optional[RequestOptions] = None
    ) -> HttpResponse[GetConvAiDashboardSettingsResponseModel]:
        data = SettingsClient.get(self._client, request_options=request_options)
        return HttpResponse(data=data, response=self._client._last_response)

    def update(
        self,
        *,
        charts: Optional[
            List[PatchConvAiDashboardSettingsRequestChartsItem]
        ] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[GetConvAiDashboardSettingsResponseModel]:
        data = SettingsClient.update(
            self._client,
            **dict[str, Any](
                {k: v for k, v in {"charts": charts}.items() if v is not SENTINEL}
            ),
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)


class AsyncSettingsClient(SettingsClient):
    """
    Async wrapper for SettingsClient. Mirrors the sync client's endpoints (awaitable) and, for a
    resource with sub-resources, its lazy child accessors (returning the async child clients).
    """

    @property
    def with_raw_response(self) -> "AsyncRawSettingsClient":  # type: ignore[override]
        """
        Returns an async raw-response client whose methods mirror this resource but return
        ``HttpResponse[T]`` (parsed body plus the raw status code and headers).
        """
        return AsyncRawSettingsClient(self)

    def get(  # type: ignore[override]
        self, *, request_options: Optional[RequestOptions] = None
    ) -> Awaitable[GetConvAiDashboardSettingsResponseModel]:
        """
        Retrieve Convai dashboard settings for the workspace

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetConvAiDashboardSettingsResponseModel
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
            await client.agents.dashboard.settings.get()


        asyncio.run(main())
        """
        return to_async(super().get)(request_options=request_options)

    def update(  # type: ignore[override]
        self,
        *,
        charts: Optional[
            List[PatchConvAiDashboardSettingsRequestChartsItem]
        ] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> Awaitable[GetConvAiDashboardSettingsResponseModel]:
        """
        Update Convai dashboard settings for the workspace

        Parameters
        ----------
        charts : typing.Optional[typing.Sequence[PatchConvAiDashboardSettingsRequestChartsItem]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetConvAiDashboardSettingsResponseModel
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
            await client.agents.dashboard.settings.update()


        asyncio.run(main())
        """
        return to_async(super().update)(
            **dict[str, Any](
                {k: v for k, v in {"charts": charts}.items() if v is not SENTINEL}
            ),
            request_options=request_options,
        )


class AsyncRawSettingsClient:
    """
    Async raw-response client for AsyncSettingsClient.
    """

    def __init__(self, client: AsyncSettingsClient):
        self._client = client
        self._client_wrapper = client._client_wrapper

    async def get(
        self, *, request_options: Optional[RequestOptions] = None
    ) -> HttpResponse[GetConvAiDashboardSettingsResponseModel]:
        data = await AsyncSettingsClient.get(
            self._client, request_options=request_options
        )
        return HttpResponse(data=data, response=self._client._last_response)

    async def update(
        self,
        *,
        charts: Optional[
            List[PatchConvAiDashboardSettingsRequestChartsItem]
        ] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[GetConvAiDashboardSettingsResponseModel]:
        data = await AsyncSettingsClient.update(
            self._client,
            **dict[str, Any](
                {k: v for k, v in {"charts": charts}.items() if v is not SENTINEL}
            ),
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)
