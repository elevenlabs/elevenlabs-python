from typing import Any, Optional, cast as _typing_cast, List, Union
from ...services.utils.validator import Validator
from ...services.utils.base_service import BaseService
from ...types.utils.sentinel import SENTINEL
from ...types.utils.cast_models import cast_models
from ...types.utils.base_model import construct_lenient
from ...types.utils.base_model import build_request_model
from ...types import (
    HttpValidationError,
    ReceptionCreateStaffRequest,
    ReceptionGroupMembership,
    ReceptionStaffResource,
    ReceptionUpdateStaffRequestPatch,
    WorkingHours,
)
from ...net.transport.serializer import Serializer
from ...net.transport.http_response import HttpResponse
from ...net.sdk_config import should_validate_response
from ...net.sdk_config import SdkConfig
from ...net.environment.environment import ElevenLabsEnvironment
from ...core.request_options import RequestOptions
from ...services.async_.utils.to_async import to_async
from typing import Awaitable


class StaffClient(BaseService):
    """
    Fern-style resource client for StaffClient.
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
    def with_raw_response(self) -> "RawStaffClient":
        """
        Returns a raw-response client whose methods mirror this resource but return
        ``HttpResponse[T]`` (parsed body plus the raw status code and headers) instead of
        the bare deserialized body.
        """
        return RawStaffClient(self)

    @cast_models
    def list(
        self, *, xi_workspace_id: str, request_options: Optional[RequestOptions] = None
    ) -> List[ReceptionStaffResource]:
        """
        Get all staff for the current workspace

        Parameters
        ----------
        xi_workspace_id : str
            The customer workspace a reseller's API key acts on.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[ReceptionStaffResource]
            Successful Response

        Examples
        --------
        from elevenlabs import ElevenLabs
        from elevenlabs.environment import ElevenLabsEnvironment

        client = ElevenLabs(
            environment=ElevenLabsEnvironment.PRODUCTION,
        )
        client.reception.staff.list(
            xi_workspace_id="xi-workspace-id",
        )
        """

        Validator(str).validate(xi_workspace_id, "xi_workspace_id")

        resolved_config = self._get_resolved_config(self._list_config, request_options)

        serialized_request = (
            Serializer(
                f"{self._resolve_base_url(resolved_config) or ElevenLabsEnvironment.DEFAULT.url}/v1/reception/staff",
                [],
                resolved_config,
            )
            .add_header("xi-api-key", self._global_headers.get("xi-api-key"))
            .add_header("xi-workspace-id", xi_workspace_id)
            .serialize()
            .set_method("GET")
        )

        response, status, _ = self.send_request(serialized_request)
        return _typing_cast(
            List[ReceptionStaffResource],
            (
                [
                    ReceptionStaffResource.model_validate(item)
                    for item in (response if isinstance(response, list) else [])
                ]
                if should_validate_response(resolved_config)
                else construct_lenient(
                    List[ReceptionStaffResource],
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
        groups: Optional[List[ReceptionGroupMembership]] = SENTINEL,
        ungrouped_rank: Union[int, None] = SENTINEL,
        description: Optional[str] = SENTINEL,
        is_active: Optional[bool] = SENTINEL,
        email: Optional[str] = SENTINEL,
        phone: Optional[str] = SENTINEL,
        sms_notifications_opted_in: Optional[bool] = SENTINEL,
        photo_url: Union[str, None] = SENTINEL,
        location_id: Union[str, None] = SENTINEL,
        working_hours: Optional[WorkingHours] = SENTINEL,
        display_on_booking_page: Optional[bool] = SENTINEL,
        customer_facing_name: Optional[str] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> ReceptionStaffResource:
        """
        Create a new staff member

        Parameters
        ----------
        name : str

        xi_workspace_id : str
            The customer workspace a reseller's API key acts on.

        groups : typing.Optional[typing.Sequence[ReceptionGroupMembership]]
            Group memberships for this item. Each entry carries the group label and the item's 0-based rank within that group.

        ungrouped_rank : typing.Optional[int]
            Display position among items with no group; `null` sorts last. Change it with the reorder endpoint.

        description : typing.Optional[str]

        is_active : typing.Optional[bool]
            Whether the staff member can be booked. Inactive staff keep their booking history.

        email : typing.Optional[str]
            Email address of the staff member.

        phone : typing.Optional[str]

        sms_notifications_opted_in : typing.Optional[bool]
            Whether this staff member currently receives SMS booking notifications. Defaults to opted out — a staff member must be explicitly opted in; flipped to False automatically when they reply STOP to the workspace number.

        photo_url : typing.Optional[str]
            URL of a photo of the staff member.

        location_id : typing.Optional[str]
            Location this staff member is assigned to; empty means available at all locations.

        working_hours : typing.Optional[WorkingHours]
            Custom working hours for this staff member. Null means follow the assigned location's operating_hours (requires location_id).

        display_on_booking_page : typing.Optional[bool]
            Whether customers can see and pick this staff member by name on the booking page. False keeps them bookable, just not shown by name.

        customer_facing_name : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ReceptionStaffResource
            Successful Response

        Examples
        --------
        from elevenlabs import ElevenLabs
        from elevenlabs.environment import ElevenLabsEnvironment

        client = ElevenLabs(
            environment=ElevenLabsEnvironment.PRODUCTION,
        )
        client.reception.staff.create(
            xi_workspace_id="xi-workspace-id",
            name="tempor et quis",
            email="jane@example.com",
        )
        """

        Validator(str).validate(xi_workspace_id, "xi_workspace_id")

        resolved_config = self._get_resolved_config(
            self._create_config, request_options
        )

        request_body = build_request_model(
            ReceptionCreateStaffRequest,
            name=name,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "groups": groups,
                        "ungrouped_rank": ungrouped_rank,
                        "description": description,
                        "is_active": is_active,
                        "email": email,
                        "phone": phone,
                        "sms_notifications_opted_in": sms_notifications_opted_in,
                        "photo_url": photo_url,
                        "location_id": location_id,
                        "working_hours": working_hours,
                        "display_on_booking_page": display_on_booking_page,
                        "customer_facing_name": customer_facing_name,
                    }.items()
                    if v is not SENTINEL
                }
            ),
        )
        Validator(ReceptionCreateStaffRequest).validate(request_body, "request_body")
        serialized_request = (
            Serializer(
                f"{self._resolve_base_url(resolved_config) or ElevenLabsEnvironment.DEFAULT.url}/v1/reception/staff",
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
            ReceptionStaffResource,
            (
                None
                if response in (b"", "")
                else (
                    ReceptionStaffResource.model_validate(response)
                    if should_validate_response(resolved_config)
                    else construct_lenient(ReceptionStaffResource, response)
                )
            ),
        )

    @cast_models
    def get(
        self,
        staff_id: str,
        *,
        xi_workspace_id: str,
        request_options: Optional[RequestOptions] = None,
    ) -> ReceptionStaffResource:
        """
        Get a specific staff member by ID

        Parameters
        ----------
        staff_id : str
            ID of the staff member. Returned when you create one; list them with `GET /v1/reception/staff`.

        xi_workspace_id : str
            The customer workspace a reseller's API key acts on.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ReceptionStaffResource
            Successful Response

        Examples
        --------
        from elevenlabs import ElevenLabs
        from elevenlabs.environment import ElevenLabsEnvironment

        client = ElevenLabs(
            environment=ElevenLabsEnvironment.PRODUCTION,
        )
        client.reception.staff.get(
            staff_id="staff_4801jx8k3m5n7p9q2r4s6t8v0w2y",
            xi_workspace_id="xi-workspace-id",
        )
        """

        Validator(str).validate(staff_id, "staff_id")
        Validator(str).validate(xi_workspace_id, "xi_workspace_id")

        resolved_config = self._get_resolved_config(self._get_config, request_options)

        serialized_request = (
            Serializer(
                f"{self._resolve_base_url(resolved_config) or ElevenLabsEnvironment.DEFAULT.url}/v1/reception/staff/{{staff_id}}",
                [],
                resolved_config,
            )
            .add_header("xi-api-key", self._global_headers.get("xi-api-key"))
            .add_header("xi-workspace-id", xi_workspace_id)
            .add_path("staff_id", staff_id)
            .serialize()
            .set_method("GET")
        )

        response, status, _ = self.send_request(serialized_request)
        return _typing_cast(
            ReceptionStaffResource,
            (
                None
                if response in (b"", "")
                else (
                    ReceptionStaffResource.model_validate(response)
                    if should_validate_response(resolved_config)
                    else construct_lenient(ReceptionStaffResource, response)
                )
            ),
        )

    @cast_models
    def update(
        self,
        staff_id: str,
        *,
        xi_workspace_id: str,
        groups: Optional[List[ReceptionGroupMembership]] = SENTINEL,
        ungrouped_rank: Union[int, None] = SENTINEL,
        name: Optional[str] = SENTINEL,
        description: Optional[str] = SENTINEL,
        is_active: Optional[bool] = SENTINEL,
        email: Optional[str] = SENTINEL,
        phone: Optional[str] = SENTINEL,
        sms_notifications_opted_in: Optional[bool] = SENTINEL,
        photo_url: Union[str, None] = SENTINEL,
        location_id: Union[str, None] = SENTINEL,
        working_hours: Optional[WorkingHours] = SENTINEL,
        display_on_booking_page: Optional[bool] = SENTINEL,
        customer_facing_name: Optional[str] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> ReceptionStaffResource:
        """
        Update an existing staff member. Only the fields sent are changed.

        Parameters
        ----------
        staff_id : str
            ID of the staff member. Returned when you create one; list them with `GET /v1/reception/staff`.

        xi_workspace_id : str
            The customer workspace a reseller's API key acts on.

        groups : typing.Optional[typing.Sequence[ReceptionGroupMembership]]
            Group memberships for this item. Each entry carries the group label and the item's 0-based rank within that group.

        ungrouped_rank : typing.Optional[int]
            Display position among items with no group; `null` sorts last. Change it with the reorder endpoint.

        name : typing.Optional[str]

        description : typing.Optional[str]

        is_active : typing.Optional[bool]
            Whether the staff member can be booked. Inactive staff keep their booking history.

        email : typing.Optional[str]
            Email address of the staff member.

        phone : typing.Optional[str]

        sms_notifications_opted_in : typing.Optional[bool]
            Whether this staff member currently receives SMS booking notifications. Defaults to opted out — a staff member must be explicitly opted in; flipped to False automatically when they reply STOP to the workspace number.

        photo_url : typing.Optional[str]
            URL of a photo of the staff member.

        location_id : typing.Optional[str]
            Location this staff member is assigned to; empty means available at all locations.

        working_hours : typing.Optional[WorkingHours]
            Custom working hours for this staff member. Null means follow the assigned location's operating_hours (requires location_id).

        display_on_booking_page : typing.Optional[bool]
            Whether customers can see and pick this staff member by name on the booking page. False keeps them bookable, just not shown by name.

        customer_facing_name : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ReceptionStaffResource
            Successful Response

        Examples
        --------
        from elevenlabs import ElevenLabs
        from elevenlabs.environment import ElevenLabsEnvironment

        client = ElevenLabs(
            environment=ElevenLabsEnvironment.PRODUCTION,
        )
        client.reception.staff.update(
            staff_id="staff_4801jx8k3m5n7p9q2r4s6t8v0w2y",
            xi_workspace_id="xi-workspace-id",
            email="jane@example.com",
        )
        """

        Validator(str).validate(staff_id, "staff_id")
        Validator(str).validate(xi_workspace_id, "xi_workspace_id")

        resolved_config = self._get_resolved_config(
            self._update_config, request_options
        )

        request_body = build_request_model(
            ReceptionUpdateStaffRequestPatch,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "groups": groups,
                        "ungrouped_rank": ungrouped_rank,
                        "name": name,
                        "description": description,
                        "is_active": is_active,
                        "email": email,
                        "phone": phone,
                        "sms_notifications_opted_in": sms_notifications_opted_in,
                        "photo_url": photo_url,
                        "location_id": location_id,
                        "working_hours": working_hours,
                        "display_on_booking_page": display_on_booking_page,
                        "customer_facing_name": customer_facing_name,
                    }.items()
                    if v is not SENTINEL
                }
            ),
        )
        Validator(ReceptionUpdateStaffRequestPatch).validate(
            request_body, "request_body"
        )
        serialized_request = (
            Serializer(
                f"{self._resolve_base_url(resolved_config) or ElevenLabsEnvironment.DEFAULT.url}/v1/reception/staff/{{staff_id}}",
                [],
                resolved_config,
            )
            .add_header("xi-api-key", self._global_headers.get("xi-api-key"))
            .add_header("xi-workspace-id", xi_workspace_id)
            .add_path("staff_id", staff_id)
            .serialize()
            .set_method("PUT")
            .set_body(request_body)
        )

        response, status, _ = self.send_request(serialized_request)
        return _typing_cast(
            ReceptionStaffResource,
            (
                None
                if response in (b"", "")
                else (
                    ReceptionStaffResource.model_validate(response)
                    if should_validate_response(resolved_config)
                    else construct_lenient(ReceptionStaffResource, response)
                )
            ),
        )

    @cast_models
    def delete(
        self,
        staff_id: str,
        *,
        xi_workspace_id: str,
        request_options: Optional[RequestOptions] = None,
    ) -> dict:
        """
        Delete a staff member

        Parameters
        ----------
        staff_id : str
            ID of the staff member. Returned when you create one; list them with `GET /v1/reception/staff`.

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
        client.reception.staff.delete(
            staff_id="staff_4801jx8k3m5n7p9q2r4s6t8v0w2y",
            xi_workspace_id="xi-workspace-id",
        )
        """

        Validator(str).validate(staff_id, "staff_id")
        Validator(str).validate(xi_workspace_id, "xi_workspace_id")

        resolved_config = self._get_resolved_config(
            self._delete_config, request_options
        )

        serialized_request = (
            Serializer(
                f"{self._resolve_base_url(resolved_config) or ElevenLabsEnvironment.DEFAULT.url}/v1/reception/staff/{{staff_id}}",
                [],
                resolved_config,
            )
            .add_header("xi-api-key", self._global_headers.get("xi-api-key"))
            .add_header("xi-workspace-id", xi_workspace_id)
            .add_path("staff_id", staff_id)
            .serialize()
            .set_method("DELETE")
        )

        response, status, _ = self.send_request(serialized_request)
        return _typing_cast(dict, response)


class RawStaffClient:
    """
    Raw-response client for StaffClient.

    Each method delegates to the matching :class:`StaffClient` method and wraps the result in
    an ``HttpResponse[T]`` so callers can read ``.data`` alongside ``.status_code`` and
    ``.headers``.
    """

    def __init__(self, client: StaffClient):
        self._client = client
        self._client_wrapper = client._client_wrapper

    def list(
        self, *, xi_workspace_id: str, request_options: Optional[RequestOptions] = None
    ) -> HttpResponse[List[ReceptionStaffResource]]:
        data = StaffClient.list(
            self._client,
            xi_workspace_id=xi_workspace_id,
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)

    def create(
        self,
        *,
        name: str,
        xi_workspace_id: str,
        groups: Optional[List[ReceptionGroupMembership]] = SENTINEL,
        ungrouped_rank: Union[int, None] = SENTINEL,
        description: Optional[str] = SENTINEL,
        is_active: Optional[bool] = SENTINEL,
        email: Optional[str] = SENTINEL,
        phone: Optional[str] = SENTINEL,
        sms_notifications_opted_in: Optional[bool] = SENTINEL,
        photo_url: Union[str, None] = SENTINEL,
        location_id: Union[str, None] = SENTINEL,
        working_hours: Optional[WorkingHours] = SENTINEL,
        display_on_booking_page: Optional[bool] = SENTINEL,
        customer_facing_name: Optional[str] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[ReceptionStaffResource]:
        data = StaffClient.create(
            self._client,
            name=name,
            xi_workspace_id=xi_workspace_id,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "groups": groups,
                        "ungrouped_rank": ungrouped_rank,
                        "description": description,
                        "is_active": is_active,
                        "email": email,
                        "phone": phone,
                        "sms_notifications_opted_in": sms_notifications_opted_in,
                        "photo_url": photo_url,
                        "location_id": location_id,
                        "working_hours": working_hours,
                        "display_on_booking_page": display_on_booking_page,
                        "customer_facing_name": customer_facing_name,
                    }.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)

    def get(
        self,
        staff_id: str,
        *,
        xi_workspace_id: str,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[ReceptionStaffResource]:
        data = StaffClient.get(
            self._client,
            staff_id,
            xi_workspace_id=xi_workspace_id,
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)

    def update(
        self,
        staff_id: str,
        *,
        xi_workspace_id: str,
        groups: Optional[List[ReceptionGroupMembership]] = SENTINEL,
        ungrouped_rank: Union[int, None] = SENTINEL,
        name: Optional[str] = SENTINEL,
        description: Optional[str] = SENTINEL,
        is_active: Optional[bool] = SENTINEL,
        email: Optional[str] = SENTINEL,
        phone: Optional[str] = SENTINEL,
        sms_notifications_opted_in: Optional[bool] = SENTINEL,
        photo_url: Union[str, None] = SENTINEL,
        location_id: Union[str, None] = SENTINEL,
        working_hours: Optional[WorkingHours] = SENTINEL,
        display_on_booking_page: Optional[bool] = SENTINEL,
        customer_facing_name: Optional[str] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[ReceptionStaffResource]:
        data = StaffClient.update(
            self._client,
            staff_id,
            xi_workspace_id=xi_workspace_id,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "groups": groups,
                        "ungrouped_rank": ungrouped_rank,
                        "name": name,
                        "description": description,
                        "is_active": is_active,
                        "email": email,
                        "phone": phone,
                        "sms_notifications_opted_in": sms_notifications_opted_in,
                        "photo_url": photo_url,
                        "location_id": location_id,
                        "working_hours": working_hours,
                        "display_on_booking_page": display_on_booking_page,
                        "customer_facing_name": customer_facing_name,
                    }.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)

    def delete(
        self,
        staff_id: str,
        *,
        xi_workspace_id: str,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[dict]:
        data = StaffClient.delete(
            self._client,
            staff_id,
            xi_workspace_id=xi_workspace_id,
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)


class AsyncStaffClient(StaffClient):
    """
    Async wrapper for StaffClient. Mirrors the sync client's endpoints (awaitable) and, for a
    resource with sub-resources, its lazy child accessors (returning the async child clients).
    """

    @property
    def with_raw_response(self) -> "AsyncRawStaffClient":  # type: ignore[override]
        """
        Returns an async raw-response client whose methods mirror this resource but return
        ``HttpResponse[T]`` (parsed body plus the raw status code and headers).
        """
        return AsyncRawStaffClient(self)

    def list(  # type: ignore[override]
        self, *, xi_workspace_id: str, request_options: Optional[RequestOptions] = None
    ) -> Awaitable[List[ReceptionStaffResource]]:
        """
        Get all staff for the current workspace

        Parameters
        ----------
        xi_workspace_id : str
            The customer workspace a reseller's API key acts on.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[ReceptionStaffResource]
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
            await client.reception.staff.list(
                xi_workspace_id="xi-workspace-id",
            )


        asyncio.run(main())
        """
        return to_async(super().list)(
            xi_workspace_id=xi_workspace_id, request_options=request_options
        )

    def create(  # type: ignore[override]
        self,
        *,
        name: str,
        xi_workspace_id: str,
        groups: Optional[List[ReceptionGroupMembership]] = SENTINEL,
        ungrouped_rank: Union[int, None] = SENTINEL,
        description: Optional[str] = SENTINEL,
        is_active: Optional[bool] = SENTINEL,
        email: Optional[str] = SENTINEL,
        phone: Optional[str] = SENTINEL,
        sms_notifications_opted_in: Optional[bool] = SENTINEL,
        photo_url: Union[str, None] = SENTINEL,
        location_id: Union[str, None] = SENTINEL,
        working_hours: Optional[WorkingHours] = SENTINEL,
        display_on_booking_page: Optional[bool] = SENTINEL,
        customer_facing_name: Optional[str] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> Awaitable[ReceptionStaffResource]:
        """
        Create a new staff member

        Parameters
        ----------
        name : str

        xi_workspace_id : str
            The customer workspace a reseller's API key acts on.

        groups : typing.Optional[typing.Sequence[ReceptionGroupMembership]]
            Group memberships for this item. Each entry carries the group label and the item's 0-based rank within that group.

        ungrouped_rank : typing.Optional[int]
            Display position among items with no group; `null` sorts last. Change it with the reorder endpoint.

        description : typing.Optional[str]

        is_active : typing.Optional[bool]
            Whether the staff member can be booked. Inactive staff keep their booking history.

        email : typing.Optional[str]
            Email address of the staff member.

        phone : typing.Optional[str]

        sms_notifications_opted_in : typing.Optional[bool]
            Whether this staff member currently receives SMS booking notifications. Defaults to opted out — a staff member must be explicitly opted in; flipped to False automatically when they reply STOP to the workspace number.

        photo_url : typing.Optional[str]
            URL of a photo of the staff member.

        location_id : typing.Optional[str]
            Location this staff member is assigned to; empty means available at all locations.

        working_hours : typing.Optional[WorkingHours]
            Custom working hours for this staff member. Null means follow the assigned location's operating_hours (requires location_id).

        display_on_booking_page : typing.Optional[bool]
            Whether customers can see and pick this staff member by name on the booking page. False keeps them bookable, just not shown by name.

        customer_facing_name : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ReceptionStaffResource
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
            await client.reception.staff.create(
                xi_workspace_id="xi-workspace-id",
                name="tempor et quis",
                email="jane@example.com",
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
                        "groups": groups,
                        "ungrouped_rank": ungrouped_rank,
                        "description": description,
                        "is_active": is_active,
                        "email": email,
                        "phone": phone,
                        "sms_notifications_opted_in": sms_notifications_opted_in,
                        "photo_url": photo_url,
                        "location_id": location_id,
                        "working_hours": working_hours,
                        "display_on_booking_page": display_on_booking_page,
                        "customer_facing_name": customer_facing_name,
                    }.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )

    def get(  # type: ignore[override]
        self,
        staff_id: str,
        *,
        xi_workspace_id: str,
        request_options: Optional[RequestOptions] = None,
    ) -> Awaitable[ReceptionStaffResource]:
        """
        Get a specific staff member by ID

        Parameters
        ----------
        staff_id : str
            ID of the staff member. Returned when you create one; list them with `GET /v1/reception/staff`.

        xi_workspace_id : str
            The customer workspace a reseller's API key acts on.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ReceptionStaffResource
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
            await client.reception.staff.get(
                staff_id="staff_4801jx8k3m5n7p9q2r4s6t8v0w2y",
                xi_workspace_id="xi-workspace-id",
            )


        asyncio.run(main())
        """
        return to_async(super().get)(
            staff_id, xi_workspace_id=xi_workspace_id, request_options=request_options
        )

    def update(  # type: ignore[override]
        self,
        staff_id: str,
        *,
        xi_workspace_id: str,
        groups: Optional[List[ReceptionGroupMembership]] = SENTINEL,
        ungrouped_rank: Union[int, None] = SENTINEL,
        name: Optional[str] = SENTINEL,
        description: Optional[str] = SENTINEL,
        is_active: Optional[bool] = SENTINEL,
        email: Optional[str] = SENTINEL,
        phone: Optional[str] = SENTINEL,
        sms_notifications_opted_in: Optional[bool] = SENTINEL,
        photo_url: Union[str, None] = SENTINEL,
        location_id: Union[str, None] = SENTINEL,
        working_hours: Optional[WorkingHours] = SENTINEL,
        display_on_booking_page: Optional[bool] = SENTINEL,
        customer_facing_name: Optional[str] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> Awaitable[ReceptionStaffResource]:
        """
        Update an existing staff member. Only the fields sent are changed.

        Parameters
        ----------
        staff_id : str
            ID of the staff member. Returned when you create one; list them with `GET /v1/reception/staff`.

        xi_workspace_id : str
            The customer workspace a reseller's API key acts on.

        groups : typing.Optional[typing.Sequence[ReceptionGroupMembership]]
            Group memberships for this item. Each entry carries the group label and the item's 0-based rank within that group.

        ungrouped_rank : typing.Optional[int]
            Display position among items with no group; `null` sorts last. Change it with the reorder endpoint.

        name : typing.Optional[str]

        description : typing.Optional[str]

        is_active : typing.Optional[bool]
            Whether the staff member can be booked. Inactive staff keep their booking history.

        email : typing.Optional[str]
            Email address of the staff member.

        phone : typing.Optional[str]

        sms_notifications_opted_in : typing.Optional[bool]
            Whether this staff member currently receives SMS booking notifications. Defaults to opted out — a staff member must be explicitly opted in; flipped to False automatically when they reply STOP to the workspace number.

        photo_url : typing.Optional[str]
            URL of a photo of the staff member.

        location_id : typing.Optional[str]
            Location this staff member is assigned to; empty means available at all locations.

        working_hours : typing.Optional[WorkingHours]
            Custom working hours for this staff member. Null means follow the assigned location's operating_hours (requires location_id).

        display_on_booking_page : typing.Optional[bool]
            Whether customers can see and pick this staff member by name on the booking page. False keeps them bookable, just not shown by name.

        customer_facing_name : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ReceptionStaffResource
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
            await client.reception.staff.update(
                staff_id="staff_4801jx8k3m5n7p9q2r4s6t8v0w2y",
                xi_workspace_id="xi-workspace-id",
                email="jane@example.com",
            )


        asyncio.run(main())
        """
        return to_async(super().update)(
            staff_id,
            xi_workspace_id=xi_workspace_id,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "groups": groups,
                        "ungrouped_rank": ungrouped_rank,
                        "name": name,
                        "description": description,
                        "is_active": is_active,
                        "email": email,
                        "phone": phone,
                        "sms_notifications_opted_in": sms_notifications_opted_in,
                        "photo_url": photo_url,
                        "location_id": location_id,
                        "working_hours": working_hours,
                        "display_on_booking_page": display_on_booking_page,
                        "customer_facing_name": customer_facing_name,
                    }.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )

    def delete(  # type: ignore[override]
        self,
        staff_id: str,
        *,
        xi_workspace_id: str,
        request_options: Optional[RequestOptions] = None,
    ) -> Awaitable[dict]:
        """
        Delete a staff member

        Parameters
        ----------
        staff_id : str
            ID of the staff member. Returned when you create one; list them with `GET /v1/reception/staff`.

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
            await client.reception.staff.delete(
                staff_id="staff_4801jx8k3m5n7p9q2r4s6t8v0w2y",
                xi_workspace_id="xi-workspace-id",
            )


        asyncio.run(main())
        """
        return to_async(super().delete)(
            staff_id, xi_workspace_id=xi_workspace_id, request_options=request_options
        )


