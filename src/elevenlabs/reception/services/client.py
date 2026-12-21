from typing import Any, Optional, cast as _typing_cast, List, Union
from ...services.utils.validator import Validator
from ...services.utils.base_service import BaseService
from ...types.utils.sentinel import SENTINEL
from ...types.utils.cast_models import cast_models
from ...types.utils.base_model import construct_lenient
from ...types.utils.base_model import build_request_model
from ...types import (
    HttpValidationError,
    PricingMode,
    ReceptionAddOn,
    ReceptionConfirmServiceUpdateRequest,
    ReceptionCreateServiceRequest,
    ReceptionGroupMembership,
    ReceptionIntakeQuestion,
    ReceptionService,
    ReceptionServiceKind,
    ReceptionServicePromotion,
    ReceptionServiceUpdateResponse,
    ReceptionServiceVariant,
    ReceptionUpdateServiceRequestPatch,
    ServiceLocationType,
)
from ...net.transport.serializer import Serializer
from ...net.transport.http_response import HttpResponse
from ...net.sdk_config import should_validate_response
from ...net.sdk_config import SdkConfig
from ...net.environment.environment import ElevenLabsEnvironment
from ...core.request_options import RequestOptions
from ...services.async_.utils.to_async import to_async
from typing import Awaitable


