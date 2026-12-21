from typing import Any, Optional, cast as _typing_cast, List, Union
from ...services.utils.validator import Validator
from ...services.utils.base_service import BaseService
from ...types.utils.sentinel import SENTINEL
from ...types.utils.cast_models import cast_models
from ...types.utils.base_model import construct_lenient
from ...types.utils.base_model import build_request_model
from ...types import (
    HttpValidationError,
    OrderFulfillmentType,
    PricingMode,
    ReceptionCreateProductRequest,
    ReceptionGroupMembership,
    ReceptionIntakeQuestion,
    ReceptionProduct,
    ReceptionUpdateProductRequestPatch,
)
from ...net.transport.serializer import Serializer
from ...net.transport.http_response import HttpResponse
from ...net.sdk_config import should_validate_response
from ...net.sdk_config import SdkConfig
from ...net.environment.environment import ElevenLabsEnvironment
from ...core.request_options import RequestOptions
from ...services.async_.utils.to_async import to_async
from typing import Awaitable
from typing import Union
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from .stock.client import (
        StockClient as _StockClient,
        AsyncStockClient as _AsyncStockClient,
    )


class ProductsClient(BaseService):
    """
    Fern-style resource client for ProductsClient.
    Exposes this resource's endpoints and, when the resource has sub-resources, lazy
    accessors to its child clients (`client.<parent>.<child>.method(...)`).
    Inherits authentication, base-url and request handling from BaseService.
    """

    def __init__(self, *args, **kwargs):
        """Initialize the resource client, its child clients and method-level configs."""
        super().__init__(*args, **kwargs)
        self._raw_client = self.with_raw_response
        self._stock: Any = None
        self._list_config: SdkConfig = {}
        self._create_config: SdkConfig = {}
        self._get_config: SdkConfig = {}
        self._update_config: SdkConfig = {}
        self._delete_config: SdkConfig = {}

    @property
    def stock(self) -> "_StockClient":
        """Lazily construct and return the stock sub-resource client."""
        if self._stock is None:
            from .stock.client import StockClient

            _child = StockClient(base_url=self.base_url)
            _child._default_headers = self._default_headers.copy()
            _child._global_headers = self._global_headers
            _child._timeout = self._timeout
            _child._service_config = self._service_config
            _child._update_request_handler()
            self._stock = _child
        return self._stock

    def set_base_url(self, base_url: Union[ElevenLabsEnvironment, str]):
        """
        Sets the base URL for this resource client and every sub-resource client already built.

        A child is constructed with a COPY of this client's base URL and then cached, so the
        inherited setter -- which only rebinds the receiver -- left an already-materialised child
        routing to the old host. Switching environment after one call had built a child kept
        sending that child's requests to the previous server, silently and with no error.

        :param base_url: The base URL to be set, as a string or an ElevenLabsEnvironment enum member.
        :return: The resource client.
        """
        super().set_base_url(base_url)
        if self._stock is not None:
            self._stock.set_base_url(base_url)

        return self

    def set_config(self, config: SdkConfig):
        """
        Sets service-level configuration for this resource client and every sub-resource client
        already built.

        A child is constructed holding a reference to this client's config and is then cached,
        and both this setter and `set_retry` REBIND `_service_config` rather than mutating it --
        so an already-materialised child kept the config it was born with. The parent wins:
        last writer overwrites, the same rule `set_base_url` and `set_timeout` follow, which keeps
        a client and its children in exact agreement. Narrower scopes are untouched, because
        method-level config (`set_<method>_config`) and per-call `request_options` live in their
        own attributes and are never overwritten by this.

        :param SdkConfig config: Configuration dictionary to override SDK-level defaults.
        :return: The resource client.
        """
        super().set_config(config)
        if self._stock is not None:
            self._stock.set_config(config)

        return self

    def set_timeout(self, timeout: float):
        """
        Sets the timeout for this resource client and every sub-resource client already built.

        A child is constructed with a COPY of this client's timeout and its request handler is
        built from it, so the inherited setter -- which only rebinds the receiver and rebuilds the
        receiver's handler -- left an already-materialised child on the old timeout.

        :param float timeout: The timeout (in seconds) to be set.
        :return: The resource client.
        """
        super().set_timeout(timeout)
        if self._stock is not None:
            self._stock.set_timeout(timeout)

        return self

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

    def set_update_config(self, config: SdkConfig):
        """
        Sets method-level configuration for update.

        :param SdkConfig config: Configuration dictionary to override service-level defaults.
        :return: The service instance for method chaining.
        """
        self._update_config = config
        return self

    def set_delete_config(self, config: SdkConfig):
        """
        Sets method-level configuration for delete.

        :param SdkConfig config: Configuration dictionary to override service-level defaults.
        :return: The service instance for method chaining.
        """
        self._delete_config = config
        return self

    @property
    def with_raw_response(self) -> "RawProductsClient":
        """
        Returns a raw-response client whose methods mirror this resource but return
        ``HttpResponse[T]`` (parsed body plus the raw status code and headers) instead of
        the bare deserialized body.
        """
        return RawProductsClient(self)

    @cast_models
    def list(
        self,
        *,
        xi_workspace_id: str,
        group: Union[str, None] = SENTINEL,
        is_active: Union[bool, None] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> List[ReceptionProduct]:
        """
        List the workspace's products, optionally filtered by group or active state.

        Parameters
        ----------
        xi_workspace_id : str
            The customer workspace a reseller's API key acts on.

        group : typing.Optional[str]
            Only products filed under the group with this label.

        is_active : typing.Optional[bool]
            Only active (`true`) or inactive (`false`) products.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[ReceptionProduct]
            Successful Response

        Examples
        --------
        from elevenlabs import ElevenLabs
        from elevenlabs.environment import ElevenLabsEnvironment

        client = ElevenLabs(
            environment=ElevenLabsEnvironment.PRODUCTION,
        )
        client.reception.products.list(
            xi_workspace_id="xi-workspace-id",
            group="group",
            is_active=False,
        )
        """

        Validator(str).validate(xi_workspace_id, "xi_workspace_id")
        Validator(str).is_optional().is_nullable().validate(group, "group")
        Validator(bool).is_optional().is_nullable().validate(is_active, "is_active")

        resolved_config = self._get_resolved_config(self._list_config, request_options)

        serialized_request = (
            Serializer(
                f"{self._resolve_base_url(resolved_config) or ElevenLabsEnvironment.DEFAULT.url}/v1/reception/products",
                [],
                resolved_config,
            )
            .add_header("xi-api-key", self._global_headers.get("xi-api-key"))
            .add_header("xi-workspace-id", xi_workspace_id)
            .add_query("group", group)
            .add_query("is_active", is_active)
            .serialize()
            .set_method("GET")
        )

        response, status, _ = self.send_request(serialized_request)
        return _typing_cast(
            List[ReceptionProduct],
            (
                [
                    ReceptionProduct.model_validate(item)
                    for item in (response if isinstance(response, list) else [])
                ]
                if should_validate_response(resolved_config)
                else construct_lenient(
                    List[ReceptionProduct],
                    (response if isinstance(response, list) else []),
                )
            ),
        )

    @cast_models
    def create(
        self,
        *,
        name: str,
        xi_workspace_id: str,
        pricing_mode: Optional[PricingMode] = SENTINEL,
        intake_questions: Optional[List[ReceptionIntakeQuestion]] = SENTINEL,
        groups: Optional[List[ReceptionGroupMembership]] = SENTINEL,
        ungrouped_rank: Union[int, None] = SENTINEL,
        description: Optional[str] = SENTINEL,
        price: Union[float, None] = SENTINEL,
        is_active: Optional[bool] = SENTINEL,
        orderable: Optional[bool] = SENTINEL,
        allowed_fulfillment_types: Optional[List[OrderFulfillmentType]] = SENTINEL,
        location_ids: Optional[List[str]] = SENTINEL,
        track_quantity: Optional[bool] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> ReceptionProduct:
        """
        Create a product the receptionist can quote and take orders for. A product created with `track_quantity` starts with nothing on hand; add stock with the stock endpoints.

        Parameters
        ----------
        name : str

        xi_workspace_id : str
            The customer workspace a reseller's API key acts on.

        pricing_mode : typing.Optional[PricingMode]
            Whether a catalog item's price and duration are known up front.

            - `fixed`: the catalog price and duration apply (the default).
            - `quote`: neither is known until the owner has seen the job. The
              receptionist collects intake answers and files a quote request instead
              of booking a slot or taking an order.

        intake_questions : typing.Optional[typing.Sequence[ReceptionIntakeQuestion]]
            Questions the agent asks before booking or ordering this item. Required for a useful `pricing_mode='quote'` item -- without them a quote request arrives with nothing to price -- but also valid on fixed-price items that need extra detail (current hair color before a dye job, allergies before a treatment).

        groups : typing.Optional[typing.Sequence[ReceptionGroupMembership]]
            Group memberships for this item. Each entry carries the group label and the item's 0-based rank within that group.

        ungrouped_rank : typing.Optional[int]
            Display position among items with no group; `null` sorts last. Change it with the reorder endpoint.

        description : typing.Optional[str]

        price : typing.Optional[float]
            Price of the product; null for no listed price.

        is_active : typing.Optional[bool]
            False hides the product without deleting it.

        orderable : typing.Optional[bool]
            False keeps the product listed (callers can ask about it) but not orderable.

        allowed_fulfillment_types : typing.Optional[typing.Sequence[OrderFulfillmentType]]
            Fulfillment options customers may choose when ordering this product.

        location_ids : typing.Optional[typing.Sequence[str]]
            Locations where this product is sold; empty list means all locations.

        track_quantity : typing.Optional[bool]
            Whether this product is counted. A counted product starts with nothing on hand at every location.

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
        client.reception.products.create(
            xi_workspace_id="xi-workspace-id",
            intake_questions=[
                {
                    "id": "intakeq_4801jx8k3m5n7p9q2r4s6t8v0w2y",
                    "label": "do tempor v"
                }
            ],
            name="proident eiusm",
        )
        """

        Validator(str).validate(xi_workspace_id, "xi_workspace_id")

        resolved_config = self._get_resolved_config(
            self._create_config, request_options
        )

        request_body = build_request_model(
            ReceptionCreateProductRequest,
            name=name,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "pricing_mode": pricing_mode,
                        "intake_questions": intake_questions,
                        "groups": groups,
                        "ungrouped_rank": ungrouped_rank,
                        "description": description,
                        "price": price,
                        "is_active": is_active,
                        "orderable": orderable,
                        "allowed_fulfillment_types": allowed_fulfillment_types,
                        "location_ids": location_ids,
                        "track_quantity": track_quantity,
                    }.items()
                    if v is not SENTINEL
                }
            ),
        )
        Validator(ReceptionCreateProductRequest).validate(request_body, "request_body")
        serialized_request = (
            Serializer(
                f"{self._resolve_base_url(resolved_config) or ElevenLabsEnvironment.DEFAULT.url}/v1/reception/products",
                [],
                resolved_config,
            )
            .add_header("xi-api-key", self._global_headers.get("xi-api-key"))
            .add_header("xi-workspace-id", xi_workspace_id)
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

    @cast_models
    def get(
        self,
        product_id: str,
        *,
        xi_workspace_id: str,
        request_options: Optional[RequestOptions] = None,
    ) -> ReceptionProduct:
        """
        Get a product by ID.

        Parameters
        ----------
        product_id : str
            ID of the product. Returned when you create one; list them with `GET /v1/reception/products`.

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
        client.reception.products.get(
            product_id="product_4801jx8k3m5n7p9q2r4s6t8v0w2y",
            xi_workspace_id="xi-workspace-id",
        )
        """

        Validator(str).validate(product_id, "product_id")
        Validator(str).validate(xi_workspace_id, "xi_workspace_id")

        resolved_config = self._get_resolved_config(self._get_config, request_options)

        serialized_request = (
            Serializer(
                f"{self._resolve_base_url(resolved_config) or ElevenLabsEnvironment.DEFAULT.url}/v1/reception/products/{{product_id}}",
                [],
                resolved_config,
            )
            .add_header("xi-api-key", self._global_headers.get("xi-api-key"))
            .add_header("xi-workspace-id", xi_workspace_id)
            .add_path("product_id", product_id)
            .serialize()
            .set_method("GET")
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
    def update(
        self,
        product_id: str,
        *,
        xi_workspace_id: str,
        pricing_mode: Optional[PricingMode] = SENTINEL,
        intake_questions: Optional[List[ReceptionIntakeQuestion]] = SENTINEL,
        groups: Optional[List[ReceptionGroupMembership]] = SENTINEL,
        ungrouped_rank: Union[int, None] = SENTINEL,
        name: Optional[str] = SENTINEL,
        description: Optional[str] = SENTINEL,
        price: Union[float, None] = SENTINEL,
        is_active: Optional[bool] = SENTINEL,
        orderable: Optional[bool] = SENTINEL,
        allowed_fulfillment_types: Optional[List[OrderFulfillmentType]] = SENTINEL,
        location_ids: Optional[List[str]] = SENTINEL,
        track_quantity: Optional[bool] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> ReceptionProduct:
        """
        Update a product's catalog fields. Only the fields sent are changed. On-hand quantities are not part of this call; use the stock endpoints.

        Parameters
        ----------
        product_id : str
            ID of the product. Returned when you create one; list them with `GET /v1/reception/products`.

        xi_workspace_id : str
            The customer workspace a reseller's API key acts on.

        pricing_mode : typing.Optional[PricingMode]
            Whether a catalog item's price and duration are known up front.

            - `fixed`: the catalog price and duration apply (the default).
            - `quote`: neither is known until the owner has seen the job. The
              receptionist collects intake answers and files a quote request instead
              of booking a slot or taking an order.

        intake_questions : typing.Optional[typing.Sequence[ReceptionIntakeQuestion]]
            Questions the agent asks before booking or ordering this item. Required for a useful `pricing_mode='quote'` item -- without them a quote request arrives with nothing to price -- but also valid on fixed-price items that need extra detail (current hair color before a dye job, allergies before a treatment).

        groups : typing.Optional[typing.Sequence[ReceptionGroupMembership]]
            Group memberships for this item. Each entry carries the group label and the item's 0-based rank within that group.

        ungrouped_rank : typing.Optional[int]
            Display position among items with no group; `null` sorts last. Change it with the reorder endpoint.

        name : typing.Optional[str]

        description : typing.Optional[str]

        price : typing.Optional[float]
            Price of the product; null for no listed price.

        is_active : typing.Optional[bool]
            False hides the product without deleting it.

        orderable : typing.Optional[bool]
            False keeps the product listed (callers can ask about it) but not orderable.

        allowed_fulfillment_types : typing.Optional[typing.Sequence[OrderFulfillmentType]]
            Fulfillment options customers may choose when ordering this product.

        location_ids : typing.Optional[typing.Sequence[str]]
            Locations where this product is sold; empty list means all locations.

        track_quantity : typing.Optional[bool]
            Whether this product is counted. Switching it only changes the mode: turning it on keeps whatever is already on hand, turning it off drops the counts. Use the stock endpoints to change the amounts themselves.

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
        client.reception.products.update(
            product_id="product_4801jx8k3m5n7p9q2r4s6t8v0w2y",
            xi_workspace_id="xi-workspace-id",
            intake_questions=[
                {
                    "id": "intakeq_4801jx8k3m5n7p9q2r4s6t8v0w2y",
                    "label": "do tempor v"
                }
            ],
        )
        """

        Validator(str).validate(product_id, "product_id")
        Validator(str).validate(xi_workspace_id, "xi_workspace_id")

        resolved_config = self._get_resolved_config(
            self._update_config, request_options
        )

        request_body = build_request_model(
            ReceptionUpdateProductRequestPatch,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "pricing_mode": pricing_mode,
                        "intake_questions": intake_questions,
                        "groups": groups,
                        "ungrouped_rank": ungrouped_rank,
                        "name": name,
                        "description": description,
                        "price": price,
                        "is_active": is_active,
                        "orderable": orderable,
                        "allowed_fulfillment_types": allowed_fulfillment_types,
                        "location_ids": location_ids,
                        "track_quantity": track_quantity,
                    }.items()
                    if v is not SENTINEL
                }
            ),
        )
        Validator(ReceptionUpdateProductRequestPatch).validate(
            request_body, "request_body"
        )
        serialized_request = (
            Serializer(
                f"{self._resolve_base_url(resolved_config) or ElevenLabsEnvironment.DEFAULT.url}/v1/reception/products/{{product_id}}",
                [],
                resolved_config,
            )
            .add_header("xi-api-key", self._global_headers.get("xi-api-key"))
            .add_header("xi-workspace-id", xi_workspace_id)
            .add_path("product_id", product_id)
            .serialize()
            .set_method("PUT")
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
    def delete(
        self,
        product_id: str,
        *,
        xi_workspace_id: str,
        request_options: Optional[RequestOptions] = None,
    ) -> dict:
        """
        Delete a product.

        Parameters
        ----------
        product_id : str
            ID of the product. Returned when you create one; list them with `GET /v1/reception/products`.

        xi_workspace_id : str
            The customer workspace a reseller's API key acts on.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        dict
            Successful Response

        Examples
        --------
        from elevenlabs import ElevenLabs
        from elevenlabs.environment import ElevenLabsEnvironment

        client = ElevenLabs(
            environment=ElevenLabsEnvironment.PRODUCTION,
        )
        client.reception.products.delete(
            product_id="product_4801jx8k3m5n7p9q2r4s6t8v0w2y",
            xi_workspace_id="xi-workspace-id",
        )
        """

        Validator(str).validate(product_id, "product_id")
        Validator(str).validate(xi_workspace_id, "xi_workspace_id")

        resolved_config = self._get_resolved_config(
            self._delete_config, request_options
        )

        serialized_request = (
            Serializer(
                f"{self._resolve_base_url(resolved_config) or ElevenLabsEnvironment.DEFAULT.url}/v1/reception/products/{{product_id}}",
                [],
                resolved_config,
            )
            .add_header("xi-api-key", self._global_headers.get("xi-api-key"))
            .add_header("xi-workspace-id", xi_workspace_id)
            .add_path("product_id", product_id)
            .serialize()
            .set_method("DELETE")
        )

        response, status, _ = self.send_request(serialized_request)
        return _typing_cast(dict, response)


class RawProductsClient:
    """
    Raw-response client for ProductsClient.

    Each method delegates to the matching :class:`ProductsClient` method and wraps the result in
    an ``HttpResponse[T]`` so callers can read ``.data`` alongside ``.status_code`` and
    ``.headers``.
    """

    def __init__(self, client: ProductsClient):
        self._client = client
        self._client_wrapper = client._client_wrapper

    def list(
        self,
        *,
        xi_workspace_id: str,
        group: Union[str, None] = SENTINEL,
        is_active: Union[bool, None] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[List[ReceptionProduct]]:
        data = ProductsClient.list(
            self._client,
            xi_workspace_id=xi_workspace_id,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {"group": group, "is_active": is_active}.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)

    def create(
        self,
        *,
        name: str,
        xi_workspace_id: str,
        pricing_mode: Optional[PricingMode] = SENTINEL,
        intake_questions: Optional[List[ReceptionIntakeQuestion]] = SENTINEL,
        groups: Optional[List[ReceptionGroupMembership]] = SENTINEL,
        ungrouped_rank: Union[int, None] = SENTINEL,
        description: Optional[str] = SENTINEL,
        price: Union[float, None] = SENTINEL,
        is_active: Optional[bool] = SENTINEL,
        orderable: Optional[bool] = SENTINEL,
        allowed_fulfillment_types: Optional[List[OrderFulfillmentType]] = SENTINEL,
        location_ids: Optional[List[str]] = SENTINEL,
        track_quantity: Optional[bool] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[ReceptionProduct]:
        data = ProductsClient.create(
            self._client,
            name=name,
            xi_workspace_id=xi_workspace_id,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "pricing_mode": pricing_mode,
                        "intake_questions": intake_questions,
                        "groups": groups,
                        "ungrouped_rank": ungrouped_rank,
                        "description": description,
                        "price": price,
                        "is_active": is_active,
                        "orderable": orderable,
                        "allowed_fulfillment_types": allowed_fulfillment_types,
                        "location_ids": location_ids,
                        "track_quantity": track_quantity,
                    }.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)

    def get(
        self,
        product_id: str,
        *,
        xi_workspace_id: str,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[ReceptionProduct]:
        data = ProductsClient.get(
            self._client,
            product_id,
            xi_workspace_id=xi_workspace_id,
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)

    def update(
        self,
        product_id: str,
        *,
        xi_workspace_id: str,
        pricing_mode: Optional[PricingMode] = SENTINEL,
        intake_questions: Optional[List[ReceptionIntakeQuestion]] = SENTINEL,
        groups: Optional[List[ReceptionGroupMembership]] = SENTINEL,
        ungrouped_rank: Union[int, None] = SENTINEL,
        name: Optional[str] = SENTINEL,
        description: Optional[str] = SENTINEL,
        price: Union[float, None] = SENTINEL,
        is_active: Optional[bool] = SENTINEL,
        orderable: Optional[bool] = SENTINEL,
        allowed_fulfillment_types: Optional[List[OrderFulfillmentType]] = SENTINEL,
        location_ids: Optional[List[str]] = SENTINEL,
        track_quantity: Optional[bool] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[ReceptionProduct]:
        data = ProductsClient.update(
            self._client,
            product_id,
            xi_workspace_id=xi_workspace_id,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "pricing_mode": pricing_mode,
                        "intake_questions": intake_questions,
                        "groups": groups,
                        "ungrouped_rank": ungrouped_rank,
                        "name": name,
                        "description": description,
                        "price": price,
                        "is_active": is_active,
                        "orderable": orderable,
                        "allowed_fulfillment_types": allowed_fulfillment_types,
                        "location_ids": location_ids,
                        "track_quantity": track_quantity,
                    }.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)

    def delete(
        self,
        product_id: str,
        *,
        xi_workspace_id: str,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[dict]:
        data = ProductsClient.delete(
            self._client,
            product_id,
            xi_workspace_id=xi_workspace_id,
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)


class AsyncProductsClient(ProductsClient):
    """
    Async wrapper for ProductsClient. Mirrors the sync client's endpoints (awaitable) and, for a
    resource with sub-resources, its lazy child accessors (returning the async child clients).
    """

    @property
    def stock(self) -> "_AsyncStockClient":
        """Lazily construct and return the async stock sub-resource client."""
        if self._stock is None:
            from .stock.client import AsyncStockClient

            _child = AsyncStockClient(base_url=self.base_url)
            _child._default_headers = self._default_headers.copy()
            _child._global_headers = self._global_headers
            _child._timeout = self._timeout
            _child._service_config = self._service_config
            _child._update_request_handler()
            self._stock = _child
        return self._stock

    @property
    def with_raw_response(self) -> "AsyncRawProductsClient":  # type: ignore[override]
        """
        Returns an async raw-response client whose methods mirror this resource but return
        ``HttpResponse[T]`` (parsed body plus the raw status code and headers).
        """
        return AsyncRawProductsClient(self)

    def list(  # type: ignore[override]
        self,
        *,
        xi_workspace_id: str,
        group: Union[str, None] = SENTINEL,
        is_active: Union[bool, None] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> Awaitable[List[ReceptionProduct]]:
        """
        List the workspace's products, optionally filtered by group or active state.

        Parameters
        ----------
        xi_workspace_id : str
            The customer workspace a reseller's API key acts on.

        group : typing.Optional[str]
            Only products filed under the group with this label.

        is_active : typing.Optional[bool]
            Only active (`true`) or inactive (`false`) products.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[ReceptionProduct]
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
            await client.reception.products.list(
                xi_workspace_id="xi-workspace-id",
                group="group",
                is_active=False,
            )


        asyncio.run(main())
        """
        return to_async(super().list)(
            xi_workspace_id=xi_workspace_id,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {"group": group, "is_active": is_active}.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )

    def create(  # type: ignore[override]
        self,
        *,
        name: str,
        xi_workspace_id: str,
        pricing_mode: Optional[PricingMode] = SENTINEL,
        intake_questions: Optional[List[ReceptionIntakeQuestion]] = SENTINEL,
        groups: Optional[List[ReceptionGroupMembership]] = SENTINEL,
        ungrouped_rank: Union[int, None] = SENTINEL,
        description: Optional[str] = SENTINEL,
        price: Union[float, None] = SENTINEL,
        is_active: Optional[bool] = SENTINEL,
        orderable: Optional[bool] = SENTINEL,
        allowed_fulfillment_types: Optional[List[OrderFulfillmentType]] = SENTINEL,
        location_ids: Optional[List[str]] = SENTINEL,
        track_quantity: Optional[bool] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> Awaitable[ReceptionProduct]:
        """
        Create a product the receptionist can quote and take orders for. A product created with `track_quantity` starts with nothing on hand; add stock with the stock endpoints.

        Parameters
        ----------
        name : str

        xi_workspace_id : str
            The customer workspace a reseller's API key acts on.

        pricing_mode : typing.Optional[PricingMode]
            Whether a catalog item's price and duration are known up front.

            - `fixed`: the catalog price and duration apply (the default).
            - `quote`: neither is known until the owner has seen the job. The
              receptionist collects intake answers and files a quote request instead
              of booking a slot or taking an order.

        intake_questions : typing.Optional[typing.Sequence[ReceptionIntakeQuestion]]
            Questions the agent asks before booking or ordering this item. Required for a useful `pricing_mode='quote'` item -- without them a quote request arrives with nothing to price -- but also valid on fixed-price items that need extra detail (current hair color before a dye job, allergies before a treatment).

        groups : typing.Optional[typing.Sequence[ReceptionGroupMembership]]
            Group memberships for this item. Each entry carries the group label and the item's 0-based rank within that group.

        ungrouped_rank : typing.Optional[int]
            Display position among items with no group; `null` sorts last. Change it with the reorder endpoint.

        description : typing.Optional[str]

        price : typing.Optional[float]
            Price of the product; null for no listed price.

        is_active : typing.Optional[bool]
            False hides the product without deleting it.

        orderable : typing.Optional[bool]
            False keeps the product listed (callers can ask about it) but not orderable.

        allowed_fulfillment_types : typing.Optional[typing.Sequence[OrderFulfillmentType]]
            Fulfillment options customers may choose when ordering this product.

        location_ids : typing.Optional[typing.Sequence[str]]
            Locations where this product is sold; empty list means all locations.

        track_quantity : typing.Optional[bool]
            Whether this product is counted. A counted product starts with nothing on hand at every location.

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
            await client.reception.products.create(
                xi_workspace_id="xi-workspace-id",
                intake_questions=[
                    {
                        "id": "intakeq_4801jx8k3m5n7p9q2r4s6t8v0w2y",
                        "label": "do tempor v"
                    }
                ],
                name="proident eiusm",
            )


        asyncio.run(main())
        """
        return to_async(super().create)(
            name=name,
            xi_workspace_id=xi_workspace_id,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "pricing_mode": pricing_mode,
                        "intake_questions": intake_questions,
                        "groups": groups,
                        "ungrouped_rank": ungrouped_rank,
                        "description": description,
                        "price": price,
                        "is_active": is_active,
                        "orderable": orderable,
                        "allowed_fulfillment_types": allowed_fulfillment_types,
                        "location_ids": location_ids,
                        "track_quantity": track_quantity,
                    }.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )

    def get(  # type: ignore[override]
        self,
        product_id: str,
        *,
        xi_workspace_id: str,
        request_options: Optional[RequestOptions] = None,
    ) -> Awaitable[ReceptionProduct]:
        """
        Get a product by ID.

        Parameters
        ----------
        product_id : str
            ID of the product. Returned when you create one; list them with `GET /v1/reception/products`.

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
            await client.reception.products.get(
                product_id="product_4801jx8k3m5n7p9q2r4s6t8v0w2y",
                xi_workspace_id="xi-workspace-id",
            )


        asyncio.run(main())
        """
        return to_async(super().get)(
            product_id, xi_workspace_id=xi_workspace_id, request_options=request_options
        )

    def update(  # type: ignore[override]
        self,
        product_id: str,
        *,
        xi_workspace_id: str,
        pricing_mode: Optional[PricingMode] = SENTINEL,
        intake_questions: Optional[List[ReceptionIntakeQuestion]] = SENTINEL,
        groups: Optional[List[ReceptionGroupMembership]] = SENTINEL,
        ungrouped_rank: Union[int, None] = SENTINEL,
        name: Optional[str] = SENTINEL,
        description: Optional[str] = SENTINEL,
        price: Union[float, None] = SENTINEL,
        is_active: Optional[bool] = SENTINEL,
        orderable: Optional[bool] = SENTINEL,
        allowed_fulfillment_types: Optional[List[OrderFulfillmentType]] = SENTINEL,
        location_ids: Optional[List[str]] = SENTINEL,
        track_quantity: Optional[bool] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> Awaitable[ReceptionProduct]:
        """
        Update a product's catalog fields. Only the fields sent are changed. On-hand quantities are not part of this call; use the stock endpoints.

        Parameters
        ----------
        product_id : str
            ID of the product. Returned when you create one; list them with `GET /v1/reception/products`.

        xi_workspace_id : str
            The customer workspace a reseller's API key acts on.

        pricing_mode : typing.Optional[PricingMode]
            Whether a catalog item's price and duration are known up front.

            - `fixed`: the catalog price and duration apply (the default).
            - `quote`: neither is known until the owner has seen the job. The
              receptionist collects intake answers and files a quote request instead
              of booking a slot or taking an order.

        intake_questions : typing.Optional[typing.Sequence[ReceptionIntakeQuestion]]
            Questions the agent asks before booking or ordering this item. Required for a useful `pricing_mode='quote'` item -- without them a quote request arrives with nothing to price -- but also valid on fixed-price items that need extra detail (current hair color before a dye job, allergies before a treatment).

        groups : typing.Optional[typing.Sequence[ReceptionGroupMembership]]
            Group memberships for this item. Each entry carries the group label and the item's 0-based rank within that group.

        ungrouped_rank : typing.Optional[int]
            Display position among items with no group; `null` sorts last. Change it with the reorder endpoint.

        name : typing.Optional[str]

        description : typing.Optional[str]

        price : typing.Optional[float]
            Price of the product; null for no listed price.

        is_active : typing.Optional[bool]
            False hides the product without deleting it.

        orderable : typing.Optional[bool]
            False keeps the product listed (callers can ask about it) but not orderable.

        allowed_fulfillment_types : typing.Optional[typing.Sequence[OrderFulfillmentType]]
            Fulfillment options customers may choose when ordering this product.

        location_ids : typing.Optional[typing.Sequence[str]]
            Locations where this product is sold; empty list means all locations.

        track_quantity : typing.Optional[bool]
            Whether this product is counted. Switching it only changes the mode: turning it on keeps whatever is already on hand, turning it off drops the counts. Use the stock endpoints to change the amounts themselves.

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
            await client.reception.products.update(
                product_id="product_4801jx8k3m5n7p9q2r4s6t8v0w2y",
                xi_workspace_id="xi-workspace-id",
                intake_questions=[
                    {
                        "id": "intakeq_4801jx8k3m5n7p9q2r4s6t8v0w2y",
                        "label": "do tempor v"
                    }
                ],
            )


        asyncio.run(main())
        """
        return to_async(super().update)(
            product_id,
            xi_workspace_id=xi_workspace_id,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "pricing_mode": pricing_mode,
                        "intake_questions": intake_questions,
                        "groups": groups,
                        "ungrouped_rank": ungrouped_rank,
                        "name": name,
                        "description": description,
                        "price": price,
                        "is_active": is_active,
                        "orderable": orderable,
                        "allowed_fulfillment_types": allowed_fulfillment_types,
                        "location_ids": location_ids,
                        "track_quantity": track_quantity,
                    }.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )

    def delete(  # type: ignore[override]
        self,
        product_id: str,
        *,
        xi_workspace_id: str,
        request_options: Optional[RequestOptions] = None,
    ) -> Awaitable[dict]:
        """
        Delete a product.

        Parameters
        ----------
        product_id : str
            ID of the product. Returned when you create one; list them with `GET /v1/reception/products`.

        xi_workspace_id : str
            The customer workspace a reseller's API key acts on.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        dict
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
            await client.reception.products.delete(
                product_id="product_4801jx8k3m5n7p9q2r4s6t8v0w2y",
                xi_workspace_id="xi-workspace-id",
            )


        asyncio.run(main())
        """
        return to_async(super().delete)(
            product_id, xi_workspace_id=xi_workspace_id, request_options=request_options
        )


class AsyncRawProductsClient:
    """
    Async raw-response client for AsyncProductsClient.
    """

    def __init__(self, client: AsyncProductsClient):
        self._client = client
        self._client_wrapper = client._client_wrapper

    async def list(
        self,
        *,
        xi_workspace_id: str,
        group: Union[str, None] = SENTINEL,
        is_active: Union[bool, None] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[List[ReceptionProduct]]:
        data = await AsyncProductsClient.list(
            self._client,
            xi_workspace_id=xi_workspace_id,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {"group": group, "is_active": is_active}.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)

    async def create(
        self,
        *,
        name: str,
        xi_workspace_id: str,
        pricing_mode: Optional[PricingMode] = SENTINEL,
        intake_questions: Optional[List[ReceptionIntakeQuestion]] = SENTINEL,
        groups: Optional[List[ReceptionGroupMembership]] = SENTINEL,
        ungrouped_rank: Union[int, None] = SENTINEL,
        description: Optional[str] = SENTINEL,
        price: Union[float, None] = SENTINEL,
        is_active: Optional[bool] = SENTINEL,
        orderable: Optional[bool] = SENTINEL,
        allowed_fulfillment_types: Optional[List[OrderFulfillmentType]] = SENTINEL,
        location_ids: Optional[List[str]] = SENTINEL,
        track_quantity: Optional[bool] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[ReceptionProduct]:
        data = await AsyncProductsClient.create(
            self._client,
            name=name,
            xi_workspace_id=xi_workspace_id,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "pricing_mode": pricing_mode,
                        "intake_questions": intake_questions,
                        "groups": groups,
                        "ungrouped_rank": ungrouped_rank,
                        "description": description,
                        "price": price,
                        "is_active": is_active,
                        "orderable": orderable,
                        "allowed_fulfillment_types": allowed_fulfillment_types,
                        "location_ids": location_ids,
                        "track_quantity": track_quantity,
                    }.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)

    async def get(
        self,
        product_id: str,
        *,
        xi_workspace_id: str,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[ReceptionProduct]:
        data = await AsyncProductsClient.get(
            self._client,
            product_id,
            xi_workspace_id=xi_workspace_id,
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)

    async def update(
        self,
        product_id: str,
        *,
        xi_workspace_id: str,
        pricing_mode: Optional[PricingMode] = SENTINEL,
        intake_questions: Optional[List[ReceptionIntakeQuestion]] = SENTINEL,
        groups: Optional[List[ReceptionGroupMembership]] = SENTINEL,
        ungrouped_rank: Union[int, None] = SENTINEL,
        name: Optional[str] = SENTINEL,
        description: Optional[str] = SENTINEL,
        price: Union[float, None] = SENTINEL,
        is_active: Optional[bool] = SENTINEL,
        orderable: Optional[bool] = SENTINEL,
        allowed_fulfillment_types: Optional[List[OrderFulfillmentType]] = SENTINEL,
        location_ids: Optional[List[str]] = SENTINEL,
        track_quantity: Optional[bool] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[ReceptionProduct]:
        data = await AsyncProductsClient.update(
            self._client,
            product_id,
            xi_workspace_id=xi_workspace_id,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "pricing_mode": pricing_mode,
                        "intake_questions": intake_questions,
                        "groups": groups,
                        "ungrouped_rank": ungrouped_rank,
                        "name": name,
                        "description": description,
                        "price": price,
                        "is_active": is_active,
                        "orderable": orderable,
                        "allowed_fulfillment_types": allowed_fulfillment_types,
                        "location_ids": location_ids,
                        "track_quantity": track_quantity,
                    }.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)

    async def delete(
        self,
        product_id: str,
        *,
        xi_workspace_id: str,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[dict]:
        data = await AsyncProductsClient.delete(
            self._client,
            product_id,
            xi_workspace_id=xi_workspace_id,
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)