class AsyncRawStaffClient:
    """
    Async raw-response client for AsyncStaffClient.
    """

    def __init__(self, client: AsyncStaffClient):
        self._client = client
        self._client_wrapper = client._client_wrapper

    async def list(
        self, *, xi_workspace_id: str, request_options: Optional[RequestOptions] = None
    ) -> HttpResponse[List[ReceptionStaffResource]]:
        data = await AsyncStaffClient.list(
            self._client,
            xi_workspace_id=xi_workspace_id,
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)

    async def create(
        self,
        *,
        name: str,
        xi_workspace_id: str,
        groups: Optional[List[ReceptionGroupMembership]] = SENTINEL,
        ungrouped_rank: Union[int, None] = SENTINEL,
        description: Optional[str] = SENTINEL,
        is_active: Optional[bool] = SENTINEL,
        email: Optional[str] = SENTINEL,
        phone: Optional[str] = SENTINEL,
        sms_notifications_opted_in: Optional[bool] = SENTINEL,
        photo_url: Union[str, None] = SENTINEL,
        location_id: Union[str, None] = SENTINEL,
        working_hours: Optional[WorkingHours] = SENTINEL,
        display_on_booking_page: Optional[bool] = SENTINEL,
        customer_facing_name: Optional[str] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[ReceptionStaffResource]:
        data = await AsyncStaffClient.create(
            self._client,
            name=name,
            xi_workspace_id=xi_workspace_id,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "groups": groups,
                        "ungrouped_rank": ungrouped_rank,
                        "description": description,
                        "is_active": is_active,
                        "email": email,
                        "phone": phone,
                        "sms_notifications_opted_in": sms_notifications_opted_in,
                        "photo_url": photo_url,
                        "location_id": location_id,
                        "working_hours": working_hours,
                        "display_on_booking_page": display_on_booking_page,
                        "customer_facing_name": customer_facing_name,
                    }.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)

    async def get(
        self,
        staff_id: str,
        *,
        xi_workspace_id: str,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[ReceptionStaffResource]:
        data = await AsyncStaffClient.get(
            self._client,
            staff_id,
            xi_workspace_id=xi_workspace_id,
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)

    async def update(
        self,
        staff_id: str,
        *,
        xi_workspace_id: str,
        groups: Optional[List[ReceptionGroupMembership]] = SENTINEL,
        ungrouped_rank: Union[int, None] = SENTINEL,
        name: Optional[str] = SENTINEL,
        description: Optional[str] = SENTINEL,
        is_active: Optional[bool] = SENTINEL,
        email: Optional[str] = SENTINEL,
        phone: Optional[str] = SENTINEL,
        sms_notifications_opted_in: Optional[bool] = SENTINEL,
        photo_url: Union[str, None] = SENTINEL,
        location_id: Union[str, None] = SENTINEL,
        working_hours: Optional[WorkingHours] = SENTINEL,
        display_on_booking_page: Optional[bool] = SENTINEL,
        customer_facing_name: Optional[str] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[ReceptionStaffResource]:
        data = await AsyncStaffClient.update(
            self._client,
            staff_id,
            xi_workspace_id=xi_workspace_id,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "groups": groups,
                        "ungrouped_rank": ungrouped_rank,
                        "name": name,
                        "description": description,
                        "is_active": is_active,
                        "email": email,
                        "phone": phone,
                        "sms_notifications_opted_in": sms_notifications_opted_in,
                        "photo_url": photo_url,
                        "location_id": location_id,
                        "working_hours": working_hours,
                        "display_on_booking_page": display_on_booking_page,
                        "customer_facing_name": customer_facing_name,
                    }.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)

    async def delete(
        self,
        staff_id: str,
        *,
        xi_workspace_id: str,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[dict]:
        data = await AsyncStaffClient.delete(
            self._client,
            staff_id,
            xi_workspace_id=xi_workspace_id,
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)
