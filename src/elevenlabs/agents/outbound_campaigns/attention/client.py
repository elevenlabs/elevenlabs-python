from typing import Any, Optional, cast as _typing_cast, Union
from ....services.utils.validator import Validator
from ....services.utils.base_service import BaseService
from ....types.utils.sentinel import SENTINEL
from ....types.utils.cast_models import cast_models
from ....types.utils.base_model import construct_lenient
from ....types.utils.base_model import build_request_model
from ....types import (
    AttentionPageResponse,
    AttentionResolutionRequest,
    AttentionView,
    HttpValidationError,
)
from ....net.transport.serializer import Serializer
from ....net.transport.http_response import HttpResponse
from ....net.sdk_config import should_validate_response
from ....net.sdk_config import SdkConfig
from ....net.environment.environment import ElevenLabsEnvironment
from ....core.request_options import RequestOptions
from ....services.async_.utils.to_async import to_async
from typing import Awaitable


class AttentionClient(BaseService):
    """
    Fern-style resource client for AttentionClient.
    Exposes this resource's endpoints and, when the resource has sub-resources, lazy
    accessors to its child clients (`client.<parent>.<child>.method(...)`).
    Inherits authentication, base-url and request handling from BaseService.
    """

    def __init__(self, *args, **kwargs):
        """Initialize the resource client, its child clients and method-level configs."""
        super().__init__(*args, **kwargs)
        self._raw_client = self.with_raw_response
        self._list_config: SdkConfig = {}
        self._retry_config: SdkConfig = {}
        self._resolve_config: SdkConfig = {}

    def set_list_config(self, config: SdkConfig):
        """
        Sets method-level configuration for list.

        :param SdkConfig config: Configuration dictionary to override service-level defaults.
        :return: The service instance for method chaining.
        """
        self._list_config = config
        return self

    def set_retry_config(self, config: SdkConfig):
        """
        Sets method-level configuration for retry.

        :param SdkConfig config: Configuration dictionary to override service-level defaults.
        :return: The service instance for method chaining.
        """
        self._retry_config = config
        return self

    def set_resolve_config(self, config: SdkConfig):
        """
        Sets method-level configuration for resolve.

        :param SdkConfig config: Configuration dictionary to override service-level defaults.
        :return: The service instance for method chaining.
        """
        self._resolve_config = config
        return self

    @property
    def with_raw_response(self) -> "RawAttentionClient":
        """
        Returns a raw-response client whose methods mirror this resource but return
        ``HttpResponse[T]`` (parsed body plus the raw status code and headers) instead of
        the bare deserialized body.
        """
        return RawAttentionClient(self)

    @cast_models
    def list(
        self,
        *,
        campaign_id: Union[str, None] = SENTINEL,
        include_resolved: Union[bool, None] = SENTINEL,
        page_size: Union[int, None] = SENTINEL,
        cursor: Union[str, None] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> AttentionPageResponse:
        """
        List problems in the workspace's outbound campaigns that need you to act, such as an agent or phone number that can no longer be used, newest first. A campaign with an open item holds back the calls it affects.

        Parameters
        ----------
        campaign_id : typing.Optional[str]
            Only this campaign's items.

        include_resolved : typing.Optional[bool]
            Include items that are already resolved.

        page_size : typing.Optional[int]
            How many items to return at most.

        cursor : typing.Optional[str]
            Used for fetching next page. Cursor is returned in the response.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AttentionPageResponse
            Successful Response

        Examples
        --------
        from elevenlabs import ElevenLabs
        from elevenlabs.environment import ElevenLabsEnvironment

        client = ElevenLabs(
            environment=ElevenLabsEnvironment.PRODUCTION,
        )
        client.agents.outbound_campaigns.attention.list(
            campaign_id="campaign_id",
            include_resolved=False,
            page_size=100,
            cursor="cursor",
        )
        """

        Validator(str).is_optional().is_nullable().validate(campaign_id, "campaign_id")
        Validator(bool).is_optional().is_nullable().validate(
            include_resolved, "include_resolved"
        )
        Validator(int).is_optional().is_nullable().validate(page_size, "page_size")
        Validator(str).is_optional().is_nullable().validate(cursor, "cursor")

        resolved_config = self._get_resolved_config(self._list_config, request_options)

        serialized_request = (
            Serializer(
                f"{self._resolve_base_url(resolved_config) or ElevenLabsEnvironment.DEFAULT.url}/v1/convai/outbound-campaigns/attention",
                [],
                resolved_config,
            )
            .add_header("xi-api-key", self._global_headers.get("xi-api-key"))
            .add_query("campaign_id", campaign_id)
            .add_query("include_resolved", include_resolved)
            .add_query("page_size", page_size)
            .add_query("cursor", cursor)
            .serialize()
            .set_method("GET")
        )

        response, status, _ = self.send_request(serialized_request)
        return _typing_cast(
            AttentionPageResponse,
            (
                None
                if response in (b"", "")
                else (
                    AttentionPageResponse.model_validate(response)
                    if should_validate_response(resolved_config)
                    else construct_lenient(AttentionPageResponse, response)
                )
            ),
        )

    @cast_models
    def retry(
        self, attention_id: str, *, request_options: Optional[RequestOptions] = None
    ) -> AttentionView:
        """
        Place the calls a retryable attention item holds back, once its cause is fixed. Resumes the campaign.

        Parameters
        ----------
        attention_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AttentionView
            Successful Response

        Examples
        --------
        from elevenlabs import ElevenLabs
        from elevenlabs.environment import ElevenLabsEnvironment

        client = ElevenLabs(
            environment=ElevenLabsEnvironment.PRODUCTION,
        )
        client.agents.outbound_campaigns.attention.retry(
            attention_id="attention_id",
        )
        """

        Validator(str).validate(attention_id, "attention_id")

        resolved_config = self._get_resolved_config(self._retry_config, request_options)

        serialized_request = (
            Serializer(
                f"{self._resolve_base_url(resolved_config) or ElevenLabsEnvironment.DEFAULT.url}/v1/convai/outbound-campaigns/attention/{{attention_id}}/retry",
                [],
                resolved_config,
            )
            .add_header("xi-api-key", self._global_headers.get("xi-api-key"))
            .add_path("attention_id", attention_id)
            .serialize()
            .set_method("POST")
        )

        response, status, _ = self.send_request(serialized_request)
        return _typing_cast(
            AttentionView,
            (
                None
                if response in (b"", "")
                else (
                    AttentionView.model_validate(response)
                    if should_validate_response(resolved_config)
                    else construct_lenient(AttentionView, response)
                )
            ),
        )

    @cast_models
    def resolve(
        self,
        attention_id: str,
        *,
        resolution: str,
        request_options: Optional[RequestOptions] = None,
    ) -> AttentionView:
        """
        Close an attention item that can't be retried, recording how it was handled.

        Parameters
        ----------
        attention_id : str

        resolution : str
            How the item was handled.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AttentionView
            Successful Response

        Examples
        --------
        from elevenlabs import ElevenLabs
        from elevenlabs.environment import ElevenLabsEnvironment

        client = ElevenLabs(
            environment=ElevenLabsEnvironment.PRODUCTION,
        )
        client.agents.outbound_campaigns.attention.resolve(
            attention_id="attention_id",
            resolution="resolution",
        )
        """

        Validator(str).validate(attention_id, "attention_id")

        resolved_config = self._get_resolved_config(
            self._resolve_config, request_options
        )

        request_body = build_request_model(
            AttentionResolutionRequest, resolution=resolution
        )
        Validator(AttentionResolutionRequest).validate(request_body, "request_body")
        serialized_request = (
            Serializer(
                f"{self._resolve_base_url(resolved_config) or ElevenLabsEnvironment.DEFAULT.url}/v1/convai/outbound-campaigns/attention/{{attention_id}}/resolve",
                [],
                resolved_config,
            )
            .add_header("xi-api-key", self._global_headers.get("xi-api-key"))
            .add_path("attention_id", attention_id)
            .serialize()
            .set_method("POST")
            .set_body(request_body)
        )

        response, status, _ = self.send_request(serialized_request)
        return _typing_cast(
            AttentionView,
            (
                None
                if response in (b"", "")
                else (
                    AttentionView.model_validate(response)
                    if should_validate_response(resolved_config)
                    else construct_lenient(AttentionView, response)
                )
            ),
        )


class RawAttentionClient:
    """
    Raw-response client for AttentionClient.

    Each method delegates to the matching :class:`AttentionClient` method and wraps the result in
    an ``HttpResponse[T]`` so callers can read ``.data`` alongside ``.status_code`` and
    ``.headers``.
    """

    def __init__(self, client: AttentionClient):
        self._client = client
        self._client_wrapper = client._client_wrapper

    def list(
        self,
        *,
        campaign_id: Union[str, None] = SENTINEL,
        include_resolved: Union[bool, None] = SENTINEL,
        page_size: Union[int, None] = SENTINEL,
        cursor: Union[str, None] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[AttentionPageResponse]:
        data = AttentionClient.list(
            self._client,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "campaign_id": campaign_id,
                        "include_resolved": include_resolved,
                        "page_size": page_size,
                        "cursor": cursor,
                    }.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)

    def retry(
        self, attention_id: str, *, request_options: Optional[RequestOptions] = None
    ) -> HttpResponse[AttentionView]:
        data = AttentionClient.retry(
            self._client, attention_id, request_options=request_options
        )
        return HttpResponse(data=data, response=self._client._last_response)

    def resolve(
        self,
        attention_id: str,
        *,
        resolution: str,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[AttentionView]:
        data = AttentionClient.resolve(
            self._client,
            attention_id,
            resolution=resolution,
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)


class AsyncAttentionClient(AttentionClient):
    """
    Async wrapper for AttentionClient. Mirrors the sync client's endpoints (awaitable) and, for a
    resource with sub-resources, its lazy child accessors (returning the async child clients).
    """

    @property
    def with_raw_response(self) -> "AsyncRawAttentionClient":  # type: ignore[override]
        """
        Returns an async raw-response client whose methods mirror this resource but return
        ``HttpResponse[T]`` (parsed body plus the raw status code and headers).
        """
        return AsyncRawAttentionClient(self)

    def list(  # type: ignore[override]
        self,
        *,
        campaign_id: Union[str, None] = SENTINEL,
        include_resolved: Union[bool, None] = SENTINEL,
        page_size: Union[int, None] = SENTINEL,
        cursor: Union[str, None] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> Awaitable[AttentionPageResponse]:
        """
        List problems in the workspace's outbound campaigns that need you to act, such as an agent or phone number that can no longer be used, newest first. A campaign with an open item holds back the calls it affects.

        Parameters
        ----------
        campaign_id : typing.Optional[str]
            Only this campaign's items.

        include_resolved : typing.Optional[bool]
            Include items that are already resolved.

        page_size : typing.Optional[int]
            How many items to return at most.

        cursor : typing.Optional[str]
            Used for fetching next page. Cursor is returned in the response.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AttentionPageResponse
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
            await client.agents.outbound_campaigns.attention.list(
                campaign_id="campaign_id",
                include_resolved=False,
                page_size=100,
                cursor="cursor",
            )


        asyncio.run(main())
        """
        return to_async(super().list)(
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "campaign_id": campaign_id,
                        "include_resolved": include_resolved,
                        "page_size": page_size,
                        "cursor": cursor,
                    }.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )

    def retry(  # type: ignore[override]
        self, attention_id: str, *, request_options: Optional[RequestOptions] = None
    ) -> Awaitable[AttentionView]:
        """
        Place the calls a retryable attention item holds back, once its cause is fixed. Resumes the campaign.

        Parameters
        ----------
        attention_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AttentionView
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
            await client.agents.outbound_campaigns.attention.retry(
                attention_id="attention_id",
            )


        asyncio.run(main())
        """
        return to_async(super().retry)(attention_id, request_options=request_options)

    def resolve(  # type: ignore[override]
        self,
        attention_id: str,
        *,
        resolution: str,
        request_options: Optional[RequestOptions] = None,
    ) -> Awaitable[AttentionView]:
        """
        Close an attention item that can't be retried, recording how it was handled.

        Parameters
        ----------
        attention_id : str

        resolution : str
            How the item was handled.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AttentionView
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
            await client.agents.outbound_campaigns.attention.resolve(
                attention_id="attention_id",
                resolution="resolution",
            )


        asyncio.run(main())
        """
        return to_async(super().resolve)(
            attention_id, resolution=resolution, request_options=request_options
        )


class AsyncRawAttentionClient:
    """
    Async raw-response client for AsyncAttentionClient.
    """

    def __init__(self, client: AsyncAttentionClient):
        self._client = client
        self._client_wrapper = client._client_wrapper

    async def list(
        self,
        *,
        campaign_id: Union[str, None] = SENTINEL,
        include_resolved: Union[bool, None] = SENTINEL,
        page_size: Union[int, None] = SENTINEL,
        cursor: Union[str, None] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[AttentionPageResponse]:
        data = await AsyncAttentionClient.list(
            self._client,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "campaign_id": campaign_id,
                        "include_resolved": include_resolved,
                        "page_size": page_size,
                        "cursor": cursor,
                    }.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)

    async def retry(
        self, attention_id: str, *, request_options: Optional[RequestOptions] = None
    ) -> HttpResponse[AttentionView]:
        data = await AsyncAttentionClient.retry(
            self._client, attention_id, request_options=request_options
        )
        return HttpResponse(data=data, response=self._client._last_response)

    async def resolve(
        self,
        attention_id: str,
        *,
        resolution: str,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[AttentionView]:
        data = await AsyncAttentionClient.resolve(
            self._client,
            attention_id,
            resolution=resolution,
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)
