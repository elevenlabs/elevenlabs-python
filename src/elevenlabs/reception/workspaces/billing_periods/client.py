from typing import Any, Optional, cast as _typing_cast, Union
from ....services.utils.validator import Validator
from ....services.utils.base_service import BaseService
from ....types.utils.sentinel import SENTINEL
from ....types.utils.cast_models import cast_models
from ....types.utils.base_model import construct_lenient
from ....types import (
    HttpValidationError,
    ReceptionResellerWorkspaceBillingPeriods,
    ReceptionResellerWorkspacesBillingPeriodsResponse,
)
from ....net.transport.serializer import Serializer
from ....net.transport.http_response import HttpResponse
from ....net.sdk_config import should_validate_response
from ....net.sdk_config import SdkConfig
from ....net.environment.environment import ElevenLabsEnvironment
from ....core.request_options import RequestOptions
from ....services.async_.utils.to_async import to_async
from typing import Awaitable


class BillingPeriodsClient(BaseService):
    """
    Fern-style resource client for BillingPeriodsClient.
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
    def with_raw_response(self) -> "RawBillingPeriodsClient":
        """
        Returns a raw-response client whose methods mirror this resource but return
        ``HttpResponse[T]`` (parsed body plus the raw status code and headers) instead of
        the bare deserialized body.
        """
        return RawBillingPeriodsClient(self)

    @cast_models
    def list(
        self,
        *,
        periods: Union[int, None] = SENTINEL,
        ended_after_unix: Union[int, None] = SENTINEL,
        cursor: Union[str, None] = SENTINEL,
        page_size: Union[int, None] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> ReceptionResellerWorkspacesBillingPeriodsResponse:
        """
        Closed billing periods for each workspace attributed to the caller's reseller: the tier's allowance and what was used against it, as of the close. With cursor-based pagination over workspaces

        Parameters
        ----------
        periods : typing.Optional[int]
            The latest N closed periods per workspace. Give this or `ended_after_unix`

        ended_after_unix : typing.Optional[int]
            Closed periods that ended at or after this time, at most 366 days ago. Give this or `periods`

        cursor : typing.Optional[str]
            Pagination cursor from previous response

        page_size : typing.Optional[int]
            Number of workspaces per page

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ReceptionResellerWorkspacesBillingPeriodsResponse
            Successful Response

        Examples
        --------
        from elevenlabs import ElevenLabs
        from elevenlabs.environment import ElevenLabsEnvironment

        client = ElevenLabs(
            environment=ElevenLabsEnvironment.PRODUCTION,
        )
        client.reception.workspaces.billing_periods.list(
            periods=10,
            ended_after_unix=6,
            cursor="cursor",
            page_size=50,
        )
        """

        Validator(int).is_optional().is_nullable().validate(periods, "periods")
        Validator(int).is_optional().is_nullable().validate(
            ended_after_unix, "ended_after_unix"
        )
        Validator(str).is_optional().is_nullable().validate(cursor, "cursor")
        Validator(int).is_optional().is_nullable().validate(page_size, "page_size")

        resolved_config = self._get_resolved_config(self._list_config, request_options)

        serialized_request = (
            Serializer(
                f"{self._resolve_base_url(resolved_config) or ElevenLabsEnvironment.DEFAULT.url}/v1/reception/reseller/workspaces/billing-periods",
                [],
                resolved_config,
            )
            .add_header("xi-api-key", self._global_headers.get("xi-api-key"))
            .add_query("periods", periods)
            .add_query("ended_after_unix", ended_after_unix)
            .add_query("cursor", cursor)
            .add_query("page_size", page_size)
            .serialize()
            .set_method("GET")
        )

        response, status, _ = self.send_request(serialized_request)
        return _typing_cast(
            ReceptionResellerWorkspacesBillingPeriodsResponse,
            (
                None
                if response in (b"", "")
                else (
                    ReceptionResellerWorkspacesBillingPeriodsResponse.model_validate(
                        response
                    )
                    if should_validate_response(resolved_config)
                    else construct_lenient(
                        ReceptionResellerWorkspacesBillingPeriodsResponse, response
                    )
                )
            ),
        )

    @cast_models
    def get(
        self,
        workspace_id: str,
        *,
        periods: Union[int, None] = SENTINEL,
        ended_after_unix: Union[int, None] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> ReceptionResellerWorkspaceBillingPeriods:
        """
        Closed billing periods for one workspace

        Parameters
        ----------
        workspace_id : str
            ID of the customer workspace. Returned when you provision one; list them with `GET /v1/reception/reseller/workspaces`.

        periods : typing.Optional[int]
            The latest N closed periods per workspace. Give this or `ended_after_unix`

        ended_after_unix : typing.Optional[int]
            Closed periods that ended at or after this time, at most 366 days ago. Give this or `periods`

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ReceptionResellerWorkspaceBillingPeriods
            Successful Response

        Examples
        --------
        from elevenlabs import ElevenLabs
        from elevenlabs.environment import ElevenLabsEnvironment

        client = ElevenLabs(
            environment=ElevenLabsEnvironment.PRODUCTION,
        )
        client.reception.workspaces.billing_periods.get(
            workspace_id="3f2c9a7e1b4d4c8e9a6f0b2d5e7c1a93",
            periods=10,
            ended_after_unix=0,
        )
        """

        Validator(str).validate(workspace_id, "workspace_id")
        Validator(int).is_optional().is_nullable().validate(periods, "periods")
        Validator(int).is_optional().is_nullable().validate(
            ended_after_unix, "ended_after_unix"
        )

        resolved_config = self._get_resolved_config(self._get_config, request_options)

        serialized_request = (
            Serializer(
                f"{self._resolve_base_url(resolved_config) or ElevenLabsEnvironment.DEFAULT.url}/v1/reception/reseller/workspaces/{{workspace_id}}/billing-periods",
                [],
                resolved_config,
            )
            .add_header("xi-api-key", self._global_headers.get("xi-api-key"))
            .add_path("workspace_id", workspace_id)
            .add_query("periods", periods)
            .add_query("ended_after_unix", ended_after_unix)
            .serialize()
            .set_method("GET")
        )

        response, status, _ = self.send_request(serialized_request)
        return _typing_cast(
            ReceptionResellerWorkspaceBillingPeriods,
            (
                None
                if response in (b"", "")
                else (
                    ReceptionResellerWorkspaceBillingPeriods.model_validate(response)
                    if should_validate_response(resolved_config)
                    else construct_lenient(
                        ReceptionResellerWorkspaceBillingPeriods, response
                    )
                )
            ),
        )


class RawBillingPeriodsClient:
    """
    Raw-response client for BillingPeriodsClient.

    Each method delegates to the matching :class:`BillingPeriodsClient` method and wraps the result in
    an ``HttpResponse[T]`` so callers can read ``.data`` alongside ``.status_code`` and
    ``.headers``.
    """

    def __init__(self, client: BillingPeriodsClient):
        self._client = client
        self._client_wrapper = client._client_wrapper

    def list(
        self,
        *,
        periods: Union[int, None] = SENTINEL,
        ended_after_unix: Union[int, None] = SENTINEL,
        cursor: Union[str, None] = SENTINEL,
        page_size: Union[int, None] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[ReceptionResellerWorkspacesBillingPeriodsResponse]:
        data = BillingPeriodsClient.list(
            self._client,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "periods": periods,
                        "ended_after_unix": ended_after_unix,
                        "cursor": cursor,
                        "page_size": page_size,
                    }.items()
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
        periods: Union[int, None] = SENTINEL,
        ended_after_unix: Union[int, None] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[ReceptionResellerWorkspaceBillingPeriods]:
        data = BillingPeriodsClient.get(
            self._client,
            workspace_id,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "periods": periods,
                        "ended_after_unix": ended_after_unix,
                    }.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)


class AsyncBillingPeriodsClient(BillingPeriodsClient):
    """
    Async wrapper for BillingPeriodsClient. Mirrors the sync client's endpoints (awaitable) and, for a
    resource with sub-resources, its lazy child accessors (returning the async child clients).
    """

    @property
    def with_raw_response(self) -> "AsyncRawBillingPeriodsClient":  # type: ignore[override]
        """
        Returns an async raw-response client whose methods mirror this resource but return
        ``HttpResponse[T]`` (parsed body plus the raw status code and headers).
        """
        return AsyncRawBillingPeriodsClient(self)

    def list(  # type: ignore[override]
        self,
        *,
        periods: Union[int, None] = SENTINEL,
        ended_after_unix: Union[int, None] = SENTINEL,
        cursor: Union[str, None] = SENTINEL,
        page_size: Union[int, None] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> Awaitable[ReceptionResellerWorkspacesBillingPeriodsResponse]:
        """
        Closed billing periods for each workspace attributed to the caller's reseller: the tier's allowance and what was used against it, as of the close. With cursor-based pagination over workspaces

        Parameters
        ----------
        periods : typing.Optional[int]
            The latest N closed periods per workspace. Give this or `ended_after_unix`

        ended_after_unix : typing.Optional[int]
            Closed periods that ended at or after this time, at most 366 days ago. Give this or `periods`

        cursor : typing.Optional[str]
            Pagination cursor from previous response

        page_size : typing.Optional[int]
            Number of workspaces per page

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ReceptionResellerWorkspacesBillingPeriodsResponse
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
            await client.reception.workspaces.billing_periods.list(
                periods=10,
                ended_after_unix=6,
                cursor="cursor",
                page_size=50,
            )


        asyncio.run(main())
        """
        return to_async(super().list)(
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "periods": periods,
                        "ended_after_unix": ended_after_unix,
                        "cursor": cursor,
                        "page_size": page_size,
                    }.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )

    def get(  # type: ignore[override]
        self,
        workspace_id: str,
        *,
        periods: Union[int, None] = SENTINEL,
        ended_after_unix: Union[int, None] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> Awaitable[ReceptionResellerWorkspaceBillingPeriods]:
        """
        Closed billing periods for one workspace

        Parameters
        ----------
        workspace_id : str
            ID of the customer workspace. Returned when you provision one; list them with `GET /v1/reception/reseller/workspaces`.

        periods : typing.Optional[int]
            The latest N closed periods per workspace. Give this or `ended_after_unix`

        ended_after_unix : typing.Optional[int]
            Closed periods that ended at or after this time, at most 366 days ago. Give this or `periods`

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ReceptionResellerWorkspaceBillingPeriods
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
            await client.reception.workspaces.billing_periods.get(
                workspace_id="3f2c9a7e1b4d4c8e9a6f0b2d5e7c1a93",
                periods=10,
                ended_after_unix=0,
            )


        asyncio.run(main())
        """
        return to_async(super().get)(
            workspace_id,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "periods": periods,
                        "ended_after_unix": ended_after_unix,
                    }.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )


class AsyncRawBillingPeriodsClient:
    """
    Async raw-response client for AsyncBillingPeriodsClient.
    """

    def __init__(self, client: AsyncBillingPeriodsClient):
        self._client = client
        self._client_wrapper = client._client_wrapper

    async def list(
        self,
        *,
        periods: Union[int, None] = SENTINEL,
        ended_after_unix: Union[int, None] = SENTINEL,
        cursor: Union[str, None] = SENTINEL,
        page_size: Union[int, None] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[ReceptionResellerWorkspacesBillingPeriodsResponse]:
        data = await AsyncBillingPeriodsClient.list(
            self._client,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "periods": periods,
                        "ended_after_unix": ended_after_unix,
                        "cursor": cursor,
                        "page_size": page_size,
                    }.items()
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
        periods: Union[int, None] = SENTINEL,
        ended_after_unix: Union[int, None] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[ReceptionResellerWorkspaceBillingPeriods]:
        data = await AsyncBillingPeriodsClient.get(
            self._client,
            workspace_id,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "periods": periods,
                        "ended_after_unix": ended_after_unix,
                    }.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)
