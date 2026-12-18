from typing import Any, Optional, cast as _typing_cast, Union
from ...services.utils.validator import Validator
from ...services.utils.base_service import BaseService
from ...types.utils.sentinel import SENTINEL
from ...types.utils.cast_models import cast_models
from ...types.utils.base_model import construct_lenient
from ...types import (
    HttpValidationError,
    ResellerInvoiceDetail,
    ResellerInvoicesResponse,
    ResellerUpcomingPaymentsResponse,
)
from ...net.transport.serializer import Serializer
from ...net.transport.http_response import HttpResponse
from ...net.sdk_config import should_validate_response
from ...net.sdk_config import SdkConfig
from ...net.environment.environment import ElevenLabsEnvironment
from ...core.request_options import RequestOptions
from ...services.async_.utils.to_async import to_async
from typing import Awaitable


class BillingClient(BaseService):
    """
    Fern-style resource client for BillingClient.
    Exposes this resource's endpoints and, when the resource has sub-resources, lazy
    accessors to its child clients (`client.<parent>.<child>.method(...)`).
    Inherits authentication, base-url and request handling from BaseService.
    """

    def __init__(self, *args, **kwargs):
        """Initialize the resource client, its child clients and method-level configs."""
        super().__init__(*args, **kwargs)
        self._raw_client = self.with_raw_response
        self._list_invoices_config: SdkConfig = {}
        self._get_invoice_config: SdkConfig = {}
        self._list_upcoming_payments_config: SdkConfig = {}

    def set_list_invoices_config(self, config: SdkConfig):
        """
        Sets method-level configuration for list_invoices.

        :param SdkConfig config: Configuration dictionary to override service-level defaults.
        :return: The service instance for method chaining.
        """
        self._list_invoices_config = config
        return self

    def set_get_invoice_config(self, config: SdkConfig):
        """
        Sets method-level configuration for get_invoice.

        :param SdkConfig config: Configuration dictionary to override service-level defaults.
        :return: The service instance for method chaining.
        """
        self._get_invoice_config = config
        return self

    def set_list_upcoming_payments_config(self, config: SdkConfig):
        """
        Sets method-level configuration for list_upcoming_payments.

        :param SdkConfig config: Configuration dictionary to override service-level defaults.
        :return: The service instance for method chaining.
        """
        self._list_upcoming_payments_config = config
        return self

    @property
    def with_raw_response(self) -> "RawBillingClient":
        """
        Returns a raw-response client whose methods mirror this resource but return
        ``HttpResponse[T]`` (parsed body plus the raw status code and headers) instead of
        the bare deserialized body.
        """
        return RawBillingClient(self)

    @cast_models
    def list_invoices(
        self,
        *,
        cursor: Union[str, None] = SENTINEL,
        page_size: Union[int, None] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> ResellerInvoicesResponse:
        """
        List the invoices charged to the reseller's card, newest first, one per workspace invoice

        Parameters
        ----------
        cursor : typing.Optional[str]
            Pagination cursor from previous response

        page_size : typing.Optional[int]
            Number of invoices per page

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ResellerInvoicesResponse
            Successful Response

        Examples
        --------
        from elevenlabs import ElevenLabs
        from elevenlabs.environment import ElevenLabsEnvironment

        client = ElevenLabs(
            environment=ElevenLabsEnvironment.PRODUCTION,
        )
        client.reception.billing.list_invoices(
            cursor="cursor",
            page_size=25,
        )
        """

        Validator(str).is_optional().is_nullable().validate(cursor, "cursor")
        Validator(int).is_optional().is_nullable().validate(page_size, "page_size")

        resolved_config = self._get_resolved_config(
            self._list_invoices_config, request_options
        )

        serialized_request = (
            Serializer(
                f"{self._resolve_base_url(resolved_config) or ElevenLabsEnvironment.DEFAULT.url}/v1/reception/reseller/billing/invoices",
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
            ResellerInvoicesResponse,
            (
                None
                if response in (b"", "")
                else (
                    ResellerInvoicesResponse.model_validate(response)
                    if should_validate_response(resolved_config)
                    else construct_lenient(ResellerInvoicesResponse, response)
                )
            ),
        )

    @cast_models
    def get_invoice(
        self, invoice_id: str, *, request_options: Optional[RequestOptions] = None
    ) -> ResellerInvoiceDetail:
        """
        Get one invoice charged to the reseller's card, broken down into the workspace invoice's lines

        Parameters
        ----------
        invoice_id : str
            ID of the invoice. List them with `GET /v1/reception/reseller/billing/invoices`.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ResellerInvoiceDetail
            Successful Response

        Examples
        --------
        from elevenlabs import ElevenLabs
        from elevenlabs.environment import ElevenLabsEnvironment

        client = ElevenLabs(
            environment=ElevenLabsEnvironment.PRODUCTION,
        )
        client.reception.billing.get_invoice(
            invoice_id="in_1QzX8vLkdIwHu7ix3Bv0Wy2d",
        )
        """

        Validator(str).validate(invoice_id, "invoice_id")

        resolved_config = self._get_resolved_config(
            self._get_invoice_config, request_options
        )

        serialized_request = (
            Serializer(
                f"{self._resolve_base_url(resolved_config) or ElevenLabsEnvironment.DEFAULT.url}/v1/reception/reseller/billing/invoices/{{invoice_id}}",
                [],
                resolved_config,
            )
            .add_header("xi-api-key", self._global_headers.get("xi-api-key"))
            .add_path("invoice_id", invoice_id)
            .serialize()
            .set_method("GET")
        )

        response, status, _ = self.send_request(serialized_request)
        return _typing_cast(
            ResellerInvoiceDetail,
            (
                None
                if response in (b"", "")
                else (
                    ResellerInvoiceDetail.model_validate(response)
                    if should_validate_response(resolved_config)
                    else construct_lenient(ResellerInvoiceDetail, response)
                )
            ),
        )

    @cast_models
    def list_upcoming_payments(
        self, *, request_options: Optional[RequestOptions] = None
    ) -> ResellerUpcomingPaymentsResponse:
        """
        List the next workspace renewals the reseller's card will be charged for, soonest first

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ResellerUpcomingPaymentsResponse
            Successful Response

        Examples
        --------
        from elevenlabs import ElevenLabs
        from elevenlabs.environment import ElevenLabsEnvironment

        client = ElevenLabs(
            environment=ElevenLabsEnvironment.PRODUCTION,
        )
        client.reception.billing.list_upcoming_payments()
        """

        resolved_config = self._get_resolved_config(
            self._list_upcoming_payments_config, request_options
        )

        serialized_request = (
            Serializer(
                f"{self._resolve_base_url(resolved_config) or ElevenLabsEnvironment.DEFAULT.url}/v1/reception/reseller/billing/upcoming",
                [],
                resolved_config,
            )
            .add_header("xi-api-key", self._global_headers.get("xi-api-key"))
            .serialize()
            .set_method("GET")
        )

        response, status, _ = self.send_request(serialized_request)
        return _typing_cast(
            ResellerUpcomingPaymentsResponse,
            (
                None
                if response in (b"", "")
                else (
                    ResellerUpcomingPaymentsResponse.model_validate(response)
                    if should_validate_response(resolved_config)
                    else construct_lenient(ResellerUpcomingPaymentsResponse, response)
                )
            ),
        )


class RawBillingClient:
    """
    Raw-response client for BillingClient.

    Each method delegates to the matching :class:`BillingClient` method and wraps the result in
    an ``HttpResponse[T]`` so callers can read ``.data`` alongside ``.status_code`` and
    ``.headers``.
    """

    def __init__(self, client: BillingClient):
        self._client = client
        self._client_wrapper = client._client_wrapper

    def list_invoices(
        self,
        *,
        cursor: Union[str, None] = SENTINEL,
        page_size: Union[int, None] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[ResellerInvoicesResponse]:
        data = BillingClient.list_invoices(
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

    def get_invoice(
        self, invoice_id: str, *, request_options: Optional[RequestOptions] = None
    ) -> HttpResponse[ResellerInvoiceDetail]:
        data = BillingClient.get_invoice(
            self._client, invoice_id, request_options=request_options
        )
        return HttpResponse(data=data, response=self._client._last_response)

    def list_upcoming_payments(
        self, *, request_options: Optional[RequestOptions] = None
    ) -> HttpResponse[ResellerUpcomingPaymentsResponse]:
        data = BillingClient.list_upcoming_payments(
            self._client, request_options=request_options
        )
        return HttpResponse(data=data, response=self._client._last_response)


class AsyncBillingClient(BillingClient):
    """
    Async wrapper for BillingClient. Mirrors the sync client's endpoints (awaitable) and, for a
    resource with sub-resources, its lazy child accessors (returning the async child clients).
    """

    @property
    def with_raw_response(self) -> "AsyncRawBillingClient":  # type: ignore[override]
        """
        Returns an async raw-response client whose methods mirror this resource but return
        ``HttpResponse[T]`` (parsed body plus the raw status code and headers).
        """
        return AsyncRawBillingClient(self)

    def list_invoices(  # type: ignore[override]
        self,
        *,
        cursor: Union[str, None] = SENTINEL,
        page_size: Union[int, None] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> Awaitable[ResellerInvoicesResponse]:
        """
        List the invoices charged to the reseller's card, newest first, one per workspace invoice

        Parameters
        ----------
        cursor : typing.Optional[str]
            Pagination cursor from previous response

        page_size : typing.Optional[int]
            Number of invoices per page

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ResellerInvoicesResponse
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
            await client.reception.billing.list_invoices(
                cursor="cursor",
                page_size=25,
            )


        asyncio.run(main())
        """
        return to_async(super().list_invoices)(
            **dict[str, Any](
                {
                    k: v
                    for k, v in {"cursor": cursor, "page_size": page_size}.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )

    def get_invoice(  # type: ignore[override]
        self, invoice_id: str, *, request_options: Optional[RequestOptions] = None
    ) -> Awaitable[ResellerInvoiceDetail]:
        """
        Get one invoice charged to the reseller's card, broken down into the workspace invoice's lines

        Parameters
        ----------
        invoice_id : str
            ID of the invoice. List them with `GET /v1/reception/reseller/billing/invoices`.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ResellerInvoiceDetail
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
            await client.reception.billing.get_invoice(
                invoice_id="in_1QzX8vLkdIwHu7ix3Bv0Wy2d",
            )


        asyncio.run(main())
        """
        return to_async(super().get_invoice)(
            invoice_id, request_options=request_options
        )

    def list_upcoming_payments(  # type: ignore[override]
        self, *, request_options: Optional[RequestOptions] = None
    ) -> Awaitable[ResellerUpcomingPaymentsResponse]:
        """
        List the next workspace renewals the reseller's card will be charged for, soonest first

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ResellerUpcomingPaymentsResponse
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
            await client.reception.billing.list_upcoming_payments()


        asyncio.run(main())
        """
        return to_async(super().list_upcoming_payments)(request_options=request_options)


class AsyncRawBillingClient:
    """
    Async raw-response client for AsyncBillingClient.
    """

    def __init__(self, client: AsyncBillingClient):
        self._client = client
        self._client_wrapper = client._client_wrapper

    async def list_invoices(
        self,
        *,
        cursor: Union[str, None] = SENTINEL,
        page_size: Union[int, None] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[ResellerInvoicesResponse]:
        data = await AsyncBillingClient.list_invoices(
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

    async def get_invoice(
        self, invoice_id: str, *, request_options: Optional[RequestOptions] = None
    ) -> HttpResponse[ResellerInvoiceDetail]:
        data = await AsyncBillingClient.get_invoice(
            self._client, invoice_id, request_options=request_options
        )
        return HttpResponse(data=data, response=self._client._last_response)

    async def list_upcoming_payments(
        self, *, request_options: Optional[RequestOptions] = None
    ) -> HttpResponse[ResellerUpcomingPaymentsResponse]:
        data = await AsyncBillingClient.list_upcoming_payments(
            self._client, request_options=request_options
        )
        return HttpResponse(data=data, response=self._client._last_response)