class ServicesClient(BaseService):
    """
    Fern-style resource client for ServicesClient.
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
        self._update_config: SdkConfig = {}
        self._delete_config: SdkConfig = {}
        self._confirm_update_config: SdkConfig = {}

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

    def set_confirm_update_config(self, config: SdkConfig):
        """
        Sets method-level configuration for confirm_update.

        :param SdkConfig config: Configuration dictionary to override service-level defaults.
        :return: The service instance for method chaining.
        """
        self._confirm_update_config = config
        return self

    @property
    def with_raw_response(self) -> "RawServicesClient":
        """
        Returns a raw-response client whose methods mirror this resource but return
        ``HttpResponse[T]`` (parsed body plus the raw status code and headers) instead of
        the bare deserialized body.
        """
        return RawServicesClient(self)

    @cast_models
    def list(
        self,
        *,
        xi_workspace_id: str,
        staff_id: Union[str, None] = SENTINEL,
        asset_id: Union[str, None] = SENTINEL,
        is_active: Union[bool, None] = SENTINEL,
        kind: Union[ReceptionServiceKind, None] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> List[ReceptionService]:
        """
        Get all services for the current workspace with optional filters

        Parameters
        ----------
        xi_workspace_id : str
            The customer workspace a reseller's API key acts on.

        staff_id : typing.Optional[str]
            Only services this staff member performs.

        asset_id : typing.Optional[str]
            Only services that book this asset.

        is_active : typing.Optional[bool]
            Only active (`true`) or inactive (`false`) services.

        kind : typing.Optional[ReceptionServiceKind]
            Only services of this kind.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[ReceptionService]
            Successful Response

        Examples
        --------
        from elevenlabs import ElevenLabs
        from elevenlabs.environment import ElevenLabsEnvironment
        from elevenlabs.types import ReceptionServiceKind

        client = ElevenLabs(
            environment=ElevenLabsEnvironment.PRODUCTION,
        )
        client.reception.services.list(
            xi_workspace_id="xi-workspace-id",
            staff_id="staff_id",
            asset_id="asset_id",
            is_active=True,
            kind="classic",
        )
        """

        Validator(str).validate(xi_workspace_id, "xi_workspace_id")
        Validator(str).is_optional().is_nullable().validate(staff_id, "staff_id")
        Validator(str).is_optional().is_nullable().validate(asset_id, "asset_id")
        Validator(bool).is_optional().is_nullable().validate(is_active, "is_active")
        Validator(ReceptionServiceKind).is_optional().is_nullable().validate(
            kind, "kind"
        )

        resolved_config = self._get_resolved_config(self._list_config, request_options)

        serialized_request = (
            Serializer(
                f"{self._resolve_base_url(resolved_config) or ElevenLabsEnvironment.DEFAULT.url}/v1/reception/services",
                [],
                resolved_config,
            )
            .add_header("xi-api-key", self._global_headers.get("xi-api-key"))
            .add_header("xi-workspace-id", xi_workspace_id)
            .add_query("staff_id", staff_id)
            .add_query("asset_id", asset_id)
            .add_query("is_active", is_active)
            .add_query("kind", kind)
            .serialize()
            .set_method("GET")
        )

        response, status, _ = self.send_request(serialized_request)
        return _typing_cast(
            List[ReceptionService],
            (
                [
                    ReceptionService.model_validate(item)
                    for item in (response if isinstance(response, list) else [])
                ]
                if should_validate_response(resolved_config)
                else construct_lenient(
                    List[ReceptionService],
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
        variants: Optional[List[ReceptionServiceVariant]] = SENTINEL,
        kind: Optional[ReceptionServiceKind] = SENTINEL,
        buffer_minutes: Optional[int] = SENTINEL,
        service_location: Optional[ServiceLocationType] = SENTINEL,
        add_ons: Optional[List[ReceptionAddOn]] = SENTINEL,
        max_participants: Union[int, None] = SENTINEL,
        capacity: Union[int, None] = SENTINEL,
        is_active: Optional[bool] = SENTINEL,
        any_staff_member: Optional[bool] = SENTINEL,
        staff_ids: Optional[List[str]] = SENTINEL,
        asset_ids: Optional[List[str]] = SENTINEL,
        advance_booking_minutes: Optional[int] = SENTINEL,
        location_ids: Optional[List[str]] = SENTINEL,
        display_on_booking_page: Optional[bool] = SENTINEL,
        travel_minutes: Optional[int] = SENTINEL,
        travel_before: Optional[bool] = SENTINEL,
        travel_after: Optional[bool] = SENTINEL,
        promotions: Optional[List[ReceptionServicePromotion]] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> ReceptionService:
        """
        Create a new service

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

        variants : typing.Optional[typing.Sequence[ReceptionServiceVariant]]
            Bookable options for this service. Always non-empty; `variants[0]` is the default option shown when callers don't pick a specific variant. Each entry has its own duration and (optional) price, and uniqueness is keyed by duration.

        kind : typing.Optional[ReceptionServiceKind]
            What a service books.

            - `classic`: a staff-delivered service (haircut, consultation, massage, ...).
            - `rental`: an asset reservation (court, room, equipment).
            - `group`: seats in a multi-participant session (class, workshop, tour).

        buffer_minutes : typing.Optional[int]
            Turnover/cleanup time reserved after each booking. Applies to every service kind; default 0 means no buffer.

        service_location : typing.Optional[ServiceLocationType]
            Where a classic service is delivered.

        add_ons : typing.Optional[typing.Sequence[ReceptionAddOn]]
            Optional extras that can be added to a booking of this service.

        max_participants : typing.Optional[int]
            Capacity for `kind='group'`: how many seats a single session can sell across all registrations. Must be null for classic and rental services (those are always exclusive to one client per booking).

        capacity : typing.Optional[int]
            Not used to limit bookings; set `max_participants` on group services instead.

        is_active : typing.Optional[bool]
            Whether the service is offered; inactive services can't be booked.

        any_staff_member : typing.Optional[bool]
            Whether any staff member can deliver the service. When false, only the staff in `staff_ids` can. Ignored for rentals.

        staff_ids : typing.Optional[typing.Sequence[str]]
            Staff assigned to this service; must be empty for kind='rental'.

        asset_ids : typing.Optional[typing.Sequence[str]]
            Assets, such as rooms or equipment, this service can be booked on.

        advance_booking_minutes : typing.Optional[int]
            How far into the future customer-facing channels (public booking page, voice agent) may book this service. Applies to every kind.

        location_ids : typing.Optional[typing.Sequence[str]]
            Locations where this service is offered; empty list means all locations.

        display_on_booking_page : typing.Optional[bool]
            Whether the service is listed on the public booking page.

        travel_minutes : typing.Optional[int]
            Travel time in minutes added before/after appointments for customer-location services. Blocks the staff member's calendar but is not visible to the customer. Ignored when `service_location='business'`.

        travel_before : typing.Optional[bool]
            Add travel time before the appointment (outbound trip).

        travel_after : typing.Optional[bool]
            Add travel time after the appointment (return trip).

        promotions : typing.Optional[typing.Sequence[ReceptionServicePromotion]]
            Time-bound discounts applicable to this service or specific variants.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ReceptionService
            Successful Response

        Examples
        --------
        from elevenlabs import ElevenLabs
        from elevenlabs.environment import ElevenLabsEnvironment

        client = ElevenLabs(
            environment=ElevenLabsEnvironment.PRODUCTION,
        )
        client.reception.services.create(
            xi_workspace_id="xi-workspace-id",
            intake_questions=[
                {
                    "id": "intakeq_4801jx8k3m5n7p9q2r4s6t8v0w2y",
                    "label": "do tempor v"
                }
            ],
            name="incididunt",
            variants=[
                {
                    "id": "variant_4801jx8k3m5n7p9q2r4s6t8v0w2y",
                    "duration_minutes": 60
                }
            ],
            buffer_minutes=15,
            add_ons=[
                {
                    "id": "addon_4801jx8k3m5n7p9q2r4s6t8v0w2y",
                    "name": "consequ",
                    "add_duration_minutes": 10,
                    "add_price": 5
                }
            ],
            advance_booking_minutes=10080,
            travel_minutes=15,
            promotions=[
                {
                    "id": "promo_4801jx8k3m5n7p9q2r4s6t8v0w2y",
                    "name": "occaecat",
                    "promotional_price": 35,
                    "start_date": "2026-12-01",
                    "end_date": "2026-12-31"
                }
            ],
        )
        """

        Validator(str).validate(xi_workspace_id, "xi_workspace_id")

        resolved_config = self._get_resolved_config(
            self._create_config, request_options
        )

        request_body = build_request_model(
            ReceptionCreateServiceRequest,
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
                        "variants": variants,
                        "kind": kind,
                        "buffer_minutes": buffer_minutes,
                        "service_location": service_location,
                        "add_ons": add_ons,
                        "max_participants": max_participants,
                        "capacity": capacity,
                        "is_active": is_active,
                        "any_staff_member": any_staff_member,
                        "staff_ids": staff_ids,
                        "asset_ids": asset_ids,
                        "advance_booking_minutes": advance_booking_minutes,
                        "location_ids": location_ids,
                        "display_on_booking_page": display_on_booking_page,
                        "travel_minutes": travel_minutes,
                        "travel_before": travel_before,
                        "travel_after": travel_after,
                        "promotions": promotions,
                    }.items()
                    if v is not SENTINEL
                }
            ),
        )
        Validator(ReceptionCreateServiceRequest).validate(request_body, "request_body")
        serialized_request = (
            Serializer(
                f"{self._resolve_base_url(resolved_config) or ElevenLabsEnvironment.DEFAULT.url}/v1/reception/services",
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
            ReceptionService,
            (
                None
                if response in (b"", "")
                else (
                    ReceptionService.model_validate(response)
                    if should_validate_response(resolved_config)
                    else construct_lenient(ReceptionService, response)
                )
            ),
        )

    @cast_models
    def get(
        self,
        service_id: str,
        *,
        xi_workspace_id: str,
        request_options: Optional[RequestOptions] = None,
    ) -> ReceptionService:
        """
        Get a specific service by ID

        Parameters
        ----------
        service_id : str
            ID of the service. Returned when you create one; list them with `GET /v1/reception/services`.

        xi_workspace_id : str
            The customer workspace a reseller's API key acts on.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ReceptionService
            Successful Response

        Examples
        --------
        from elevenlabs import ElevenLabs
        from elevenlabs.environment import ElevenLabsEnvironment

        client = ElevenLabs(
            environment=ElevenLabsEnvironment.PRODUCTION,
        )
        client.reception.services.get(
            service_id="service_4801jx8k3m5n7p9q2r4s6t8v0w2y",
            xi_workspace_id="xi-workspace-id",
        )
        """

        Validator(str).validate(service_id, "service_id")
        Validator(str).validate(xi_workspace_id, "xi_workspace_id")

        resolved_config = self._get_resolved_config(self._get_config, request_options)

        serialized_request = (
            Serializer(
                f"{self._resolve_base_url(resolved_config) or ElevenLabsEnvironment.DEFAULT.url}/v1/reception/services/{{service_id}}",
                [],
                resolved_config,
            )
            .add_header("xi-api-key", self._global_headers.get("xi-api-key"))
            .add_header("xi-workspace-id", xi_workspace_id)
            .add_path("service_id", service_id)
            .serialize()
            .set_method("GET")
        )

        response, status, _ = self.send_request(serialized_request)
        return _typing_cast(
            ReceptionService,
            (
                None
                if response in (b"", "")
                else (
                    ReceptionService.model_validate(response)
                    if should_validate_response(resolved_config)
                    else construct_lenient(ReceptionService, response)
                )
            ),
        )

    @cast_models
    def update(
        self,
        service_id: str,
        *,
        xi_workspace_id: str,
        pricing_mode: Optional[PricingMode] = SENTINEL,
        intake_questions: Optional[List[ReceptionIntakeQuestion]] = SENTINEL,
        groups: Optional[List[ReceptionGroupMembership]] = SENTINEL,
        ungrouped_rank: Union[int, None] = SENTINEL,
        name: Optional[str] = SENTINEL,
        description: Optional[str] = SENTINEL,
        variants: Optional[List[ReceptionServiceVariant]] = SENTINEL,
        kind: Optional[ReceptionServiceKind] = SENTINEL,
        buffer_minutes: Optional[int] = SENTINEL,
        service_location: Optional[ServiceLocationType] = SENTINEL,
        add_ons: Optional[List[ReceptionAddOn]] = SENTINEL,
        max_participants: Union[int, None] = SENTINEL,
        capacity: Union[int, None] = SENTINEL,
        is_active: Optional[bool] = SENTINEL,
        any_staff_member: Optional[bool] = SENTINEL,
        staff_ids: Optional[List[str]] = SENTINEL,
        asset_ids: Optional[List[str]] = SENTINEL,
        advance_booking_minutes: Optional[int] = SENTINEL,
        location_ids: Optional[List[str]] = SENTINEL,
        display_on_booking_page: Optional[bool] = SENTINEL,
        travel_minutes: Optional[int] = SENTINEL,
        travel_before: Optional[bool] = SENTINEL,
        travel_after: Optional[bool] = SENTINEL,
        promotions: Optional[List[ReceptionServicePromotion]] = SENTINEL,
        duration_minutes: Union[int, None] = SENTINEL,
        price: Union[float, None] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> ReceptionServiceUpdateResponse:
        """
        Update an existing service. Only the fields sent are changed.

        Parameters
        ----------
        service_id : str
            ID of the service. Returned when you create one; list them with `GET /v1/reception/services`.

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

        variants : typing.Optional[typing.Sequence[ReceptionServiceVariant]]
            Bookable options for this service. Always non-empty; `variants[0]` is the default option shown when callers don't pick a specific variant. Each entry has its own duration and (optional) price, and uniqueness is keyed by duration.

        kind : typing.Optional[ReceptionServiceKind]
            What a service books.

            - `classic`: a staff-delivered service (haircut, consultation, massage, ...).
            - `rental`: an asset reservation (court, room, equipment).
            - `group`: seats in a multi-participant session (class, workshop, tour).

        buffer_minutes : typing.Optional[int]
            Turnover/cleanup time reserved after each booking. Applies to every service kind; default 0 means no buffer.

        service_location : typing.Optional[ServiceLocationType]
            Where a classic service is delivered.

        add_ons : typing.Optional[typing.Sequence[ReceptionAddOn]]
            Optional extras that can be added to a booking of this service.

        max_participants : typing.Optional[int]
            Capacity for `kind='group'`: how many seats a single session can sell across all registrations. Must be null for classic and rental services (those are always exclusive to one client per booking).

        capacity : typing.Optional[int]
            Not used to limit bookings; set `max_participants` on group services instead.

        is_active : typing.Optional[bool]
            Whether the service is offered; inactive services can't be booked.

        any_staff_member : typing.Optional[bool]
            Whether any staff member can deliver the service. When false, only the staff in `staff_ids` can. Ignored for rentals.

        staff_ids : typing.Optional[typing.Sequence[str]]
            Staff assigned to this service; must be empty for kind='rental'.

        asset_ids : typing.Optional[typing.Sequence[str]]
            Assets, such as rooms or equipment, this service can be booked on.

        advance_booking_minutes : typing.Optional[int]
            How far into the future customer-facing channels (public booking page, voice agent) may book this service. Applies to every kind.

        location_ids : typing.Optional[typing.Sequence[str]]
            Locations where this service is offered; empty list means all locations.

        display_on_booking_page : typing.Optional[bool]
            Whether the service is listed on the public booking page.

        travel_minutes : typing.Optional[int]
            Travel time in minutes added before/after appointments for customer-location services. Blocks the staff member's calendar but is not visible to the customer. Ignored when `service_location='business'`.

        travel_before : typing.Optional[bool]
            Add travel time before the appointment (outbound trip).

        travel_after : typing.Optional[bool]
            Add travel time after the appointment (return trip).

        promotions : typing.Optional[typing.Sequence[ReceptionServicePromotion]]
            Time-bound discounts applicable to this service or specific variants.

        duration_minutes : typing.Optional[int]
            Sets the first variant's duration. Ignored when `variants` is sent.

        price : typing.Optional[float]
            Sets the first variant's price. Ignored when `variants` is sent.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ReceptionServiceUpdateResponse
            Successful Response

        Examples
        --------
        from elevenlabs import ElevenLabs
        from elevenlabs.environment import ElevenLabsEnvironment

        client = ElevenLabs(
            environment=ElevenLabsEnvironment.PRODUCTION,
        )
        client.reception.services.update(
            service_id="service_4801jx8k3m5n7p9q2r4s6t8v0w2y",
            xi_workspace_id="xi-workspace-id",
            intake_questions=[
                {
                    "id": "intakeq_4801jx8k3m5n7p9q2r4s6t8v0w2y",
                    "label": "do tempor v"
                }
            ],
            variants=[
                {
                    "id": "variant_4801jx8k3m5n7p9q2r4s6t8v0w2y",
                    "duration_minutes": 60
                }
            ],
            buffer_minutes=15,
            add_ons=[
                {
                    "id": "addon_4801jx8k3m5n7p9q2r4s6t8v0w2y",
                    "name": "consequ",
                    "add_duration_minutes": 10,
                    "add_price": 5
                }
            ],
            advance_booking_minutes=10080,
            travel_minutes=15,
            promotions=[
                {
                    "id": "promo_4801jx8k3m5n7p9q2r4s6t8v0w2y",
                    "name": "occaecat",
                    "promotional_price": 35,
                    "start_date": "2026-12-01",
                    "end_date": "2026-12-31"
                }
            ],
        )
        """

        Validator(str).validate(service_id, "service_id")
        Validator(str).validate(xi_workspace_id, "xi_workspace_id")

        resolved_config = self._get_resolved_config(
            self._update_config, request_options
        )

        request_body = build_request_model(
            ReceptionUpdateServiceRequestPatch,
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
                        "variants": variants,
                        "kind": kind,
                        "buffer_minutes": buffer_minutes,
                        "service_location": service_location,
                        "add_ons": add_ons,
                        "max_participants": max_participants,
                        "capacity": capacity,
                        "is_active": is_active,
                        "any_staff_member": any_staff_member,
                        "staff_ids": staff_ids,
                        "asset_ids": asset_ids,
                        "advance_booking_minutes": advance_booking_minutes,
                        "location_ids": location_ids,
                        "display_on_booking_page": display_on_booking_page,
                        "travel_minutes": travel_minutes,
                        "travel_before": travel_before,
                        "travel_after": travel_after,
                        "promotions": promotions,
                        "duration_minutes": duration_minutes,
                        "price": price,
                    }.items()
                    if v is not SENTINEL
                }
            ),
        )
        Validator(ReceptionUpdateServiceRequestPatch).validate(
            request_body, "request_body"
        )
        serialized_request = (
            Serializer(
                f"{self._resolve_base_url(resolved_config) or ElevenLabsEnvironment.DEFAULT.url}/v1/reception/services/{{service_id}}",
                [],
                resolved_config,
            )
            .add_header("xi-api-key", self._global_headers.get("xi-api-key"))
            .add_header("xi-workspace-id", xi_workspace_id)
            .add_path("service_id", service_id)
            .serialize()
            .set_method("PUT")
            .set_body(request_body)
        )

        response, status, _ = self.send_request(serialized_request)
        return _typing_cast(
            ReceptionServiceUpdateResponse,
            (
                None
                if response in (b"", "")
                else (
                    ReceptionServiceUpdateResponse.model_validate(response)
                    if should_validate_response(resolved_config)
                    else construct_lenient(ReceptionServiceUpdateResponse, response)
                )
            ),
        )

    @cast_models
    def delete(
        self,
        service_id: str,
        *,
        xi_workspace_id: str,
        request_options: Optional[RequestOptions] = None,
    ) -> dict:
        """
        Delete a service

        Parameters
        ----------
        service_id : str
            ID of the service. Returned when you create one; list them with `GET /v1/reception/services`.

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
        client.reception.services.delete(
            service_id="service_4801jx8k3m5n7p9q2r4s6t8v0w2y",
            xi_workspace_id="xi-workspace-id",
        )
        """

        Validator(str).validate(service_id, "service_id")
        Validator(str).validate(xi_workspace_id, "xi_workspace_id")

        resolved_config = self._get_resolved_config(
            self._delete_config, request_options
        )

        serialized_request = (
            Serializer(
                f"{self._resolve_base_url(resolved_config) or ElevenLabsEnvironment.DEFAULT.url}/v1/reception/services/{{service_id}}",
                [],
                resolved_config,
            )
            .add_header("xi-api-key", self._global_headers.get("xi-api-key"))
            .add_header("xi-workspace-id", xi_workspace_id)
            .add_path("service_id", service_id)
            .serialize()
            .set_method("DELETE")
        )

        response, status, _ = self.send_request(serialized_request)
        return _typing_cast(dict, response)

    @cast_models
    def confirm_update(
        self,
        service_id: str,
        *,
        xi_workspace_id: str,
        pricing_mode: Optional[PricingMode] = SENTINEL,
        intake_questions: Optional[List[ReceptionIntakeQuestion]] = SENTINEL,
        groups: Optional[List[ReceptionGroupMembership]] = SENTINEL,
        ungrouped_rank: Union[int, None] = SENTINEL,
        name: Optional[str] = SENTINEL,
        description: Optional[str] = SENTINEL,
        variants: Optional[List[ReceptionServiceVariant]] = SENTINEL,
        kind: Optional[ReceptionServiceKind] = SENTINEL,
        buffer_minutes: Optional[int] = SENTINEL,
        service_location: Optional[ServiceLocationType] = SENTINEL,
        add_ons: Optional[List[ReceptionAddOn]] = SENTINEL,
        max_participants: Union[int, None] = SENTINEL,
        capacity: Union[int, None] = SENTINEL,
        is_active: Optional[bool] = SENTINEL,
        any_staff_member: Optional[bool] = SENTINEL,
        staff_ids: Optional[List[str]] = SENTINEL,
        asset_ids: Optional[List[str]] = SENTINEL,
        advance_booking_minutes: Optional[int] = SENTINEL,
        location_ids: Optional[List[str]] = SENTINEL,
        display_on_booking_page: Optional[bool] = SENTINEL,
        travel_minutes: Optional[int] = SENTINEL,
        travel_before: Optional[bool] = SENTINEL,
        travel_after: Optional[bool] = SENTINEL,
        promotions: Optional[List[ReceptionServicePromotion]] = SENTINEL,
        duration_minutes: Union[int, None] = SENTINEL,
        price: Union[float, None] = SENTINEL,
        reprice: Union[bool, None] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> ReceptionServiceUpdateResponse:
        """
        Save a service update that changes the price of existing bookings. Optionally reprice future bookings.

        Parameters
        ----------
        service_id : str
            ID of the service. Returned when you create one; list them with `GET /v1/reception/services`.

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

        variants : typing.Optional[typing.Sequence[ReceptionServiceVariant]]
            Bookable options for this service. Always non-empty; `variants[0]` is the default option shown when callers don't pick a specific variant. Each entry has its own duration and (optional) price, and uniqueness is keyed by duration.

        kind : typing.Optional[ReceptionServiceKind]
            What a service books.

            - `classic`: a staff-delivered service (haircut, consultation, massage, ...).
            - `rental`: an asset reservation (court, room, equipment).
            - `group`: seats in a multi-participant session (class, workshop, tour).

        buffer_minutes : typing.Optional[int]
            Turnover/cleanup time reserved after each booking. Applies to every service kind; default 0 means no buffer.

        service_location : typing.Optional[ServiceLocationType]
            Where a classic service is delivered.

        add_ons : typing.Optional[typing.Sequence[ReceptionAddOn]]
            Optional extras that can be added to a booking of this service.

        max_participants : typing.Optional[int]
            Capacity for `kind='group'`: how many seats a single session can sell across all registrations. Must be null for classic and rental services (those are always exclusive to one client per booking).

        capacity : typing.Optional[int]
            Not used to limit bookings; set `max_participants` on group services instead.

        is_active : typing.Optional[bool]
            Whether the service is offered; inactive services can't be booked.

        any_staff_member : typing.Optional[bool]
            Whether any staff member can deliver the service. When false, only the staff in `staff_ids` can. Ignored for rentals.

        staff_ids : typing.Optional[typing.Sequence[str]]
            Staff assigned to this service; must be empty for kind='rental'.

        asset_ids : typing.Optional[typing.Sequence[str]]
            Assets, such as rooms or equipment, this service can be booked on.

        advance_booking_minutes : typing.Optional[int]
            How far into the future customer-facing channels (public booking page, voice agent) may book this service. Applies to every kind.

        location_ids : typing.Optional[typing.Sequence[str]]
            Locations where this service is offered; empty list means all locations.

        display_on_booking_page : typing.Optional[bool]
            Whether the service is listed on the public booking page.

        travel_minutes : typing.Optional[int]
            Travel time in minutes added before/after appointments for customer-location services. Blocks the staff member's calendar but is not visible to the customer. Ignored when `service_location='business'`.

        travel_before : typing.Optional[bool]
            Add travel time before the appointment (outbound trip).

        travel_after : typing.Optional[bool]
            Add travel time after the appointment (return trip).

        promotions : typing.Optional[typing.Sequence[ReceptionServicePromotion]]
            Time-bound discounts applicable to this service or specific variants.

        duration_minutes : typing.Optional[int]
            Sets the first variant's duration. Ignored when `variants` is sent.

        price : typing.Optional[float]
            Sets the first variant's price. Ignored when `variants` is sent.

        reprice : typing.Optional[bool]
            Also update the price on the service's future bookings.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ReceptionServiceUpdateResponse
            Successful Response

        Examples
        --------
        from elevenlabs import ElevenLabs
        from elevenlabs.environment import ElevenLabsEnvironment

        client = ElevenLabs(
            environment=ElevenLabsEnvironment.PRODUCTION,
        )
        client.reception.services.confirm_update(
            service_id="service_4801jx8k3m5n7p9q2r4s6t8v0w2y",
            xi_workspace_id="xi-workspace-id",
            reprice=True,
            intake_questions=[
                {
                    "id": "intakeq_4801jx8k3m5n7p9q2r4s6t8v0w2y",
                    "label": "do tempor v"
                }
            ],
            variants=[
                {
                    "id": "variant_4801jx8k3m5n7p9q2r4s6t8v0w2y",
                    "duration_minutes": 60
                }
            ],
            buffer_minutes=15,
            add_ons=[
                {
                    "id": "addon_4801jx8k3m5n7p9q2r4s6t8v0w2y",
                    "name": "consequ",
                    "add_duration_minutes": 10,
                    "add_price": 5
                }
            ],
            advance_booking_minutes=10080,
            travel_minutes=15,
            promotions=[
                {
                    "id": "promo_4801jx8k3m5n7p9q2r4s6t8v0w2y",
                    "name": "occaecat",
                    "promotional_price": 35,
                    "start_date": "2026-12-01",
                    "end_date": "2026-12-31"
                }
            ],
        )
        """

        Validator(str).validate(service_id, "service_id")
        Validator(str).validate(xi_workspace_id, "xi_workspace_id")
        Validator(bool).is_optional().is_nullable().validate(reprice, "reprice")

        resolved_config = self._get_resolved_config(
            self._confirm_update_config, request_options
        )

        request_body = build_request_model(
            ReceptionConfirmServiceUpdateRequest,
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
                        "variants": variants,
                        "kind": kind,
                        "buffer_minutes": buffer_minutes,
                        "service_location": service_location,
                        "add_ons": add_ons,
                        "max_participants": max_participants,
                        "capacity": capacity,
                        "is_active": is_active,
                        "any_staff_member": any_staff_member,
                        "staff_ids": staff_ids,
                        "asset_ids": asset_ids,
                        "advance_booking_minutes": advance_booking_minutes,
                        "location_ids": location_ids,
                        "display_on_booking_page": display_on_booking_page,
                        "travel_minutes": travel_minutes,
                        "travel_before": travel_before,
                        "travel_after": travel_after,
                        "promotions": promotions,
                        "duration_minutes": duration_minutes,
                        "price": price,
                    }.items()
                    if v is not SENTINEL
                }
            ),
        )
        Validator(ReceptionConfirmServiceUpdateRequest).validate(
            request_body, "request_body"
        )
        serialized_request = (
            Serializer(
                f"{self._resolve_base_url(resolved_config) or ElevenLabsEnvironment.DEFAULT.url}/v1/reception/services/{{service_id}}/confirm-update",
                [],
                resolved_config,
            )
            .add_header("xi-api-key", self._global_headers.get("xi-api-key"))
            .add_header("xi-workspace-id", xi_workspace_id)
            .add_path("service_id", service_id)
            .add_query("reprice", reprice)
            .serialize()
            .set_method("POST")
            .set_body(request_body)
        )

        response, status, _ = self.send_request(serialized_request)
        return _typing_cast(
            ReceptionServiceUpdateResponse,
            (
                None
                if response in (b"", "")
                else (
                    ReceptionServiceUpdateResponse.model_validate(response)
                    if should_validate_response(resolved_config)
                    else construct_lenient(ReceptionServiceUpdateResponse, response)
                )
            ),
        )


class RawServicesClient:
    """
    Raw-response client for ServicesClient.

    Each method delegates to the matching :class:`ServicesClient` method and wraps the result in
    an ``HttpResponse[T]`` so callers can read ``.data`` alongside ``.status_code`` and
    ``.headers``.
    """

    def __init__(self, client: ServicesClient):
        self._client = client
        self._client_wrapper = client._client_wrapper

    def list(
        self,
        *,
        xi_workspace_id: str,
        staff_id: Union[str, None] = SENTINEL,
        asset_id: Union[str, None] = SENTINEL,
        is_active: Union[bool, None] = SENTINEL,
        kind: Union[ReceptionServiceKind, None] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[List[ReceptionService]]:
        data = ServicesClient.list(
            self._client,
            xi_workspace_id=xi_workspace_id,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "staff_id": staff_id,
                        "asset_id": asset_id,
                        "is_active": is_active,
                        "kind": kind,
                    }.items()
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
        variants: Optional[List[ReceptionServiceVariant]] = SENTINEL,
        kind: Optional[ReceptionServiceKind] = SENTINEL,
        buffer_minutes: Optional[int] = SENTINEL,
        service_location: Optional[ServiceLocationType] = SENTINEL,
        add_ons: Optional[List[ReceptionAddOn]] = SENTINEL,
        max_participants: Union[int, None] = SENTINEL,
        capacity: Union[int, None] = SENTINEL,
        is_active: Optional[bool] = SENTINEL,
        any_staff_member: Optional[bool] = SENTINEL,
        staff_ids: Optional[List[str]] = SENTINEL,
        asset_ids: Optional[List[str]] = SENTINEL,
        advance_booking_minutes: Optional[int] = SENTINEL,
        location_ids: Optional[List[str]] = SENTINEL,
        display_on_booking_page: Optional[bool] = SENTINEL,
        travel_minutes: Optional[int] = SENTINEL,
        travel_before: Optional[bool] = SENTINEL,
        travel_after: Optional[bool] = SENTINEL,
        promotions: Optional[List[ReceptionServicePromotion]] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[ReceptionService]:
        data = ServicesClient.create(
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
                        "variants": variants,
                        "kind": kind,
                        "buffer_minutes": buffer_minutes,
                        "service_location": service_location,
                        "add_ons": add_ons,
                        "max_participants": max_participants,
                        "capacity": capacity,
                        "is_active": is_active,
                        "any_staff_member": any_staff_member,
                        "staff_ids": staff_ids,
                        "asset_ids": asset_ids,
                        "advance_booking_minutes": advance_booking_minutes,
                        "location_ids": location_ids,
                        "display_on_booking_page": display_on_booking_page,
                        "travel_minutes": travel_minutes,
                        "travel_before": travel_before,
                        "travel_after": travel_after,
                        "promotions": promotions,
                    }.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)

    def get(
        self,
        service_id: str,
        *,
        xi_workspace_id: str,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[ReceptionService]:
        data = ServicesClient.get(
            self._client,
            service_id,
            xi_workspace_id=xi_workspace_id,
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)

    def update(
        self,
        service_id: str,
        *,
        xi_workspace_id: str,
        pricing_mode: Optional[PricingMode] = SENTINEL,
        intake_questions: Optional[List[ReceptionIntakeQuestion]] = SENTINEL,
        groups: Optional[List[ReceptionGroupMembership]] = SENTINEL,
        ungrouped_rank: Union[int, None] = SENTINEL,
        name: Optional[str] = SENTINEL,
        description: Optional[str] = SENTINEL,
        variants: Optional[List[ReceptionServiceVariant]] = SENTINEL,
        kind: Optional[ReceptionServiceKind] = SENTINEL,
        buffer_minutes: Optional[int] = SENTINEL,
        service_location: Optional[ServiceLocationType] = SENTINEL,
        add_ons: Optional[List[ReceptionAddOn]] = SENTINEL,
        max_participants: Union[int, None] = SENTINEL,
        capacity: Union[int, None] = SENTINEL,
        is_active: Optional[bool] = SENTINEL,
        any_staff_member: Optional[bool] = SENTINEL,
        staff_ids: Optional[List[str]] = SENTINEL,
        asset_ids: Optional[List[str]] = SENTINEL,
        advance_booking_minutes: Optional[int] = SENTINEL,
        location_ids: Optional[List[str]] = SENTINEL,
        display_on_booking_page: Optional[bool] = SENTINEL,
        travel_minutes: Optional[int] = SENTINEL,
        travel_before: Optional[bool] = SENTINEL,
        travel_after: Optional[bool] = SENTINEL,
        promotions: Optional[List[ReceptionServicePromotion]] = SENTINEL,
        duration_minutes: Union[int, None] = SENTINEL,
        price: Union[float, None] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[ReceptionServiceUpdateResponse]:
        data = ServicesClient.update(
            self._client,
            service_id,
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
                        "variants": variants,
                        "kind": kind,
                        "buffer_minutes": buffer_minutes,
                        "service_location": service_location,
                        "add_ons": add_ons,
                        "max_participants": max_participants,
                        "capacity": capacity,
                        "is_active": is_active,
                        "any_staff_member": any_staff_member,
                        "staff_ids": staff_ids,
                        "asset_ids": asset_ids,
                        "advance_booking_minutes": advance_booking_minutes,
                        "location_ids": location_ids,
                        "display_on_booking_page": display_on_booking_page,
                        "travel_minutes": travel_minutes,
                        "travel_before": travel_before,
                        "travel_after": travel_after,
                        "promotions": promotions,
                        "duration_minutes": duration_minutes,
                        "price": price,
                    }.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)

    def delete(
        self,
        service_id: str,
        *,
        xi_workspace_id: str,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[dict]:
        data = ServicesClient.delete(
            self._client,
            service_id,
            xi_workspace_id=xi_workspace_id,
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)

    def confirm_update(
        self,
        service_id: str,
        *,
        xi_workspace_id: str,
        pricing_mode: Optional[PricingMode] = SENTINEL,
        intake_questions: Optional[List[ReceptionIntakeQuestion]] = SENTINEL,
        groups: Optional[List[ReceptionGroupMembership]] = SENTINEL,
        ungrouped_rank: Union[int, None] = SENTINEL,
        name: Optional[str] = SENTINEL,
        description: Optional[str] = SENTINEL,
        variants: Optional[List[ReceptionServiceVariant]] = SENTINEL,
        kind: Optional[ReceptionServiceKind] = SENTINEL,
        buffer_minutes: Optional[int] = SENTINEL,
        service_location: Optional[ServiceLocationType] = SENTINEL,
        add_ons: Optional[List[ReceptionAddOn]] = SENTINEL,
        max_participants: Union[int, None] = SENTINEL,
        capacity: Union[int, None] = SENTINEL,
        is_active: Optional[bool] = SENTINEL,
        any_staff_member: Optional[bool] = SENTINEL,
        staff_ids: Optional[List[str]] = SENTINEL,
        asset_ids: Optional[List[str]] = SENTINEL,
        advance_booking_minutes: Optional[int] = SENTINEL,
        location_ids: Optional[List[str]] = SENTINEL,
        display_on_booking_page: Optional[bool] = SENTINEL,
        travel_minutes: Optional[int] = SENTINEL,
        travel_before: Optional[bool] = SENTINEL,
        travel_after: Optional[bool] = SENTINEL,
        promotions: Optional[List[ReceptionServicePromotion]] = SENTINEL,
        duration_minutes: Union[int, None] = SENTINEL,
        price: Union[float, None] = SENTINEL,
        reprice: Union[bool, None] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[ReceptionServiceUpdateResponse]:
        data = ServicesClient.confirm_update(
            self._client,
            service_id,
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
                        "variants": variants,
                        "kind": kind,
                        "buffer_minutes": buffer_minutes,
                        "service_location": service_location,
                        "add_ons": add_ons,
                        "max_participants": max_participants,
                        "capacity": capacity,
                        "is_active": is_active,
                        "any_staff_member": any_staff_member,
                        "staff_ids": staff_ids,
                        "asset_ids": asset_ids,
                        "advance_booking_minutes": advance_booking_minutes,
                        "location_ids": location_ids,
                        "display_on_booking_page": display_on_booking_page,
                        "travel_minutes": travel_minutes,
                        "travel_before": travel_before,
                        "travel_after": travel_after,
                        "promotions": promotions,
                        "duration_minutes": duration_minutes,
                        "price": price,
                        "reprice": reprice,
                    }.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)


class AsyncServicesClient(ServicesClient):
    """
    Async wrapper for ServicesClient. Mirrors the sync client's endpoints (awaitable) and, for a
    resource with sub-resources, its lazy child accessors (returning the async child clients).
    """

    @property
    def with_raw_response(self) -> "AsyncRawServicesClient":  # type: ignore[override]
        """
        Returns an async raw-response client whose methods mirror this resource but return
        ``HttpResponse[T]`` (parsed body plus the raw status code and headers).
        """
        return AsyncRawServicesClient(self)

    def list(  # type: ignore[override]
        self,
        *,
        xi_workspace_id: str,
        staff_id: Union[str, None] = SENTINEL,
        asset_id: Union[str, None] = SENTINEL,
        is_active: Union[bool, None] = SENTINEL,
        kind: Union[ReceptionServiceKind, None] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> Awaitable[List[ReceptionService]]:
        """
        Get all services for the current workspace with optional filters

        Parameters
        ----------
        xi_workspace_id : str
            The customer workspace a reseller's API key acts on.

        staff_id : typing.Optional[str]
            Only services this staff member performs.

        asset_id : typing.Optional[str]
            Only services that book this asset.

        is_active : typing.Optional[bool]
            Only active (`true`) or inactive (`false`) services.

        kind : typing.Optional[ReceptionServiceKind]
            Only services of this kind.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[ReceptionService]
            Successful Response

        Examples
        --------
        import asyncio

        from elevenlabs import AsyncElevenLabs
        from elevenlabs.environment import ElevenLabsEnvironment
        from elevenlabs.types import ReceptionServiceKind

        client = AsyncElevenLabs(
            environment=ElevenLabsEnvironment.PRODUCTION,
        )


        async def main() -> None:
            await client.reception.services.list(
                xi_workspace_id="xi-workspace-id",
                staff_id="staff_id",
                asset_id="asset_id",
                is_active=True,
                kind="classic",
            )


        asyncio.run(main())
        """
        return to_async(super().list)(
            xi_workspace_id=xi_workspace_id,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "staff_id": staff_id,
                        "asset_id": asset_id,
                        "is_active": is_active,
                        "kind": kind,
                    }.items()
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
        variants: Optional[List[ReceptionServiceVariant]] = SENTINEL,
        kind: Optional[ReceptionServiceKind] = SENTINEL,
        buffer_minutes: Optional[int] = SENTINEL,
        service_location: Optional[ServiceLocationType] = SENTINEL,
        add_ons: Optional[List[ReceptionAddOn]] = SENTINEL,
        max_participants: Union[int, None] = SENTINEL,
        capacity: Union[int, None] = SENTINEL,
        is_active: Optional[bool] = SENTINEL,
        any_staff_member: Optional[bool] = SENTINEL,
        staff_ids: Optional[List[str]] = SENTINEL,
        asset_ids: Optional[List[str]] = SENTINEL,
        advance_booking_minutes: Optional[int] = SENTINEL,
        location_ids: Optional[List[str]] = SENTINEL,
        display_on_booking_page: Optional[bool] = SENTINEL,
        travel_minutes: Optional[int] = SENTINEL,
        travel_before: Optional[bool] = SENTINEL,
        travel_after: Optional[bool] = SENTINEL,
        promotions: Optional[List[ReceptionServicePromotion]] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> Awaitable[ReceptionService]:
        """
        Create a new service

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

        variants : typing.Optional[typing.Sequence[ReceptionServiceVariant]]
            Bookable options for this service. Always non-empty; `variants[0]` is the default option shown when callers don't pick a specific variant. Each entry has its own duration and (optional) price, and uniqueness is keyed by duration.

        kind : typing.Optional[ReceptionServiceKind]
            What a service books.

            - `classic`: a staff-delivered service (haircut, consultation, massage, ...).
            - `rental`: an asset reservation (court, room, equipment).
            - `group`: seats in a multi-participant session (class, workshop, tour).

        buffer_minutes : typing.Optional[int]
            Turnover/cleanup time reserved after each booking. Applies to every service kind; default 0 means no buffer.

        service_location : typing.Optional[ServiceLocationType]
            Where a classic service is delivered.

        add_ons : typing.Optional[typing.Sequence[ReceptionAddOn]]
            Optional extras that can be added to a booking of this service.

        max_participants : typing.Optional[int]
            Capacity for `kind='group'`: how many seats a single session can sell across all registrations. Must be null for classic and rental services (those are always exclusive to one client per booking).

        capacity : typing.Optional[int]
            Not used to limit bookings; set `max_participants` on group services instead.

        is_active : typing.Optional[bool]
            Whether the service is offered; inactive services can't be booked.

        any_staff_member : typing.Optional[bool]
            Whether any staff member can deliver the service. When false, only the staff in `staff_ids` can. Ignored for rentals.

        staff_ids : typing.Optional[typing.Sequence[str]]
            Staff assigned to this service; must be empty for kind='rental'.

        asset_ids : typing.Optional[typing.Sequence[str]]
            Assets, such as rooms or equipment, this service can be booked on.

        advance_booking_minutes : typing.Optional[int]
            How far into the future customer-facing channels (public booking page, voice agent) may book this service. Applies to every kind.

        location_ids : typing.Optional[typing.Sequence[str]]
            Locations where this service is offered; empty list means all locations.

        display_on_booking_page : typing.Optional[bool]
            Whether the service is listed on the public booking page.

        travel_minutes : typing.Optional[int]
            Travel time in minutes added before/after appointments for customer-location services. Blocks the staff member's calendar but is not visible to the customer. Ignored when `service_location='business'`.

        travel_before : typing.Optional[bool]
            Add travel time before the appointment (outbound trip).

        travel_after : typing.Optional[bool]
            Add travel time after the appointment (return trip).

        promotions : typing.Optional[typing.Sequence[ReceptionServicePromotion]]
            Time-bound discounts applicable to this service or specific variants.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ReceptionService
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
            await client.reception.services.create(
                xi_workspace_id="xi-workspace-id",
                intake_questions=[
                    {
                        "id": "intakeq_4801jx8k3m5n7p9q2r4s6t8v0w2y",
                        "label": "do tempor v"
                    }
                ],
                name="incididunt",
                variants=[
                    {
                        "id": "variant_4801jx8k3m5n7p9q2r4s6t8v0w2y",
                        "duration_minutes": 60
                    }
                ],
                buffer_minutes=15,
                add_ons=[
                    {
                        "id": "addon_4801jx8k3m5n7p9q2r4s6t8v0w2y",
                        "name": "consequ",
                        "add_duration_minutes": 10,
                        "add_price": 5
                    }
                ],
                advance_booking_minutes=10080,
                travel_minutes=15,
                promotions=[
                    {
                        "id": "promo_4801jx8k3m5n7p9q2r4s6t8v0w2y",
                        "name": "occaecat",
                        "promotional_price": 35,
                        "start_date": "2026-12-01",
                        "end_date": "2026-12-31"
                    }
                ],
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
                        "variants": variants,
                        "kind": kind,
                        "buffer_minutes": buffer_minutes,
                        "service_location": service_location,
                        "add_ons": add_ons,
                        "max_participants": max_participants,
                        "capacity": capacity,
                        "is_active": is_active,
                        "any_staff_member": any_staff_member,
                        "staff_ids": staff_ids,
                        "asset_ids": asset_ids,
                        "advance_booking_minutes": advance_booking_minutes,
                        "location_ids": location_ids,
                        "display_on_booking_page": display_on_booking_page,
                        "travel_minutes": travel_minutes,
                        "travel_before": travel_before,
                        "travel_after": travel_after,
                        "promotions": promotions,
                    }.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )

    def get(  # type: ignore[override]
        self,
        service_id: str,
        *,
        xi_workspace_id: str,
        request_options: Optional[RequestOptions] = None,
    ) -> Awaitable[ReceptionService]:
        """
        Get a specific service by ID

        Parameters
        ----------
        service_id : str
            ID of the service. Returned when you create one; list them with `GET /v1/reception/services`.

        xi_workspace_id : str
            The customer workspace a reseller's API key acts on.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ReceptionService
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
            await client.reception.services.get(
                service_id="service_4801jx8k3m5n7p9q2r4s6t8v0w2y",
                xi_workspace_id="xi-workspace-id",
            )


        asyncio.run(main())
        """
        return to_async(super().get)(
            service_id, xi_workspace_id=xi_workspace_id, request_options=request_options
        )

    def update(  # type: ignore[override]
        self,
        service_id: str,
        *,
        xi_workspace_id: str,
        pricing_mode: Optional[PricingMode] = SENTINEL,
        intake_questions: Optional[List[ReceptionIntakeQuestion]] = SENTINEL,
        groups: Optional[List[ReceptionGroupMembership]] = SENTINEL,
        ungrouped_rank: Union[int, None] = SENTINEL,
        name: Optional[str] = SENTINEL,
        description: Optional[str] = SENTINEL,
        variants: Optional[List[ReceptionServiceVariant]] = SENTINEL,
        kind: Optional[ReceptionServiceKind] = SENTINEL,
        buffer_minutes: Optional[int] = SENTINEL,
        service_location: Optional[ServiceLocationType] = SENTINEL,
        add_ons: Optional[List[ReceptionAddOn]] = SENTINEL,
        max_participants: Union[int, None] = SENTINEL,
        capacity: Union[int, None] = SENTINEL,
        is_active: Optional[bool] = SENTINEL,
        any_staff_member: Optional[bool] = SENTINEL,
        staff_ids: Optional[List[str]] = SENTINEL,
        asset_ids: Optional[List[str]] = SENTINEL,
        advance_booking_minutes: Optional[int] = SENTINEL,
        location_ids: Optional[List[str]] = SENTINEL,
        display_on_booking_page: Optional[bool] = SENTINEL,
        travel_minutes: Optional[int] = SENTINEL,
        travel_before: Optional[bool] = SENTINEL,
        travel_after: Optional[bool] = SENTINEL,
        promotions: Optional[List[ReceptionServicePromotion]] = SENTINEL,
        duration_minutes: Union[int, None] = SENTINEL,
        price: Union[float, None] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> Awaitable[ReceptionServiceUpdateResponse]:
        """
        Update an existing service. Only the fields sent are changed.

        Parameters
        ----------
        service_id : str
            ID of the service. Returned when you create one; list them with `GET /v1/reception/services`.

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

        variants : typing.Optional[typing.Sequence[ReceptionServiceVariant]]
            Bookable options for this service. Always non-empty; `variants[0]` is the default option shown when callers don't pick a specific variant. Each entry has its own duration and (optional) price, and uniqueness is keyed by duration.

        kind : typing.Optional[ReceptionServiceKind]
            What a service books.

            - `classic`: a staff-delivered service (haircut, consultation, massage, ...).
            - `rental`: an asset reservation (court, room, equipment).
            - `group`: seats in a multi-participant session (class, workshop, tour).

        buffer_minutes : typing.Optional[int]
            Turnover/cleanup time reserved after each booking. Applies to every service kind; default 0 means no buffer.

        service_location : typing.Optional[ServiceLocationType]
            Where a classic service is delivered.

        add_ons : typing.Optional[typing.Sequence[ReceptionAddOn]]
            Optional extras that can be added to a booking of this service.

        max_participants : typing.Optional[int]
            Capacity for `kind='group'`: how many seats a single session can sell across all registrations. Must be null for classic and rental services (those are always exclusive to one client per booking).

        capacity : typing.Optional[int]
            Not used to limit bookings; set `max_participants` on group services instead.

        is_active : typing.Optional[bool]
            Whether the service is offered; inactive services can't be booked.

        any_staff_member : typing.Optional[bool]
            Whether any staff member can deliver the service. When false, only the staff in `staff_ids` can. Ignored for rentals.

        staff_ids : typing.Optional[typing.Sequence[str]]
            Staff assigned to this service; must be empty for kind='rental'.

        asset_ids : typing.Optional[typing.Sequence[str]]
            Assets, such as rooms or equipment, this service can be booked on.

        advance_booking_minutes : typing.Optional[int]
            How far into the future customer-facing channels (public booking page, voice agent) may book this service. Applies to every kind.

        location_ids : typing.Optional[typing.Sequence[str]]
            Locations where this service is offered; empty list means all locations.

        display_on_booking_page : typing.Optional[bool]
            Whether the service is listed on the public booking page.

        travel_minutes : typing.Optional[int]
            Travel time in minutes added before/after appointments for customer-location services. Blocks the staff member's calendar but is not visible to the customer. Ignored when `service_location='business'`.

        travel_before : typing.Optional[bool]
            Add travel time before the appointment (outbound trip).

        travel_after : typing.Optional[bool]
            Add travel time after the appointment (return trip).

        promotions : typing.Optional[typing.Sequence[ReceptionServicePromotion]]
            Time-bound discounts applicable to this service or specific variants.

        duration_minutes : typing.Optional[int]
            Sets the first variant's duration. Ignored when `variants` is sent.

        price : typing.Optional[float]
            Sets the first variant's price. Ignored when `variants` is sent.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ReceptionServiceUpdateResponse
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
            await client.reception.services.update(
                service_id="service_4801jx8k3m5n7p9q2r4s6t8v0w2y",
                xi_workspace_id="xi-workspace-id",
                intake_questions=[
                    {
                        "id": "intakeq_4801jx8k3m5n7p9q2r4s6t8v0w2y",
                        "label": "do tempor v"
                    }
                ],
                variants=[
                    {
                        "id": "variant_4801jx8k3m5n7p9q2r4s6t8v0w2y",
                        "duration_minutes": 60
                    }
                ],
                buffer_minutes=15,
                add_ons=[
                    {
                        "id": "addon_4801jx8k3m5n7p9q2r4s6t8v0w2y",
                        "name": "consequ",
                        "add_duration_minutes": 10,
                        "add_price": 5
                    }
                ],
                advance_booking_minutes=10080,
                travel_minutes=15,
                promotions=[
                    {
                        "id": "promo_4801jx8k3m5n7p9q2r4s6t8v0w2y",
                        "name": "occaecat",
                        "promotional_price": 35,
                        "start_date": "2026-12-01",
                        "end_date": "2026-12-31"
                    }
                ],
            )


        asyncio.run(main())
        """
        return to_async(super().update)(
            service_id,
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
                        "variants": variants,
                        "kind": kind,
                        "buffer_minutes": buffer_minutes,
                        "service_location": service_location,
                        "add_ons": add_ons,
                        "max_participants": max_participants,
                        "capacity": capacity,
                        "is_active": is_active,
                        "any_staff_member": any_staff_member,
                        "staff_ids": staff_ids,
                        "asset_ids": asset_ids,
                        "advance_booking_minutes": advance_booking_minutes,
                        "location_ids": location_ids,
                        "display_on_booking_page": display_on_booking_page,
                        "travel_minutes": travel_minutes,
                        "travel_before": travel_before,
                        "travel_after": travel_after,
                        "promotions": promotions,
                        "duration_minutes": duration_minutes,
                        "price": price,
                    }.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )

    def delete(  # type: ignore[override]
        self,
        service_id: str,
        *,
        xi_workspace_id: str,
        request_options: Optional[RequestOptions] = None,
    ) -> Awaitable[dict]:
        """
        Delete a service

        Parameters
        ----------
        service_id : str
            ID of the service. Returned when you create one; list them with `GET /v1/reception/services`.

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
            await client.reception.services.delete(
                service_id="service_4801jx8k3m5n7p9q2r4s6t8v0w2y",
                xi_workspace_id="xi-workspace-id",
            )


        asyncio.run(main())
        """
        return to_async(super().delete)(
            service_id, xi_workspace_id=xi_workspace_id, request_options=request_options
        )

    def confirm_update(  # type: ignore[override]
        self,
        service_id: str,
        *,
        xi_workspace_id: str,
        pricing_mode: Optional[PricingMode] = SENTINEL,
        intake_questions: Optional[List[ReceptionIntakeQuestion]] = SENTINEL,
        groups: Optional[List[ReceptionGroupMembership]] = SENTINEL,
        ungrouped_rank: Union[int, None] = SENTINEL,
        name: Optional[str] = SENTINEL,
        description: Optional[str] = SENTINEL,
        variants: Optional[List[ReceptionServiceVariant]] = SENTINEL,
        kind: Optional[ReceptionServiceKind] = SENTINEL,
        buffer_minutes: Optional[int] = SENTINEL,
        service_location: Optional[ServiceLocationType] = SENTINEL,
        add_ons: Optional[List[ReceptionAddOn]] = SENTINEL,
        max_participants: Union[int, None] = SENTINEL,
        capacity: Union[int, None] = SENTINEL,
        is_active: Optional[bool] = SENTINEL,
        any_staff_member: Optional[bool] = SENTINEL,
        staff_ids: Optional[List[str]] = SENTINEL,
        asset_ids: Optional[List[str]] = SENTINEL,
        advance_booking_minutes: Optional[int] = SENTINEL,
        location_ids: Optional[List[str]] = SENTINEL,
        display_on_booking_page: Optional[bool] = SENTINEL,
        travel_minutes: Optional[int] = SENTINEL,
        travel_before: Optional[bool] = SENTINEL,
        travel_after: Optional[bool] = SENTINEL,
        promotions: Optional[List[ReceptionServicePromotion]] = SENTINEL,
        duration_minutes: Union[int, None] = SENTINEL,
        price: Union[float, None] = SENTINEL,
        reprice: Union[bool, None] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> Awaitable[ReceptionServiceUpdateResponse]:
        """
        Save a service update that changes the price of existing bookings. Optionally reprice future bookings.

        Parameters
        ----------
        service_id : str
            ID of the service. Returned when you create one; list them with `GET /v1/reception/services`.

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

        variants : typing.Optional[typing.Sequence[ReceptionServiceVariant]]
            Bookable options for this service. Always non-empty; `variants[0]` is the default option shown when callers don't pick a specific variant. Each entry has its own duration and (optional) price, and uniqueness is keyed by duration.

        kind : typing.Optional[ReceptionServiceKind]
            What a service books.

            - `classic`: a staff-delivered service (haircut, consultation, massage, ...).
            - `rental`: an asset reservation (court, room, equipment).
            - `group`: seats in a multi-participant session (class, workshop, tour).

        buffer_minutes : typing.Optional[int]
            Turnover/cleanup time reserved after each booking. Applies to every service kind; default 0 means no buffer.

        service_location : typing.Optional[ServiceLocationType]
            Where a classic service is delivered.

        add_ons : typing.Optional[typing.Sequence[ReceptionAddOn]]
            Optional extras that can be added to a booking of this service.

        max_participants : typing.Optional[int]
            Capacity for `kind='group'`: how many seats a single session can sell across all registrations. Must be null for classic and rental services (those are always exclusive to one client per booking).

        capacity : typing.Optional[int]
            Not used to limit bookings; set `max_participants` on group services instead.

        is_active : typing.Optional[bool]
            Whether the service is offered; inactive services can't be booked.

        any_staff_member : typing.Optional[bool]
            Whether any staff member can deliver the service. When false, only the staff in `staff_ids` can. Ignored for rentals.

        staff_ids : typing.Optional[typing.Sequence[str]]
            Staff assigned to this service; must be empty for kind='rental'.

        asset_ids : typing.Optional[typing.Sequence[str]]
            Assets, such as rooms or equipment, this service can be booked on.

        advance_booking_minutes : typing.Optional[int]
            How far into the future customer-facing channels (public booking page, voice agent) may book this service. Applies to every kind.

        location_ids : typing.Optional[typing.Sequence[str]]
            Locations where this service is offered; empty list means all locations.

        display_on_booking_page : typing.Optional[bool]
            Whether the service is listed on the public booking page.

        travel_minutes : typing.Optional[int]
            Travel time in minutes added before/after appointments for customer-location services. Blocks the staff member's calendar but is not visible to the customer. Ignored when `service_location='business'`.

        travel_before : typing.Optional[bool]
            Add travel time before the appointment (outbound trip).

        travel_after : typing.Optional[bool]
            Add travel time after the appointment (return trip).

        promotions : typing.Optional[typing.Sequence[ReceptionServicePromotion]]
            Time-bound discounts applicable to this service or specific variants.

        duration_minutes : typing.Optional[int]
            Sets the first variant's duration. Ignored when `variants` is sent.

        price : typing.Optional[float]
            Sets the first variant's price. Ignored when `variants` is sent.

        reprice : typing.Optional[bool]
            Also update the price on the service's future bookings.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ReceptionServiceUpdateResponse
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
            await client.reception.services.confirm_update(
                service_id="service_4801jx8k3m5n7p9q2r4s6t8v0w2y",
                xi_workspace_id="xi-workspace-id",
                reprice=True,
                intake_questions=[
                    {
                        "id": "intakeq_4801jx8k3m5n7p9q2r4s6t8v0w2y",
                        "label": "do tempor v"
                    }
                ],
                variants=[
                    {
                        "id": "variant_4801jx8k3m5n7p9q2r4s6t8v0w2y",
                        "duration_minutes": 60
                    }
                ],
                buffer_minutes=15,
                add_ons=[
                    {
                        "id": "addon_4801jx8k3m5n7p9q2r4s6t8v0w2y",
                        "name": "consequ",
                        "add_duration_minutes": 10,
                        "add_price": 5
                    }
                ],
                advance_booking_minutes=10080,
                travel_minutes=15,
                promotions=[
                    {
                        "id": "promo_4801jx8k3m5n7p9q2r4s6t8v0w2y",
                        "name": "occaecat",
                        "promotional_price": 35,
                        "start_date": "2026-12-01",
                        "end_date": "2026-12-31"
                    }
                ],
            )


        asyncio.run(main())
        """
        return to_async(super().confirm_update)(
            service_id,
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
                        "variants": variants,
                        "kind": kind,
                        "buffer_minutes": buffer_minutes,
                        "service_location": service_location,
                        "add_ons": add_ons,
                        "max_participants": max_participants,
                        "capacity": capacity,
                        "is_active": is_active,
                        "any_staff_member": any_staff_member,
                        "staff_ids": staff_ids,
                        "asset_ids": asset_ids,
                        "advance_booking_minutes": advance_booking_minutes,
                        "location_ids": location_ids,
                        "display_on_booking_page": display_on_booking_page,
                        "travel_minutes": travel_minutes,
                        "travel_before": travel_before,
                        "travel_after": travel_after,
                        "promotions": promotions,
                        "duration_minutes": duration_minutes,
                        "price": price,
                        "reprice": reprice,
                    }.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )


