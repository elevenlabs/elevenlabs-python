from typing import Any, Optional, cast as _typing_cast, Union
from ....services.utils.validator import Validator
from ....services.utils.base_service import BaseService
from ....types.utils.cast_models import cast_models
from ....types.utils.base_model import construct_lenient
from ....types.utils.base_model import build_request_model
from ....types import (
    HttpValidationError,
    ReceptionAdjustProductStockRequest,
    ReceptionProduct,
    ReceptionUpdateProductStockRequest,
)
from ....net.transport.serializer import Serializer
from ....net.transport.http_response import HttpResponse
from ....net.sdk_config import should_validate_response
from ....net.sdk_config import SdkConfig
from ....net.environment.environment import ElevenLabsEnvironment
from ....core.request_options import RequestOptions
from ....services.async_.utils.to_async import to_async
from typing import Awaitable


class StockClient(BaseService):
    """
    Fern-style resource client for StockClient.
    Exposes this resource's endpoints and, when the resource has sub-resources, lazy
    accessors to its child clients (`client.<parent>.<child>.method(...)`).
    Inherits authentication, base-url and request handling from BaseService.
    """

    def __init__(self, *args, **kwargs):
        """Initialize the resource client, its child clients and method-level configs."""
        super().__init__(*args, **kwargs)
        self._raw_client = self.with_raw_response
        self._set_config: SdkConfig = {}
        self._adjust_config: SdkConfig = {}

    def set_set_config(self, config: SdkConfig):
        """
        Sets method-level configuration for set.

        :param SdkConfig config: Configuration dictionary to override service-level defaults.
        :return: The service instance for method chaining.
        """
        self._set_config = config
        return self

    def set_adjust_config(self, config: SdkConfig):
        """
        Sets method-level configuration for adjust.

        :param SdkConfig config: Configuration dictionary to override service-level defaults.
        :return: The service instance for method chaining.
        """
        self._adjust_config = config
        return self

    @property
    def with_raw_response(self) -> "RawStockClient":
        """
        Returns a raw-response client whose methods mirror this resource but return
        ``HttpResponse[T]`` (parsed body plus the raw status code and headers) instead of
        the bare deserialized body.
        """
        return RawStockClient(self)

    @cast_models
    def set(
        self,
        product_id: str,
        *,
        location_id: str,
        on_hand: int,
        expected_on_hand: int,
        xi_workspace_id: str,
        request_options: Optional[RequestOptions] = None,
    ) -> ReceptionProduct:
        """
        Set the on-hand quantity of a counted product at one location. Rejected with a 409 if it changed since `expected_on_hand` was read.

        Parameters
        ----------
        product_id : str
            ID of the product. Returned when you create one; list them with `GET /v1/reception/products`.

        location_id : str
            Location whose count is set.

        on_hand : int
            The new on-hand quantity.

        expected_on_hand : int
            On-hand value the caller last saw. The write is rejected with a 409 if it no longer matches, so a sale made while the caller was editing is never overwritten.

        xi_workspace_id : str
            The customer workspace a reseller's API key acts on.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ReceptionProduct
            Successful Response

        Examples
        --------
        from elevenlabs import ElevenLabs
        from elevenlabs.environment import ElevenLabsEnvironment

        client = ElevenLabs(
            environment=ElevenLabsEnvironment.PRODUCTION,
        )
        client.reception.products.stock.set(
            product_id="product_4801jx8k3m5n7p9q2r4s6t8v0w2y",
            xi_workspace_id="xi-workspace-id",
            location_id="location_4801jx8k3m5n7p9q2r4s6t8v0w2y",
            on_hand=24,
            expected_on_hand=25,
        )
        """

        Validator(str).validate(product_id, "product_id")
        Validator(str).validate(xi_workspace_id, "xi_workspace_id")

        resolved_config = self._get_resolved_config(self._set_config, request_options)

        request_body = build_request_model(
            ReceptionUpdateProductStockRequest,
            location_id=location_id,
            on_hand=on_hand,
            expected_on_hand=expected_on_hand,
        )
        Validator(ReceptionUpdateProductStockRequest).validate(
            request_body, "request_body"
        )
        serialized_request = (
            Serializer(
                f"{self._resolve_base_url(resolved_config) or ElevenLabsEnvironment.DEFAULT.url}/v1/reception/products/{{product_id}}/stock",
                [],
                resolved_config,
            )
            .add_header("xi-api-key", self._global_headers.get("xi-api-key"))
            .add_header("xi-workspace-id", xi_workspace_id)
            .add_path("product_id", product_id)
            .serialize()
            .set_method("PATCH")
            .set_body(request_body)
        )

        response, status, _ = self.send_request(serialized_request)
        return _typing_cast(
            ReceptionProduct,
            (
                None
                if response in (b"", "")
                else (
                    ReceptionProduct.model_validate(response)
                    if should_validate_response(resolved_config)
                    else construct_lenient(ReceptionProduct, response)
                )
            ),
        )

    @cast_models
    def adjust(
        self,
        product_id: str,
        *,
        location_id: str,
        delta: int,
        xi_workspace_id: str,
        request_options: Optional[RequestOptions] = None,
    ) -> ReceptionProduct:
        """
        Add to or subtract from the on-hand quantity of a counted product at one location, without overwriting orders taken at the same time.

        Parameters
        ----------
        product_id : str
            ID of the product. Returned when you create one; list them with `GET /v1/reception/products`.

        location_id : str
            Location whose count changes.

        delta : int
            Signed change to apply to on-hand. Prefer this over an absolute write whenever the intent is 'a few more/fewer'.

        xi_workspace_id : str
            The customer workspace a reseller's API key acts on.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ReceptionProduct
            Successful Response

        Examples
        --------
        from elevenlabs import ElevenLabs
        from elevenlabs.environment import ElevenLabsEnvironment

        client = ElevenLabs(
            environment=ElevenLabsEnvironment.PRODUCTION,
        )
        client.reception.products.stock.adjust(
            product_id="product_4801jx8k3m5n7p9q2r4s6t8v0w2y",
            xi_workspace_id="xi-workspace-id",
            location_id="location_4801jx8k3m5n7p9q2r4s6t8v0w2y",
            delta=-2,
        )
        """

        Validator(str).validate(product_id, "product_id")
        Validator(str).validate(xi_workspace_id, "xi_workspace_id")

        resolved_config = self._get_resolved_config(
            self._adjust_config, request_options
        )

        request_body = build_request_model(
            ReceptionAdjustProductStockRequest, location_id=location_id, delta=delta
        )
        Validator(ReceptionAdjustProductStockRequest).validate(
            request_body, "request_body"
        )
        serialized_request = (
            Serializer(
                f"{self._resolve_base_url(resolved_config) or ElevenLabsEnvironment.DEFAULT.url}/v1/reception/products/{{product_id}}/stock/adjust",
                [],
                resolved_config,
            )
            .add_header("xi-api-key", self._global_headers.get("xi-api-key"))
            .add_header("xi-workspace-id", xi_workspace_id)
            .add_path("product_id", product_id)
            .serialize()
            .set_method("POST")
            .set_body(request_body)
        )

        response, status, _ = self.send_request(serialized_request)
        return _typing_cast(
            ReceptionProduct,
            (
                None
                if response in (b"", "")
                else (
                    ReceptionProduct.model_validate(response)
                    if should_validate_response(resolved_config)
                    else construct_lenient(ReceptionProduct, response)
                )
            ),
        )


