from typing import Any, Optional, cast as _typing_cast, List, Union
from ...services.utils.validator import Validator
from ...services.utils.base_service import BaseService
from ...types.utils.sentinel import SENTINEL
from ...types.utils.cast_models import cast_models
from ...types.utils.base_model import construct_lenient
from ...types.utils.base_model import build_request_model
from ...types import (
    HttpValidationError,
    PaginatedResultTicketRequesterResponse,
    SyncSlackRequestersRequest,
    SyncSlackRequestersResponse,
)
from ...net.transport.serializer import Serializer
from ...net.transport.http_response import HttpResponse
from ...net.sdk_config import should_validate_response
from ...net.sdk_config import SdkConfig
from ...net.environment.environment import ElevenLabsEnvironment
from ...core.request_options import RequestOptions
from ...services.async_.utils.to_async import to_async
from typing import Awaitable


class RequestersClient(BaseService):
    """
    Fern-style resource client for RequestersClient.
    Exposes this resource's endpoints and, when the resource has sub-resources, lazy
    accessors to its child clients (`client.<parent>.<child>.method(...)`).
    Inherits authentication, base-url and request handling from BaseService.
    """

    def __init__(self, *args, **kwargs):
        """Initialize the resource client, its child clients and method-level configs."""
        super().__init__(*args, **kwargs)
        self._raw_client = self.with_raw_response
        self._list_config: SdkConfig = {}
        self._sync_slack_config: SdkConfig = {}

    def set_list_config(self, config: SdkConfig):
        """
        Sets method-level configuration for list.

        :param SdkConfig config: Configuration dictionary to override service-level defaults.
        :return: The service instance for method chaining.
        """
        self._list_config = config
        return self

    def set_sync_slack_config(self, config: SdkConfig):
        """
        Sets method-level configuration for sync_slack.

        :param SdkConfig config: Configuration dictionary to override service-level defaults.
        :return: The service instance for method chaining.
        """
        self._sync_slack_config = config
        return self

    @property
    def with_raw_response(self) -> "RawRequestersClient":
        """
        Returns a raw-response client whose methods mirror this resource but return
        ``HttpResponse[T]`` (parsed body plus the raw status code and headers) instead of
        the bare deserialized body.
        """
        return RawRequestersClient(self)

    @cast_models
    def list(
        self,
        *,
        ids: Union[List[str], None] = SENTINEL,
        page_size: Union[int, None] = SENTINEL,
        cursor: Union[str, None] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> PaginatedResultTicketRequesterResponse:
        """
        List active Agents Users for the workspace as support requesters. Requires support read permission.

        Parameters
        ----------
        ids : typing.Optional[typing.Sequence[str]]
            Only return requesters with these IDs.

        page_size : typing.Optional[int]
            Number of requesters to return.

        cursor : typing.Optional[str]
            Used for fetching next page. Cursor is returned in the response.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PaginatedResultTicketRequesterResponse
            Successful Response

        Examples
        --------
        from elevenlabs import ElevenLabs
        from elevenlabs.environment import ElevenLabsEnvironment

        client = ElevenLabs(
            environment=ElevenLabsEnvironment.PRODUCTION,
        )
        client.customer_support.requesters.list(
            ids=[
                "ids"
            ],
            page_size=100,
            cursor="cursor",
        )
        """

        Validator(str).is_array().is_optional().is_nullable().validate(ids, "ids")
        Validator(int).is_optional().is_nullable().validate(page_size, "page_size")
        Validator(str).is_optional().is_nullable().validate(cursor, "cursor")

        resolved_config = self._get_resolved_config(self._list_config, request_options)

        serialized_request = (
            Serializer(
                f"{self._resolve_base_url(resolved_config) or ElevenLabsEnvironment.DEFAULT.url}/v1/support/requesters",
                [],
                resolved_config,
            )
            .add_header("xi-api-key", self._global_headers.get("xi-api-key"))
            .add_query("ids", ids)
            .add_query("page_size", page_size)
            .add_query("cursor", cursor)
            .serialize()
            .set_method("GET")
        )

        response, status, _ = self.send_request(serialized_request)
        return _typing_cast(
            PaginatedResultTicketRequesterResponse,
            (
                None
                if response in (b"", "")
                else (
                    PaginatedResultTicketRequesterResponse.model_validate(response)
                    if should_validate_response(resolved_config)
                    else construct_lenient(
                        PaginatedResultTicketRequesterResponse, response
                    )
                )
            ),
        )

    @cast_models
    def sync_slack(
        self,
        *,
        integration_connection_id: str,
        request_options: Optional[RequestOptions] = None,
    ) -> SyncSlackRequestersResponse:
        """
        Import the members of a connected Slack workspace as support requesters. Requires support write permission.

        Parameters
        ----------
        integration_connection_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SyncSlackRequestersResponse
            Successful Response

        Examples
        --------
        from elevenlabs import ElevenLabs
        from elevenlabs.environment import ElevenLabsEnvironment

        client = ElevenLabs(
            environment=ElevenLabsEnvironment.PRODUCTION,
        )
        client.customer_support.requesters.sync_slack(
            integration_connection_id="integration_connection_id",
        )
        """

        resolved_config = self._get_resolved_config(
            self._sync_slack_config, request_options
        )

        request_body = build_request_model(
            SyncSlackRequestersRequest,
            integration_connection_id=integration_connection_id,
        )
        Validator(SyncSlackRequestersRequest).validate(request_body, "request_body")
        serialized_request = (
            Serializer(
                f"{self._resolve_base_url(resolved_config) or ElevenLabsEnvironment.DEFAULT.url}/v1/support/requesters/sync/slack",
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
            SyncSlackRequestersResponse,
            (
                None
                if response in (b"", "")
                else (
                    SyncSlackRequestersResponse.model_validate(response)
                    if should_validate_response(resolved_config)
                    else construct_lenient(SyncSlackRequestersResponse, response)
                )
            ),
        )


class RawRequestersClient:
    """
    Raw-response client for RequestersClient.

    Each method delegates to the matching :class:`RequestersClient` method and wraps the result in
    an ``HttpResponse[T]`` so callers can read ``.data`` alongside ``.status_code`` and
    ``.headers``.
    """

    def __init__(self, client: RequestersClient):
        self._client = client
        self._client_wrapper = client._client_wrapper

    def list(
        self,
        *,
        ids: Union[List[str], None] = SENTINEL,
        page_size: Union[int, None] = SENTINEL,
        cursor: Union[str, None] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[PaginatedResultTicketRequesterResponse]:
        data = RequestersClient.list(
            self._client,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "ids": ids,
                        "page_size": page_size,
                        "cursor": cursor,
                    }.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)

    def sync_slack(
        self,
        *,
        integration_connection_id: str,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[SyncSlackRequestersResponse]:
        data = RequestersClient.sync_slack(
            self._client,
            integration_connection_id=integration_connection_id,
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)


class AsyncRequestersClient(RequestersClient):
    """
    Async wrapper for RequestersClient. Mirrors the sync client's endpoints (awaitable) and, for a
    resource with sub-resources, its lazy child accessors (returning the async child clients).
    """

    @property
    def with_raw_response(self) -> "AsyncRawRequestersClient":  # type: ignore[override]
        """
        Returns an async raw-response client whose methods mirror this resource but return
        ``HttpResponse[T]`` (parsed body plus the raw status code and headers).
        """
        return AsyncRawRequestersClient(self)

    def list(  # type: ignore[override]
        self,
        *,
        ids: Union[List[str], None] = SENTINEL,
        page_size: Union[int, None] = SENTINEL,
        cursor: Union[str, None] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> Awaitable[PaginatedResultTicketRequesterResponse]:
        """
        List active Agents Users for the workspace as support requesters. Requires support read permission.

        Parameters
        ----------
        ids : typing.Optional[typing.Sequence[str]]
            Only return requesters with these IDs.

        page_size : typing.Optional[int]
            Number of requesters to return.

        cursor : typing.Optional[str]
            Used for fetching next page. Cursor is returned in the response.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PaginatedResultTicketRequesterResponse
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
            await client.customer_support.requesters.list(
                ids=[
                    "ids"
                ],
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
                        "ids": ids,
                        "page_size": page_size,
                        "cursor": cursor,
                    }.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )

    def sync_slack(  # type: ignore[override]
        self,
        *,
        integration_connection_id: str,
        request_options: Optional[RequestOptions] = None,
    ) -> Awaitable[SyncSlackRequestersResponse]:
        """
        Import the members of a connected Slack workspace as support requesters. Requires support write permission.

        Parameters
        ----------
        integration_connection_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SyncSlackRequestersResponse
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
            await client.customer_support.requesters.sync_slack(
                integration_connection_id="integration_connection_id",
            )


        asyncio.run(main())
        """
        return to_async(super().sync_slack)(
            integration_connection_id=integration_connection_id,
            request_options=request_options,
        )


class AsyncRawRequestersClient:
    """
    Async raw-response client for AsyncRequestersClient.
    """

    def __init__(self, client: AsyncRequestersClient):
        self._client = client
        self._client_wrapper = client._client_wrapper

    async def list(
        self,
        *,
        ids: Union[List[str], None] = SENTINEL,
        page_size: Union[int, None] = SENTINEL,
        cursor: Union[str, None] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[PaginatedResultTicketRequesterResponse]:
        data = await AsyncRequestersClient.list(
            self._client,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "ids": ids,
                        "page_size": page_size,
                        "cursor": cursor,
                    }.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)

    async def sync_slack(
        self,
        *,
        integration_connection_id: str,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[SyncSlackRequestersResponse]:
        data = await AsyncRequestersClient.sync_slack(
            self._client,
            integration_connection_id=integration_connection_id,
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)