class AsyncRawServicesClient:
    """
    Async raw-response client for AsyncServicesClient.
    """

    def __init__(self, client: AsyncServicesClient):
        self._client = client
        self._client_wrapper = client._client_wrapper

    async def list(
        self,
        *,
        xi_workspace_id: str,
        staff_id: Union[str, None] = SENTINEL,
        asset_id: Union[str, None] = SENTINEL,
        is_active: Union[bool, None] = SENTINEL,
        kind: Union[ReceptionServiceKind, None] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[List[ReceptionService]]:
        data = await AsyncServicesClient.list(
            self._client,
            xi_workspace_id=xi_workspace_id,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "staff_id": staff_id,
                        "asset_id": asset_id,
                        "is_active": is_active,
                        "kind": kind,
                    }.items()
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
        variants: Optional[List[ReceptionServiceVariant]] = SENTINEL,
        kind: Optional[ReceptionServiceKind] = SENTINEL,
        buffer_minutes: Optional[int] = SENTINEL,
        service_location: Optional[ServiceLocationType] = SENTINEL,
        add_ons: Optional[List[ReceptionAddOn]] = SENTINEL,
        max_participants: Union[int, None] = SENTINEL,
        capacity: Union[int, None] = SENTINEL,
        is_active: Optional[bool] = SENTINEL,
        any_staff_member: Optional[bool] = SENTINEL,
        staff_ids: Optional[List[str]] = SENTINEL,
        asset_ids: Optional[List[str]] = SENTINEL,
        advance_booking_minutes: Optional[int] = SENTINEL,
        location_ids: Optional[List[str]] = SENTINEL,
        display_on_booking_page: Optional[bool] = SENTINEL,
        travel_minutes: Optional[int] = SENTINEL,
        travel_before: Optional[bool] = SENTINEL,
        travel_after: Optional[bool] = SENTINEL,
        promotions: Optional[List[ReceptionServicePromotion]] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[ReceptionService]:
        data = await AsyncServicesClient.create(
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
                        "variants": variants,
                        "kind": kind,
                        "buffer_minutes": buffer_minutes,
                        "service_location": service_location,
                        "add_ons": add_ons,
                        "max_participants": max_participants,
                        "capacity": capacity,
                        "is_active": is_active,
                        "any_staff_member": any_staff_member,
                        "staff_ids": staff_ids,
                        "asset_ids": asset_ids,
                        "advance_booking_minutes": advance_booking_minutes,
                        "location_ids": location_ids,
                        "display_on_booking_page": display_on_booking_page,
                        "travel_minutes": travel_minutes,
                        "travel_before": travel_before,
                        "travel_after": travel_after,
                        "promotions": promotions,
                    }.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)

    async def get(
        self,
        service_id: str,
        *,
        xi_workspace_id: str,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[ReceptionService]:
        data = await AsyncServicesClient.get(
            self._client,
            service_id,
            xi_workspace_id=xi_workspace_id,
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)

    async def update(
        self,
        service_id: str,
        *,
        xi_workspace_id: str,
        pricing_mode: Optional[PricingMode] = SENTINEL,
        intake_questions: Optional[List[ReceptionIntakeQuestion]] = SENTINEL,
        groups: Optional[List[ReceptionGroupMembership]] = SENTINEL,
        ungrouped_rank: Union[int, None] = SENTINEL,
        name: Optional[str] = SENTINEL,
        description: Optional[str] = SENTINEL,
        variants: Optional[List[ReceptionServiceVariant]] = SENTINEL,
        kind: Optional[ReceptionServiceKind] = SENTINEL,
        buffer_minutes: Optional[int] = SENTINEL,
        service_location: Optional[ServiceLocationType] = SENTINEL,
        add_ons: Optional[List[ReceptionAddOn]] = SENTINEL,
        max_participants: Union[int, None] = SENTINEL,
        capacity: Union[int, None] = SENTINEL,
        is_active: Optional[bool] = SENTINEL,
        any_staff_member: Optional[bool] = SENTINEL,
        staff_ids: Optional[List[str]] = SENTINEL,
        asset_ids: Optional[List[str]] = SENTINEL,
        advance_booking_minutes: Optional[int] = SENTINEL,
        location_ids: Optional[List[str]] = SENTINEL,
        display_on_booking_page: Optional[bool] = SENTINEL,
        travel_minutes: Optional[int] = SENTINEL,
        travel_before: Optional[bool] = SENTINEL,
        travel_after: Optional[bool] = SENTINEL,
        promotions: Optional[List[ReceptionServicePromotion]] = SENTINEL,
        duration_minutes: Union[int, None] = SENTINEL,
        price: Union[float, None] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[ReceptionServiceUpdateResponse]:
        data = await AsyncServicesClient.update(
            self._client,
            service_id,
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
                        "variants": variants,
                        "kind": kind,
                        "buffer_minutes": buffer_minutes,
                        "service_location": service_location,
                        "add_ons": add_ons,
                        "max_participants": max_participants,
                        "capacity": capacity,
                        "is_active": is_active,
                        "any_staff_member": any_staff_member,
                        "staff_ids": staff_ids,
                        "asset_ids": asset_ids,
                        "advance_booking_minutes": advance_booking_minutes,
                        "location_ids": location_ids,
                        "display_on_booking_page": display_on_booking_page,
                        "travel_minutes": travel_minutes,
                        "travel_before": travel_before,
                        "travel_after": travel_after,
                        "promotions": promotions,
                        "duration_minutes": duration_minutes,
                        "price": price,
                    }.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)

    async def delete(
        self,
        service_id: str,
        *,
        xi_workspace_id: str,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[dict]:
        data = await AsyncServicesClient.delete(
            self._client,
            service_id,
            xi_workspace_id=xi_workspace_id,
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)

    async def confirm_update(
        self,
        service_id: str,
        *,
        xi_workspace_id: str,
        pricing_mode: Optional[PricingMode] = SENTINEL,
        intake_questions: Optional[List[ReceptionIntakeQuestion]] = SENTINEL,
        groups: Optional[List[ReceptionGroupMembership]] = SENTINEL,
        ungrouped_rank: Union[int, None] = SENTINEL,
        name: Optional[str] = SENTINEL,
        description: Optional[str] = SENTINEL,
        variants: Optional[List[ReceptionServiceVariant]] = SENTINEL,
        kind: Optional[ReceptionServiceKind] = SENTINEL,
        buffer_minutes: Optional[int] = SENTINEL,
        service_location: Optional[ServiceLocationType] = SENTINEL,
        add_ons: Optional[List[ReceptionAddOn]] = SENTINEL,
        max_participants: Union[int, None] = SENTINEL,
        capacity: Union[int, None] = SENTINEL,
        is_active: Optional[bool] = SENTINEL,
        any_staff_member: Optional[bool] = SENTINEL,
        staff_ids: Optional[List[str]] = SENTINEL,
        asset_ids: Optional[List[str]] = SENTINEL,
        advance_booking_minutes: Optional[int] = SENTINEL,
        location_ids: Optional[List[str]] = SENTINEL,
        display_on_booking_page: Optional[bool] = SENTINEL,
        travel_minutes: Optional[int] = SENTINEL,
        travel_before: Optional[bool] = SENTINEL,
        travel_after: Optional[bool] = SENTINEL,
        promotions: Optional[List[ReceptionServicePromotion]] = SENTINEL,
        duration_minutes: Union[int, None] = SENTINEL,
        price: Union[float, None] = SENTINEL,
        reprice: Union[bool, None] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[ReceptionServiceUpdateResponse]:
        data = await AsyncServicesClient.confirm_update(
            self._client,
            service_id,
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
                        "variants": variants,
                        "kind": kind,
                        "buffer_minutes": buffer_minutes,
                        "service_location": service_location,
                        "add_ons": add_ons,
                        "max_participants": max_participants,
                        "capacity": capacity,
                        "is_active": is_active,
                        "any_staff_member": any_staff_member,
                        "staff_ids": staff_ids,
                        "asset_ids": asset_ids,
                        "advance_booking_minutes": advance_booking_minutes,
                        "location_ids": location_ids,
                        "display_on_booking_page": display_on_booking_page,
                        "travel_minutes": travel_minutes,
                        "travel_before": travel_before,
                        "travel_after": travel_after,
                        "promotions": promotions,
                        "duration_minutes": duration_minutes,
                        "price": price,
                        "reprice": reprice,
                    }.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)
