from typing import Any, Optional, cast as _typing_cast, Generator, List, Union
from ....services.utils.validator import Validator
from ....services.utils.base_service import BaseService
from ....types.utils.sentinel import SENTINEL
from ....types.utils.cast_models import cast_models
from ....types.utils.base_model import construct_lenient
from ....types import (
    CallResult,
    CallStatus,
    CampaignCallsResponse,
    HttpValidationError,
    Stage,
)
from ....net.transport.serializer import Serializer
from ....net.transport.http_response import HttpResponse
from ....net.sdk_config import should_validate_response
from ....net.sdk_config import SdkConfig
from ....net.environment.environment import ElevenLabsEnvironment
from ....core.request_options import RequestOptions
from ....services.async_.utils.to_async import to_async
from typing import Awaitable, AsyncGenerator
import asyncio
import threading


class CallsClient(BaseService):
    """
    Fern-style resource client for CallsClient.
    Exposes this resource's endpoints and, when the resource has sub-resources, lazy
    accessors to its child clients (`client.<parent>.<child>.method(...)`).
    Inherits authentication, base-url and request handling from BaseService.
    """

    def __init__(self, *args, **kwargs):
        """Initialize the resource client, its child clients and method-level configs."""
        super().__init__(*args, **kwargs)
        self._raw_client = self.with_raw_response
        self._list_config: SdkConfig = {}
        self._export_config: SdkConfig = {}

    def set_list_config(self, config: SdkConfig):
        """
        Sets method-level configuration for list.

        :param SdkConfig config: Configuration dictionary to override service-level defaults.
        :return: The service instance for method chaining.
        """
        self._list_config = config
        return self

    def set_export_config(self, config: SdkConfig):
        """
        Sets method-level configuration for export.

        :param SdkConfig config: Configuration dictionary to override service-level defaults.
        :return: The service instance for method chaining.
        """
        self._export_config = config
        return self

    @property
    def with_raw_response(self) -> "RawCallsClient":
        """
        Returns a raw-response client whose methods mirror this resource but return
        ``HttpResponse[T]`` (parsed body plus the raw status code and headers) instead of
        the bare deserialized body.
        """
        return RawCallsClient(self)

    @cast_models
    def list(
        self,
        campaign_id: str,
        *,
        page_size: Union[int, None] = SENTINEL,
        lead_id: Union[str, None] = SENTINEL,
        status: Union[CallStatus, None] = SENTINEL,
        call_result: Union[List[CallResult], None] = SENTINEL,
        stage: Union[Stage, None] = SENTINEL,
        cursor: Union[str, None] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> CampaignCallsResponse:
        """
        List the calls of an outbound campaign, newest first: first contacts, retries, callbacks and redirects, whether queued, under way or done.

        Parameters
        ----------
        campaign_id : str

        page_size : typing.Optional[int]
            How many items to return at most.

        lead_id : typing.Optional[str]
            Only this lead's calls.

        status : typing.Optional[CallStatus]
            Only calls in this status.

        call_result : typing.Optional[typing.Sequence[CallResult]]
            Only calls that ended in one of these results.

        stage : typing.Optional[Stage]
            Only messages at this delivery stage. Message campaigns only.

        cursor : typing.Optional[str]
            Used for fetching next page. Cursor is returned in the response.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CampaignCallsResponse
            Successful Response

        Examples
        --------
        from elevenlabs import ElevenLabs
        from elevenlabs.environment import ElevenLabsEnvironment
        from elevenlabs.types import CallStatus, Stage

        client = ElevenLabs(
            environment=ElevenLabsEnvironment.PRODUCTION,
        )
        client.agents.outbound_campaigns.calls.list(
            campaign_id="campaign_id",
            page_size=100,
            lead_id="lead_id",
            status="queued",
            call_result=[
                "answered"
            ],
            stage="queued",
            cursor="cursor",
        )
        """

        Validator(str).validate(campaign_id, "campaign_id")
        Validator(int).is_optional().is_nullable().validate(page_size, "page_size")
        Validator(str).is_optional().is_nullable().validate(lead_id, "lead_id")
        Validator(CallStatus).is_optional().is_nullable().validate(status, "status")
        Validator(CallResult).is_array().is_optional().is_nullable().validate(
            call_result, "call_result"
        )
        Validator(Stage).is_optional().is_nullable().validate(stage, "stage")
        Validator(str).is_optional().is_nullable().validate(cursor, "cursor")

        resolved_config = self._get_resolved_config(self._list_config, request_options)

        serialized_request = (
            Serializer(
                f"{self._resolve_base_url(resolved_config) or ElevenLabsEnvironment.DEFAULT.url}/v1/convai/outbound-campaigns/campaigns/{{campaign_id}}/calls",
                [],
                resolved_config,
            )
            .add_header("xi-api-key", self._global_headers.get("xi-api-key"))
            .add_path("campaign_id", campaign_id)
            .add_query("page_size", page_size)
            .add_query("lead_id", lead_id)
            .add_query("status", status)
            .add_query("call_result", call_result)
            .add_query("stage", stage)
            .add_query("cursor", cursor)
            .serialize()
            .set_method("GET")
        )

        response, _response_status, _ = self.send_request(serialized_request)
        return _typing_cast(
            CampaignCallsResponse,
            (
                None
                if response in (b"", "")
                else (
                    CampaignCallsResponse.model_validate(response)
                    if should_validate_response(resolved_config)
                    else construct_lenient(CampaignCallsResponse, response)
                )
            ),
        )

    @cast_models
    def export(
        self,
        campaign_id: str,
        *,
        limit: Union[int, None] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> Generator[bytes, None, None]:
        """
        Download every call of a campaign, with its lead and conversation results, as CSV.

        Parameters
        ----------
        campaign_id : str

        limit : typing.Optional[int]
            Only export the first N calls; used to preview the columns. Omit to export every call.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Iterator[bytes]
            Campaign calls CSV.

        Examples
        --------
        from elevenlabs import ElevenLabs
        from elevenlabs.environment import ElevenLabsEnvironment

        client = ElevenLabs(
            environment=ElevenLabsEnvironment.PRODUCTION,
        )
        response = client.agents.outbound_campaigns.calls.export(
            campaign_id="campaign_id",
            limit=8,
        )
        for chunk in response:
            print(chunk)
        """

        Validator(str).validate(campaign_id, "campaign_id")
        Validator(int).is_optional().is_nullable().validate(limit, "limit")

        resolved_config = self._get_resolved_config(
            self._export_config, request_options
        )

        serialized_request = (
            Serializer(
                f"{self._resolve_base_url(resolved_config) or ElevenLabsEnvironment.DEFAULT.url}/v1/convai/outbound-campaigns/campaigns/{{campaign_id}}/export",
                [],
                resolved_config,
            )
            .add_header("xi-api-key", self._global_headers.get("xi-api-key"))
            .add_path("campaign_id", campaign_id)
            .add_query("limit", limit)
            .serialize()
            .set_method("GET")
            .set_binary_download()
        )

        for response, _, _ in self.stream_request(serialized_request):
            yield response


class RawCallsClient:
    """
    Raw-response client for CallsClient.

    Each method delegates to the matching :class:`CallsClient` method and wraps the result in
    an ``HttpResponse[T]`` so callers can read ``.data`` alongside ``.status_code`` and
    ``.headers``.
    """

    def __init__(self, client: CallsClient):
        self._client = client
        self._client_wrapper = client._client_wrapper

    def list(
        self,
        campaign_id: str,
        *,
        page_size: Union[int, None] = SENTINEL,
        lead_id: Union[str, None] = SENTINEL,
        status: Union[CallStatus, None] = SENTINEL,
        call_result: Union[List[CallResult], None] = SENTINEL,
        stage: Union[Stage, None] = SENTINEL,
        cursor: Union[str, None] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[CampaignCallsResponse]:
        data = CallsClient.list(
            self._client,
            campaign_id,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "page_size": page_size,
                        "lead_id": lead_id,
                        "status": status,
                        "call_result": call_result,
                        "stage": stage,
                        "cursor": cursor,
                    }.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)

    def export(
        self,
        campaign_id: str,
        *,
        limit: Union[int, None] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[Generator[bytes, None, None]]:
        _call_client = self._client._for_one_call()
        data = CallsClient.export(
            _call_client,
            campaign_id,
            **dict[str, Any](
                {k: v for k, v in {"limit": limit}.items() if v is not SENTINEL}
            ),
            request_options=request_options,
        )
        return HttpResponse(
            data=data, response_source=lambda: _call_client._last_response
        )


class AsyncCallsClient(CallsClient):
    """
    Async wrapper for CallsClient. Mirrors the sync client's endpoints (awaitable) and, for a
    resource with sub-resources, its lazy child accessors (returning the async child clients).
    """

    @property
    def with_raw_response(self) -> "AsyncRawCallsClient":  # type: ignore[override]
        """
        Returns an async raw-response client whose methods mirror this resource but return
        ``HttpResponse[T]`` (parsed body plus the raw status code and headers).
        """
        return AsyncRawCallsClient(self)

    def list(  # type: ignore[override]
        self,
        campaign_id: str,
        *,
        page_size: Union[int, None] = SENTINEL,
        lead_id: Union[str, None] = SENTINEL,
        status: Union[CallStatus, None] = SENTINEL,
        call_result: Union[List[CallResult], None] = SENTINEL,
        stage: Union[Stage, None] = SENTINEL,
        cursor: Union[str, None] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> Awaitable[CampaignCallsResponse]:
        """
        List the calls of an outbound campaign, newest first: first contacts, retries, callbacks and redirects, whether queued, under way or done.

        Parameters
        ----------
        campaign_id : str

        page_size : typing.Optional[int]
            How many items to return at most.

        lead_id : typing.Optional[str]
            Only this lead's calls.

        status : typing.Optional[CallStatus]
            Only calls in this status.

        call_result : typing.Optional[typing.Sequence[CallResult]]
            Only calls that ended in one of these results.

        stage : typing.Optional[Stage]
            Only messages at this delivery stage. Message campaigns only.

        cursor : typing.Optional[str]
            Used for fetching next page. Cursor is returned in the response.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CampaignCallsResponse
            Successful Response

        Examples
        --------
        import asyncio

        from elevenlabs import AsyncElevenLabs
        from elevenlabs.environment import ElevenLabsEnvironment
        from elevenlabs.types import CallStatus, Stage

        client = AsyncElevenLabs(
            environment=ElevenLabsEnvironment.PRODUCTION,
        )


        async def main() -> None:
            await client.agents.outbound_campaigns.calls.list(
                campaign_id="campaign_id",
                page_size=100,
                lead_id="lead_id",
                status="queued",
                call_result=[
                    "answered"
                ],
                stage="queued",
                cursor="cursor",
            )


        asyncio.run(main())
        """
        return to_async(super().list)(
            campaign_id,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "page_size": page_size,
                        "lead_id": lead_id,
                        "status": status,
                        "call_result": call_result,
                        "stage": stage,
                        "cursor": cursor,
                    }.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )

    def export(  # type: ignore[override]
        self,
        campaign_id: str,
        *,
        limit: Union[int, None] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> AsyncGenerator[bytes, None]:
        """
        Download every call of a campaign, with its lead and conversation results, as CSV.

        Parameters
        ----------
        campaign_id : str

        limit : typing.Optional[int]
            Only export the first N calls; used to preview the columns. Omit to export every call.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.AsyncIterator[bytes]
            Campaign calls CSV.

        Examples
        --------
        import asyncio

        from elevenlabs import AsyncElevenLabs
        from elevenlabs.environment import ElevenLabsEnvironment

        client = AsyncElevenLabs(
            environment=ElevenLabsEnvironment.PRODUCTION,
        )


        async def main() -> None:
            async for chunk in client.agents.outbound_campaigns.calls.export(
                campaign_id="campaign_id",
                limit=8,
            ):
                print(chunk)


        asyncio.run(main())
        """
        sync_generator = super().export(
            campaign_id,
            **dict[str, Any](
                {k: v for k, v in {"limit": limit}.items() if v is not SENTINEL}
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


class AsyncRawCallsClient:
    """
    Async raw-response client for AsyncCallsClient.
    """

    def __init__(self, client: AsyncCallsClient):
        self._client = client
        self._client_wrapper = client._client_wrapper

    async def list(
        self,
        campaign_id: str,
        *,
        page_size: Union[int, None] = SENTINEL,
        lead_id: Union[str, None] = SENTINEL,
        status: Union[CallStatus, None] = SENTINEL,
        call_result: Union[List[CallResult], None] = SENTINEL,
        stage: Union[Stage, None] = SENTINEL,
        cursor: Union[str, None] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[CampaignCallsResponse]:
        data = await AsyncCallsClient.list(
            self._client,
            campaign_id,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "page_size": page_size,
                        "lead_id": lead_id,
                        "status": status,
                        "call_result": call_result,
                        "stage": stage,
                        "cursor": cursor,
                    }.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)

    def export(
        self,
        campaign_id: str,
        *,
        limit: Union[int, None] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[AsyncGenerator[bytes, None]]:
        _call_client = self._client._for_one_call()
        data = AsyncCallsClient.export(
            _call_client,
            campaign_id,
            **dict[str, Any](
                {k: v for k, v in {"limit": limit}.items() if v is not SENTINEL}
            ),
            request_options=request_options,
        )
        return HttpResponse(
            data=data, response_source=lambda: _call_client._last_response
        )