class RawStockClient:
    """
    Raw-response client for StockClient.

    Each method delegates to the matching :class:`StockClient` method and wraps the result in
    an ``HttpResponse[T]`` so callers can read ``.data`` alongside ``.status_code`` and
    ``.headers``.
    """

    def __init__(self, client: StockClient):
        self._client = client
        self._client_wrapper = client._client_wrapper

    def set(
        self,
        product_id: str,
        *,
        location_id: str,
        on_hand: int,
        expected_on_hand: int,
        xi_workspace_id: str,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[ReceptionProduct]:
        data = StockClient.set(
            self._client,
            product_id,
            location_id=location_id,
            on_hand=on_hand,
            expected_on_hand=expected_on_hand,
            xi_workspace_id=xi_workspace_id,
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)

    def adjust(
        self,
        product_id: str,
        *,
        location_id: str,
        delta: int,
        xi_workspace_id: str,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[ReceptionProduct]:
        data = StockClient.adjust(
            self._client,
            product_id,
            location_id=location_id,
            delta=delta,
            xi_workspace_id=xi_workspace_id,
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)


class AsyncStockClient(StockClient):
    """
    Async wrapper for StockClient. Mirrors the sync client's endpoints (awaitable) and, for a
    resource with sub-resources, its lazy child accessors (returning the async child clients).
    """

    @property
    def with_raw_response(self) -> "AsyncRawStockClient":  # type: ignore[override]
        """
        Returns an async raw-response client whose methods mirror this resource but return
        ``HttpResponse[T]`` (parsed body plus the raw status code and headers).
        """
        return AsyncRawStockClient(self)

    def set(  # type: ignore[override]
        self,
        product_id: str,
        *,
        location_id: str,
        on_hand: int,
        expected_on_hand: int,
        xi_workspace_id: str,
        request_options: Optional[RequestOptions] = None,
    ) -> Awaitable[ReceptionProduct]:
        """
        Set the on-hand quantity of a counted product at one location. Rejected with a 409 if it changed since `expected_on_hand` was read.

        Parameters
        ----------
        product_id : str
            ID of the product. Returned when you create one; list them with `GET /v1/reception/products`.

        location_id : str
            Location whose count is set.

        on_hand : int
            The new on-hand quantity.

        expected_on_hand : int
            On-hand value the caller last saw. The write is rejected with a 409 if it no longer matches, so a sale made while the caller was editing is never overwritten.

        xi_workspace_id : str
            The customer workspace a reseller's API key acts on.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ReceptionProduct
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
            await client.reception.products.stock.set(
                product_id="product_4801jx8k3m5n7p9q2r4s6t8v0w2y",
                xi_workspace_id="xi-workspace-id",
                location_id="location_4801jx8k3m5n7p9q2r4s6t8v0w2y",
                on_hand=24,
                expected_on_hand=25,
            )


        asyncio.run(main())
        """
        return to_async(super().set)(
            product_id,
            location_id=location_id,
            on_hand=on_hand,
            expected_on_hand=expected_on_hand,
            xi_workspace_id=xi_workspace_id,
            request_options=request_options,
        )

    def adjust(  # type: ignore[override]
        self,
        product_id: str,
        *,
        location_id: str,
        delta: int,
        xi_workspace_id: str,
        request_options: Optional[RequestOptions] = None,
    ) -> Awaitable[ReceptionProduct]:
        """
        Add to or subtract from the on-hand quantity of a counted product at one location, without overwriting orders taken at the same time.

        Parameters
        ----------
        product_id : str
            ID of the product. Returned when you create one; list them with `GET /v1/reception/products`.

        location_id : str
            Location whose count changes.

        delta : int
            Signed change to apply to on-hand. Prefer this over an absolute write whenever the intent is 'a few more/fewer'.

        xi_workspace_id : str
            The customer workspace a reseller's API key acts on.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ReceptionProduct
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
            await client.reception.products.stock.adjust(
                product_id="product_4801jx8k3m5n7p9q2r4s6t8v0w2y",
                xi_workspace_id="xi-workspace-id",
                location_id="location_4801jx8k3m5n7p9q2r4s6t8v0w2y",
                delta=-2,
            )


        asyncio.run(main())
        """
        return to_async(super().adjust)(
            product_id,
            location_id=location_id,
            delta=delta,
            xi_workspace_id=xi_workspace_id,
            request_options=request_options,
        )


class AsyncRawStockClient:
    """
    Async raw-response client for AsyncStockClient.
    """

    def __init__(self, client: AsyncStockClient):
        self._client = client
        self._client_wrapper = client._client_wrapper

    async def set(
        self,
        product_id: str,
        *,
        location_id: str,
        on_hand: int,
        expected_on_hand: int,
        xi_workspace_id: str,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[ReceptionProduct]:
        data = await AsyncStockClient.set(
            self._client,
            product_id,
            location_id=location_id,
            on_hand=on_hand,
            expected_on_hand=expected_on_hand,
            xi_workspace_id=xi_workspace_id,
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)

    async def adjust(
        self,
        product_id: str,
        *,
        location_id: str,
        delta: int,
        xi_workspace_id: str,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[ReceptionProduct]:
        data = await AsyncStockClient.adjust(
            self._client,
            product_id,
            location_id=location_id,
            delta=delta,
            xi_workspace_id=xi_workspace_id,
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)
