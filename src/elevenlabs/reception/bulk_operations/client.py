from typing import Any, Optional, cast as _typing_cast, List, Union
from ...services.utils.validator import Validator
from ...services.utils.base_service import BaseService
from ...types.utils.sentinel import SENTINEL
from ...types.utils.cast_models import cast_models
from ...types.utils.base_model import construct_lenient
from ...types.utils.base_model import build_request_model
from ...types import (
    BulkOperationResponse,
    BulkOperationsResponse,
    CreateBulkOperationRequest,
    HttpValidationError,
)
from ...net.transport.serializer import Serializer
from ...net.transport.http_response import HttpResponse
from ...net.sdk_config import should_validate_response
from ...net.sdk_config import SdkConfig
from ...net.environment.environment import ElevenLabsEnvironment
from ...core.request_options import RequestOptions
from ...services.async_.utils.to_async import to_async
from typing import Awaitable


class BulkOperationsClient(BaseService):
    """
    Fern-style resource client for BulkOperationsClient.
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

    @property
    def with_raw_response(self) -> "RawBulkOperationsClient":
        """
        Returns a raw-response client whose methods mirror this resource but return
        ``HttpResponse[T]`` (parsed body plus the raw status code and headers) instead of
        the bare deserialized body.
        """
        return RawBulkOperationsClient(self)

    @cast_models
    def list(
        self,
        *,
        cursor: Union[str, None] = SENTINEL,
        page_size: Union[int, None] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> BulkOperationsResponse:
        """
        The reseller's bulk operations, newest first, without their rows.

        Parameters
        ----------
        cursor : typing.Optional[str]
            Pagination cursor from previous response

        page_size : typing.Optional[int]
            Number of bulk operations per page

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        BulkOperationsResponse
            Successful Response

        Examples
        --------
        from elevenlabs import ElevenLabs
        from elevenlabs.environment import ElevenLabsEnvironment

        client = ElevenLabs(
            environment=ElevenLabsEnvironment.PRODUCTION,
        )
        client.reception.bulk_operations.list(
            cursor="cursor",
            page_size=20,
        )
        """

        Validator(str).is_optional().is_nullable().validate(cursor, "cursor")
        Validator(int).is_optional().is_nullable().validate(page_size, "page_size")

        resolved_config = self._get_resolved_config(self._list_config, request_options)

        serialized_request = (
            Serializer(
                f"{self._resolve_base_url(resolved_config) or ElevenLabsEnvironment.DEFAULT.url}/v1/reception/reseller/bulk-operations",
                [],
                resolved_config,
            )
            .add_header("xi-api-key", self._global_headers.get("xi-api-key"))
            .add_query("cursor", cursor)
            .add_query("page_size", page_size)
            .serialize()
            .set_method("GET")
        )

        response, status, _ = self.send_request(serialized_request)
        return _typing_cast(
            BulkOperationsResponse,
            (
                None
                if response in (b"", "")
                else (
                    BulkOperationsResponse.model_validate(response)
                    if should_validate_response(resolved_config)
                    else construct_lenient(BulkOperationsResponse, response)
                )
            ),
        )

    @cast_models
    def create(
        self,
        *,
        operation: str,
        idempotency_key: str,
        rows: List[dict],
        request_options: Optional[RequestOptions] = None,
    ) -> BulkOperationResponse:
        """
        Run one operation over up to 250 rows. Every row is checked first; then the batch runs in the background. Poll it for each row's outcome. `provision_workspace` rows take the body of `POST /v1/reception/reseller/workspaces`, without `idempotency_key`.

        Parameters
        ----------
        operation : str
            Which bulk operation each row runs.

        idempotency_key : str
            Client-generated key for this batch. Submitting the same key and rows again returns the batch already started; the same key with other rows gets 400 `idempotency_key_reused`.

        rows : typing.Sequence[typing.Dict[str, typing.Optional[typing.Any]]]
            Every row is checked before any runs: one invalid row refuses the batch with a 400 listing each row's problem.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        BulkOperationResponse
            Successful Response

        Examples
        --------
        from elevenlabs import ElevenLabs
        from elevenlabs.environment import ElevenLabsEnvironment

        client = ElevenLabs(
            environment=ElevenLabsEnvironment.PRODUCTION,
        )
        client.reception.bulk_operations.create(
            operation="operation",
            idempotency_key="idempotency_key",
            rows=[
                {}
            ],
        )
        """

        resolved_config = self._get_resolved_config(
            self._create_config, request_options
        )

        request_body = build_request_model(
            CreateBulkOperationRequest,
            operation=operation,
            idempotency_key=idempotency_key,
            rows=rows,
        )
        Validator(CreateBulkOperationRequest).validate(request_body, "request_body")
        serialized_request = (
            Serializer(
                f"{self._resolve_base_url(resolved_config) or ElevenLabsEnvironment.DEFAULT.url}/v1/reception/reseller/bulk-operations",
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
            BulkOperationResponse,
            (
                None
                if response in (b"", "")
                else (
                    BulkOperationResponse.model_validate(response)
                    if should_validate_response(resolved_config)
                    else construct_lenient(BulkOperationResponse, response)
                )
            ),
        )

    @cast_models
    def get(
        self, batch_id: str, *, request_options: Optional[RequestOptions] = None
    ) -> BulkOperationResponse:
        """
        A bulk operation's status and every row's outcome.

        Parameters
        ----------
        batch_id : str
            ID of the bulk operation.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        BulkOperationResponse
            Successful Response

        Examples
        --------
        from elevenlabs import ElevenLabs
        from elevenlabs.environment import ElevenLabsEnvironment

        client = ElevenLabs(
            environment=ElevenLabsEnvironment.PRODUCTION,
        )
        client.reception.bulk_operations.get(
            batch_id="batch_id",
        )
        """

        Validator(str).validate(batch_id, "batch_id")

        resolved_config = self._get_resolved_config(self._get_config, request_options)

        serialized_request = (
            Serializer(
                f"{self._resolve_base_url(resolved_config) or ElevenLabsEnvironment.DEFAULT.url}/v1/reception/reseller/bulk-operations/{{batch_id}}",
                [],
                resolved_config,
            )
            .add_header("xi-api-key", self._global_headers.get("xi-api-key"))
            .add_path("batch_id", batch_id)
            .serialize()
            .set_method("GET")
        )

        response, status, _ = self.send_request(serialized_request)
        return _typing_cast(
            BulkOperationResponse,
            (
                None
                if response in (b"", "")
                else (
                    BulkOperationResponse.model_validate(response)
                    if should_validate_response(resolved_config)
                    else construct_lenient(BulkOperationResponse, response)
                )
            ),
        )


class RawBulkOperationsClient:
    """
    Raw-response client for BulkOperationsClient.

    Each method delegates to the matching :class:`BulkOperationsClient` method and wraps the result in
    an ``HttpResponse[T]`` so callers can read ``.data`` alongside ``.status_code`` and
    ``.headers``.
    """

    def __init__(self, client: BulkOperationsClient):
        self._client = client
        self._client_wrapper = client._client_wrapper

    def list(
        self,
        *,
        cursor: Union[str, None] = SENTINEL,
        page_size: Union[int, None] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[BulkOperationsResponse]:
        data = BulkOperationsClient.list(
            self._client,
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

    def create(
        self,
        *,
        operation: str,
        idempotency_key: str,
        rows: List[dict],
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[BulkOperationResponse]:
        data = BulkOperationsClient.create(
            self._client,
            operation=operation,
            idempotency_key=idempotency_key,
            rows=rows,
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)

    def get(
        self, batch_id: str, *, request_options: Optional[RequestOptions] = None
    ) -> HttpResponse[BulkOperationResponse]:
        data = BulkOperationsClient.get(
            self._client, batch_id, request_options=request_options
        )
        return HttpResponse(data=data, response=self._client._last_response)


class AsyncBulkOperationsClient(BulkOperationsClient):
    """
    Async wrapper for BulkOperationsClient. Mirrors the sync client's endpoints (awaitable) and, for a
    resource with sub-resources, its lazy child accessors (returning the async child clients).
    """

    @property
    def with_raw_response(self) -> "AsyncRawBulkOperationsClient":  # type: ignore[override]
        """
        Returns an async raw-response client whose methods mirror this resource but return
        ``HttpResponse[T]`` (parsed body plus the raw status code and headers).
        """
        return AsyncRawBulkOperationsClient(self)

    def list(  # type: ignore[override]
        self,
        *,
        cursor: Union[str, None] = SENTINEL,
        page_size: Union[int, None] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> Awaitable[BulkOperationsResponse]:
        """
        The reseller's bulk operations, newest first, without their rows.

        Parameters
        ----------
        cursor : typing.Optional[str]
            Pagination cursor from previous response

        page_size : typing.Optional[int]
            Number of bulk operations per page

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        BulkOperationsResponse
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
            await client.reception.bulk_operations.list(
                cursor="cursor",
                page_size=20,
            )


        asyncio.run(main())
        """
        return to_async(super().list)(
            **dict[str, Any](
                {
                    k: v
                    for k, v in {"cursor": cursor, "page_size": page_size}.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )

    def create(  # type: ignore[override]
        self,
        *,
        operation: str,
        idempotency_key: str,
        rows: List[dict],
        request_options: Optional[RequestOptions] = None,
    ) -> Awaitable[BulkOperationResponse]:
        """
        Run one operation over up to 250 rows. Every row is checked first; then the batch runs in the background. Poll it for each row's outcome. `provision_workspace` rows take the body of `POST /v1/reception/reseller/workspaces`, without `idempotency_key`.

        Parameters
        ----------
        operation : str
            Which bulk operation each row runs.

        idempotency_key : str
            Client-generated key for this batch. Submitting the same key and rows again returns the batch already started; the same key with other rows gets 400 `idempotency_key_reused`.

        rows : typing.Sequence[typing.Dict[str, typing.Optional[typing.Any]]]
            Every row is checked before any runs: one invalid row refuses the batch with a 400 listing each row's problem.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        BulkOperationResponse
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
            await client.reception.bulk_operations.create(
                operation="operation",
                idempotency_key="idempotency_key",
                rows=[
                    {}
                ],
            )


        asyncio.run(main())
        """
        return to_async(super().create)(
            operation=operation,
            idempotency_key=idempotency_key,
            rows=rows,
            request_options=request_options,
        )

    def get(  # type: ignore[override]
        self, batch_id: str, *, request_options: Optional[RequestOptions] = None
    ) -> Awaitable[BulkOperationResponse]:
        """
        A bulk operation's status and every row's outcome.

        Parameters
        ----------
        batch_id : str
            ID of the bulk operation.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        BulkOperationResponse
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
            await client.reception.bulk_operations.get(
                batch_id="batch_id",
            )


        asyncio.run(main())
        """
        return to_async(super().get)(batch_id, request_options=request_options)


class AsyncRawBulkOperationsClient:
    """
    Async raw-response client for AsyncBulkOperationsClient.
    """

    def __init__(self, client: AsyncBulkOperationsClient):
        self._client = client
        self._client_wrapper = client._client_wrapper

    async def list(
        self,
        *,
        cursor: Union[str, None] = SENTINEL,
        page_size: Union[int, None] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[BulkOperationsResponse]:
        data = await AsyncBulkOperationsClient.list(
            self._client,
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

    async def create(
        self,
        *,
        operation: str,
        idempotency_key: str,
        rows: List[dict],
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[BulkOperationResponse]:
        data = await AsyncBulkOperationsClient.create(
            self._client,
            operation=operation,
            idempotency_key=idempotency_key,
            rows=rows,
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)

    async def get(
        self, batch_id: str, *, request_options: Optional[RequestOptions] = None
    ) -> HttpResponse[BulkOperationResponse]:
        data = await AsyncBulkOperationsClient.get(
            self._client, batch_id, request_options=request_options
        )
        return HttpResponse(data=data, response=self._client._last_response)
