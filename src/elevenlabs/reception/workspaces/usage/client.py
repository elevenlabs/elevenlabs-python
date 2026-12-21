from typing import Any, Optional, cast as _typing_cast, Union
from ....services.utils.validator import Validator
from ....services.utils.base_service import BaseService
from ....types.utils.sentinel import SENTINEL
from ....types.utils.cast_models import cast_models
from ....types.utils.base_model import construct_lenient
from ....types import (
    HttpValidationError,
    ResellerWorkspacesUsageResponse,
    ResellerWorkspaceUsage,
)
from ....net.transport.serializer import Serializer
from ....net.transport.http_response import HttpResponse
from ....net.sdk_config import should_validate_response
from ....net.sdk_config import SdkConfig
from ....net.environment.environment import ElevenLabsEnvironment
from ....core.request_options import RequestOptions
from ....services.async_.utils.to_async import to_async
from typing import Awaitable


class UsageClient(BaseService):
    """
    Fern-style resource client for UsageClient.
    Exposes this resource's endpoints and, when the resource has sub-resources, lazy
    accessors to its child clients (`client.<parent>.<child>.method(...)`).
    Inherits authentication, base-url and request handling from BaseService.
    """

    def __init__(self, *args, **kwargs):
        """Initialize the resource client, its child clients and method-level configs."""
        super().__init__(*args, **kwargs)
        self._raw_client = self.with_raw_response
        self._list_config: SdkConfig = {}
        self._get_config: SdkConfig = {}

    def set_list_config(self, config: SdkConfig):
        """
        Sets method-level configuration for list.

        :param SdkConfig config: Configuration dictionary to override service-level defaults.
        :return: The service instance for method chaining.
        """
        self._list_config = config
        return self

    def set_get_config(self, config: SdkConfig):
        """
        Sets method-level configuration for get.

        :param SdkConfig config: Configuration dictionary to override service-level defaults.
        :return: The service instance for method chaining.
        """
        self._get_config = config
        return self

    @property
    def with_raw_response(self) -> "RawUsageClient":
        """
        Returns a raw-response client whose methods mirror this resource but return
        ``HttpResponse[T]`` (parsed body plus the raw status code and headers) instead of
        the bare deserialized body.
        """
        return RawUsageClient(self)

    @cast_models
    def list(
        self,
        *,
        start_unix: int,
        end_unix: int,
        cursor: Union[str, None] = SENTINEL,
        page_size: Union[int, None] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> ResellerWorkspacesUsageResponse:
        """
        Usage per channel over the window for each workspace attributed to the caller's reseller, with cursor-based pagination; a workspace with no usage has empty totals. On an enterprise contract usage counts by when it was recorded, the same windows ElevenLabs bills from; otherwise by when the conversation started

        Parameters
        ----------
        start_unix : int
            Start of the usage window, inclusive

        end_unix : int
            End of the usage window, exclusive

        cursor : typing.Optional[str]
            Pagination cursor from previous response

        page_size : typing.Optional[int]
            Number of workspaces per page

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ResellerWorkspacesUsageResponse
            Successful Response

        Examples
        --------
        from elevenlabs import ElevenLabs
        from elevenlabs.environment import ElevenLabsEnvironment

        client = ElevenLabs(
            environment=ElevenLabsEnvironment.PRODUCTION,
        )
        client.reception.workspaces.usage.list(
            start_unix=2,
            end_unix=3,
            cursor="cursor",
            page_size=50,
        )
        """

        Validator(int).validate(start_unix, "start_unix")
        Validator(int).validate(end_unix, "end_unix")
        Validator(str).is_optional().is_nullable().validate(cursor, "cursor")
        Validator(int).is_optional().is_nullable().validate(page_size, "page_size")

        resolved_config = self._get_resolved_config(self._list_config, request_options)

        serialized_request = (
            Serializer(
                f"{self._resolve_base_url(resolved_config) or ElevenLabsEnvironment.DEFAULT.url}/v1/reception/reseller/workspaces/usage",
                [],
                resolved_config,
            )
            .add_header("xi-api-key", self._global_headers.get("xi-api-key"))
            .add_query("start_unix", start_unix)
            .add_query("end_unix", end_unix)
            .add_query("cursor", cursor)
            .add_query("page_size", page_size)
            .serialize()
            .set_method("GET")
        )

        response, status, _ = self.send_request(serialized_request)
        return _typing_cast(
            ResellerWorkspacesUsageResponse,
            (
                None
                if response in (b"", "")
                else (
                    ResellerWorkspacesUsageResponse.model_validate(response)
                    if should_validate_response(resolved_config)
                    else construct_lenient(ResellerWorkspacesUsageResponse, response)
                )
            ),
        )

    @cast_models
    def get(
        self,
        workspace_id: str,
        *,
        start_unix: int,
        end_unix: int,
        request_options: Optional[RequestOptions] = None,
    ) -> ResellerWorkspaceUsage:
        """
        Usage per channel for one workspace over the window

        Parameters
        ----------
        workspace_id : str
            ID of the customer workspace. Returned when you provision one; list them with `GET /v1/reception/reseller/workspaces`.

        start_unix : int
            Start of the usage window, inclusive

        end_unix : int
            End of the usage window, exclusive

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ResellerWorkspaceUsage
            Successful Response

        Examples
        --------
        from elevenlabs import ElevenLabs
        from elevenlabs.environment import ElevenLabsEnvironment

        client = ElevenLabs(
            environment=ElevenLabsEnvironment.PRODUCTION,
        )
        client.reception.workspaces.usage.get(
            workspace_id="3f2c9a7e1b4d4c8e9a6f0b2d5e7c1a93",
            start_unix=3,
            end_unix=9,
        )
        """

        Validator(str).validate(workspace_id, "workspace_id")
        Validator(int).validate(start_unix, "start_unix")
        Validator(int).validate(end_unix, "end_unix")

        resolved_config = self._get_resolved_config(self._get_config, request_options)

        serialized_request = (
            Serializer(
                f"{self._resolve_base_url(resolved_config) or ElevenLabsEnvironment.DEFAULT.url}/v1/reception/reseller/workspaces/{{workspace_id}}/usage",
                [],
                resolved_config,
            )
            .add_header("xi-api-key", self._global_headers.get("xi-api-key"))
            .add_path("workspace_id", workspace_id)
            .add_query("start_unix", start_unix)
            .add_query("end_unix", end_unix)
            .serialize()
            .set_method("GET")
        )

        response, status, _ = self.send_request(serialized_request)
        return _typing_cast(
            ResellerWorkspaceUsage,
            (
                None
                if response in (b"", "")
                else (
                    ResellerWorkspaceUsage.model_validate(response)
                    if should_validate_response(resolved_config)
                    else construct_lenient(ResellerWorkspaceUsage, response)
                )
            ),
        )


class RawUsageClient:
    """
    Raw-response client for UsageClient.

    Each method delegates to the matching :class:`UsageClient` method and wraps the result in
    an ``HttpResponse[T]`` so callers can read ``.data`` alongside ``.status_code`` and
    ``.headers``.
    """

    def __init__(self, client: UsageClient):
        self._client = client
        self._client_wrapper = client._client_wrapper

    def list(
        self,
        *,
        start_unix: int,
        end_unix: int,
        cursor: Union[str, None] = SENTINEL,
        page_size: Union[int, None] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[ResellerWorkspacesUsageResponse]:
        data = UsageClient.list(
            self._client,
            start_unix=start_unix,
            end_unix=end_unix,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {"cursor": cursor, "page_size": page_size}.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)

    def get(
        self,
        workspace_id: str,
        *,
        start_unix: int,
        end_unix: int,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[ResellerWorkspaceUsage]:
        data = UsageClient.get(
            self._client,
            workspace_id,
            start_unix=start_unix,
            end_unix=end_unix,
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)


class AsyncUsageClient(UsageClient):
    """
    Async wrapper for UsageClient. Mirrors the sync client's endpoints (awaitable) and, for a
    resource with sub-resources, its lazy child accessors (returning the async child clients).
    """

    @property
    def with_raw_response(self) -> "AsyncRawUsageClient":  # type: ignore[override]
        """
        Returns an async raw-response client whose methods mirror this resource but return
        ``HttpResponse[T]`` (parsed body plus the raw status code and headers).
        """
        return AsyncRawUsageClient(self)

    def list(  # type: ignore[override]
        self,
        *,
        start_unix: int,
        end_unix: int,
        cursor: Union[str, None] = SENTINEL,
        page_size: Union[int, None] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> Awaitable[ResellerWorkspacesUsageResponse]:
        """
        Usage per channel over the window for each workspace attributed to the caller's reseller, with cursor-based pagination; a workspace with no usage has empty totals. On an enterprise contract usage counts by when it was recorded, the same windows ElevenLabs bills from; otherwise by when the conversation started

        Parameters
        ----------
        start_unix : int
            Start of the usage window, inclusive

        end_unix : int
            End of the usage window, exclusive

        cursor : typing.Optional[str]
            Pagination cursor from previous response

        page_size : typing.Optional[int]
            Number of workspaces per page

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ResellerWorkspacesUsageResponse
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
            await client.reception.workspaces.usage.list(
                start_unix=2,
                end_unix=3,
                cursor="cursor",
                page_size=50,
            )


        asyncio.run(main())
        """
        return to_async(super().list)(
            start_unix=start_unix,
            end_unix=end_unix,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {"cursor": cursor, "page_size": page_size}.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )

    def get(  # type: ignore[override]
        self,
        workspace_id: str,
        *,
        start_unix: int,
        end_unix: int,
        request_options: Optional[RequestOptions] = None,
    ) -> Awaitable[ResellerWorkspaceUsage]:
        """
        Usage per channel for one workspace over the window

        Parameters
        ----------
        workspace_id : str
            ID of the customer workspace. Returned when you provision one; list them with `GET /v1/reception/reseller/workspaces`.

        start_unix : int
            Start of the usage window, inclusive

        end_unix : int
            End of the usage window, exclusive

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ResellerWorkspaceUsage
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
            await client.reception.workspaces.usage.get(
                workspace_id="3f2c9a7e1b4d4c8e9a6f0b2d5e7c1a93",
                start_unix=3,
                end_unix=9,
            )


        asyncio.run(main())
        """
        return to_async(super().get)(
            workspace_id,
            start_unix=start_unix,
            end_unix=end_unix,
            request_options=request_options,
        )


class AsyncRawUsageClient:
    """
    Async raw-response client for AsyncUsageClient.
    """

    def __init__(self, client: AsyncUsageClient):
        self._client = client
        self._client_wrapper = client._client_wrapper

    async def list(
        self,
        *,
        start_unix: int,
        end_unix: int,
        cursor: Union[str, None] = SENTINEL,
        page_size: Union[int, None] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[ResellerWorkspacesUsageResponse]:
        data = await AsyncUsageClient.list(
            self._client,
            start_unix=start_unix,
            end_unix=end_unix,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {"cursor": cursor, "page_size": page_size}.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)

    async def get(
        self,
        workspace_id: str,
        *,
        start_unix: int,
        end_unix: int,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[ResellerWorkspaceUsage]:
        data = await AsyncUsageClient.get(
            self._client,
            workspace_id,
            start_unix=start_unix,
            end_unix=end_unix,
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)
