from typing import Any, Optional, cast as _typing_cast, List, Union
from ...services.utils.validator import Validator
from ...services.utils.base_service import BaseService
from ...types.utils.sentinel import SENTINEL
from ...types.utils.cast_models import cast_models
from ...types.utils.base_model import construct_lenient
from ...types.utils.base_model import build_request_model
from ...types import (
    HttpValidationError,
    ReceptionLocationRequest,
    ReceptionLocationRequestPatch,
    ReceptionLocationResponse,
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


class LocationsClient(BaseService):
    """
    Fern-style resource client for LocationsClient.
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
    def with_raw_response(self) -> "RawLocationsClient":
        """
        Returns a raw-response client whose methods mirror this resource but return
        ``HttpResponse[T]`` (parsed body plus the raw status code and headers) instead of
        the bare deserialized body.
        """
        return RawLocationsClient(self)

    @cast_models
    def list(
        self, *, xi_workspace_id: str, request_options: Optional[RequestOptions] = None
    ) -> List[ReceptionLocationResponse]:
        """
        List all business locations.

        Parameters
        ----------
        xi_workspace_id : str
            The customer workspace a reseller's API key acts on.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[ReceptionLocationResponse]
            Successful Response

        Examples
        --------
        from elevenlabs import ElevenLabs
        from elevenlabs.environment import ElevenLabsEnvironment

        client = ElevenLabs(
            environment=ElevenLabsEnvironment.PRODUCTION,
        )
        client.reception.locations.list(
            xi_workspace_id="xi-workspace-id",
        )
        """

        Validator(str).validate(xi_workspace_id, "xi_workspace_id")

        resolved_config = self._get_resolved_config(self._list_config, request_options)

        serialized_request = (
            Serializer(
                f"{self._resolve_base_url(resolved_config) or ElevenLabsEnvironment.DEFAULT.url}/v1/reception/locations",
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
            List[ReceptionLocationResponse],
            (
                [
                    ReceptionLocationResponse.model_validate(item)
                    for item in (response if isinstance(response, list) else [])
                ]
                if should_validate_response(resolved_config)
                else construct_lenient(
                    List[ReceptionLocationResponse],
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
        address: Optional[str] = SENTINEL,
        notes: Optional[str] = SENTINEL,
        operating_hours: Optional[WorkingHours] = SENTINEL,
        customer_facing_name: Optional[str] = SENTINEL,
        max_concurrent_appointments: Optional[int] = SENTINEL,
        is_active: Optional[bool] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> ReceptionLocationResponse:
        """
        Add a new business location.

        Parameters
        ----------
        name : str

        xi_workspace_id : str
            The customer workspace a reseller's API key acts on.

        address : typing.Optional[str]

        notes : typing.Optional[str]

        operating_hours : typing.Optional[WorkingHours]
            Per-location operating hours. On create, omit to have the server prefill from the most recently added active location.

        customer_facing_name : typing.Optional[str]

        max_concurrent_appointments : typing.Optional[int]
            Maximum number of appointments that may overlap at this location at a single instant. Only enforced while the booking page setting concurrent_limit_enabled is on.

        is_active : typing.Optional[bool]
            Whether the location is active. Inactive locations take no bookings.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ReceptionLocationResponse
            Successful Response

        Examples
        --------
        from elevenlabs import ElevenLabs
        from elevenlabs.environment import ElevenLabsEnvironment

        client = ElevenLabs(
            environment=ElevenLabsEnvironment.PRODUCTION,
        )
        client.reception.locations.create(
            xi_workspace_id="xi-workspace-id",
            name="mollit est ali",
            max_concurrent_appointments=3,
        )
        """

        Validator(str).validate(xi_workspace_id, "xi_workspace_id")

        resolved_config = self._get_resolved_config(
            self._create_config, request_options
        )

        request_body = build_request_model(
            ReceptionLocationRequest,
            name=name,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "address": address,
                        "notes": notes,
                        "operating_hours": operating_hours,
                        "customer_facing_name": customer_facing_name,
                        "max_concurrent_appointments": max_concurrent_appointments,
                        "is_active": is_active,
                    }.items()
                    if v is not SENTINEL
                }
            ),
        )
        Validator(ReceptionLocationRequest).validate(request_body, "request_body")
        serialized_request = (
            Serializer(
                f"{self._resolve_base_url(resolved_config) or ElevenLabsEnvironment.DEFAULT.url}/v1/reception/locations",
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
            ReceptionLocationResponse,
            (
                None
                if response in (b"", "")
                else (
                    ReceptionLocationResponse.model_validate(response)
                    if should_validate_response(resolved_config)
                    else construct_lenient(ReceptionLocationResponse, response)
                )
            ),
        )

    @cast_models
    def get(
        self,
        location_id: str,
        *,
        xi_workspace_id: str,
        request_options: Optional[RequestOptions] = None,
    ) -> ReceptionLocationResponse:
        """
        Get a single location by ID.

        Parameters
        ----------
        location_id : str
            ID of the location. Returned when you create one; list them with `GET /v1/reception/locations`.

        xi_workspace_id : str
            The customer workspace a reseller's API key acts on.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ReceptionLocationResponse
            Successful Response

        Examples
        --------
        from elevenlabs import ElevenLabs
        from elevenlabs.environment import ElevenLabsEnvironment

        client = ElevenLabs(
            environment=ElevenLabsEnvironment.PRODUCTION,
        )
        client.reception.locations.get(
            location_id="location_4801jx8k3m5n7p9q2r4s6t8v0w2y",
            xi_workspace_id="xi-workspace-id",
        )
        """

        Validator(str).validate(location_id, "location_id")
        Validator(str).validate(xi_workspace_id, "xi_workspace_id")

        resolved_config = self._get_resolved_config(self._get_config, request_options)

        serialized_request = (
            Serializer(
                f"{self._resolve_base_url(resolved_config) or ElevenLabsEnvironment.DEFAULT.url}/v1/reception/locations/{{location_id}}",
                [],
                resolved_config,
            )
            .add_header("xi-api-key", self._global_headers.get("xi-api-key"))
            .add_header("xi-workspace-id", xi_workspace_id)
            .add_path("location_id", location_id)
            .serialize()
            .set_method("GET")
        )

        response, status, _ = self.send_request(serialized_request)
        return _typing_cast(
            ReceptionLocationResponse,
            (
                None
                if response in (b"", "")
                else (
                    ReceptionLocationResponse.model_validate(response)
                    if should_validate_response(resolved_config)
                    else construct_lenient(ReceptionLocationResponse, response)
                )
            ),
        )

    @cast_models
    def update(
        self,
        location_id: str,
        *,
        xi_workspace_id: str,
        name: Optional[str] = SENTINEL,
        address: Optional[str] = SENTINEL,
        notes: Optional[str] = SENTINEL,
        operating_hours: Optional[WorkingHours] = SENTINEL,
        customer_facing_name: Optional[str] = SENTINEL,
        max_concurrent_appointments: Optional[int] = SENTINEL,
        is_active: Optional[bool] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> ReceptionLocationResponse:
        """
        Update an existing location. Only the fields sent are changed.

        Parameters
        ----------
        location_id : str
            ID of the location. Returned when you create one; list them with `GET /v1/reception/locations`.

        xi_workspace_id : str
            The customer workspace a reseller's API key acts on.

        name : typing.Optional[str]

        address : typing.Optional[str]

        notes : typing.Optional[str]

        operating_hours : typing.Optional[WorkingHours]
            Per-location operating hours. On create, omit to have the server prefill from the most recently added active location.

        customer_facing_name : typing.Optional[str]

        max_concurrent_appointments : typing.Optional[int]
            Maximum number of appointments that may overlap at this location at a single instant. Only enforced while the booking page setting concurrent_limit_enabled is on.

        is_active : typing.Optional[bool]
            Whether the location is active. Inactive locations take no bookings.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ReceptionLocationResponse
            Successful Response

        Examples
        --------
        from elevenlabs import ElevenLabs
        from elevenlabs.environment import ElevenLabsEnvironment

        client = ElevenLabs(
            environment=ElevenLabsEnvironment.PRODUCTION,
        )
        client.reception.locations.update(
            location_id="location_4801jx8k3m5n7p9q2r4s6t8v0w2y",
            xi_workspace_id="xi-workspace-id",
            max_concurrent_appointments=3,
        )
        """

        Validator(str).validate(location_id, "location_id")
        Validator(str).validate(xi_workspace_id, "xi_workspace_id")

        resolved_config = self._get_resolved_config(
            self._update_config, request_options
        )

        request_body = build_request_model(
            ReceptionLocationRequestPatch,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "name": name,
                        "address": address,
                        "notes": notes,
                        "operating_hours": operating_hours,
                        "customer_facing_name": customer_facing_name,
                        "max_concurrent_appointments": max_concurrent_appointments,
                        "is_active": is_active,
                    }.items()
                    if v is not SENTINEL
                }
            ),
        )
        Validator(ReceptionLocationRequestPatch).validate(request_body, "request_body")
        serialized_request = (
            Serializer(
                f"{self._resolve_base_url(resolved_config) or ElevenLabsEnvironment.DEFAULT.url}/v1/reception/locations/{{location_id}}",
                [],
                resolved_config,
            )
            .add_header("xi-api-key", self._global_headers.get("xi-api-key"))
            .add_header("xi-workspace-id", xi_workspace_id)
            .add_path("location_id", location_id)
            .serialize()
            .set_method("PUT")
            .set_body(request_body)
        )

        response, status, _ = self.send_request(serialized_request)
        return _typing_cast(
            ReceptionLocationResponse,
            (
                None
                if response in (b"", "")
                else (
                    ReceptionLocationResponse.model_validate(response)
                    if should_validate_response(resolved_config)
                    else construct_lenient(ReceptionLocationResponse, response)
                )
            ),
        )

    @cast_models
    def delete(
        self,
        location_id: str,
        *,
        xi_workspace_id: str,
        request_options: Optional[RequestOptions] = None,
    ) -> dict:
        """
        Delete a location.

        Parameters
        ----------
        location_id : str
            ID of the location. Returned when you create one; list them with `GET /v1/reception/locations`.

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
        client.reception.locations.delete(
            location_id="location_4801jx8k3m5n7p9q2r4s6t8v0w2y",
            xi_workspace_id="xi-workspace-id",
        )
        """

        Validator(str).validate(location_id, "location_id")
        Validator(str).validate(xi_workspace_id, "xi_workspace_id")

        resolved_config = self._get_resolved_config(
            self._delete_config, request_options
        )

        serialized_request = (
            Serializer(
                f"{self._resolve_base_url(resolved_config) or ElevenLabsEnvironment.DEFAULT.url}/v1/reception/locations/{{location_id}}",
                [],
                resolved_config,
            )
            .add_header("xi-api-key", self._global_headers.get("xi-api-key"))
            .add_header("xi-workspace-id", xi_workspace_id)
            .add_path("location_id", location_id)
            .serialize()
            .set_method("DELETE")
        )

        response, status, _ = self.send_request(serialized_request)
        return _typing_cast(dict, response)


class RawLocationsClient:
    """
    Raw-response client for LocationsClient.

    Each method delegates to the matching :class:`LocationsClient` method and wraps the result in
    an ``HttpResponse[T]`` so callers can read ``.data`` alongside ``.status_code`` and
    ``.headers``.
    """

    def __init__(self, client: LocationsClient):
        self._client = client
        self._client_wrapper = client._client_wrapper

    def list(
        self, *, xi_workspace_id: str, request_options: Optional[RequestOptions] = None
    ) -> HttpResponse[List[ReceptionLocationResponse]]:
        data = LocationsClient.list(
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
        address: Optional[str] = SENTINEL,
        notes: Optional[str] = SENTINEL,
        operating_hours: Optional[WorkingHours] = SENTINEL,
        customer_facing_name: Optional[str] = SENTINEL,
        max_concurrent_appointments: Optional[int] = SENTINEL,
        is_active: Optional[bool] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[ReceptionLocationResponse]:
        data = LocationsClient.create(
            self._client,
            name=name,
            xi_workspace_id=xi_workspace_id,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "address": address,
                        "notes": notes,
                        "operating_hours": operating_hours,
                        "customer_facing_name": customer_facing_name,
                        "max_concurrent_appointments": max_concurrent_appointments,
                        "is_active": is_active,
                    }.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)

    def get(
        self,
        location_id: str,
        *,
        xi_workspace_id: str,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[ReceptionLocationResponse]:
        data = LocationsClient.get(
            self._client,
            location_id,
            xi_workspace_id=xi_workspace_id,
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)

    def update(
        self,
        location_id: str,
        *,
        xi_workspace_id: str,
        name: Optional[str] = SENTINEL,
        address: Optional[str] = SENTINEL,
        notes: Optional[str] = SENTINEL,
        operating_hours: Optional[WorkingHours] = SENTINEL,
        customer_facing_name: Optional[str] = SENTINEL,
        max_concurrent_appointments: Optional[int] = SENTINEL,
        is_active: Optional[bool] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[ReceptionLocationResponse]:
        data = LocationsClient.update(
            self._client,
            location_id,
            xi_workspace_id=xi_workspace_id,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "name": name,
                        "address": address,
                        "notes": notes,
                        "operating_hours": operating_hours,
                        "customer_facing_name": customer_facing_name,
                        "max_concurrent_appointments": max_concurrent_appointments,
                        "is_active": is_active,
                    }.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)

    def delete(
        self,
        location_id: str,
        *,
        xi_workspace_id: str,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[dict]:
        data = LocationsClient.delete(
            self._client,
            location_id,
            xi_workspace_id=xi_workspace_id,
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)


class AsyncLocationsClient(LocationsClient):
    """
    Async wrapper for LocationsClient. Mirrors the sync client's endpoints (awaitable) and, for a
    resource with sub-resources, its lazy child accessors (returning the async child clients).
    """

    @property
    def with_raw_response(self) -> "AsyncRawLocationsClient":  # type: ignore[override]
        """
        Returns an async raw-response client whose methods mirror this resource but return
        ``HttpResponse[T]`` (parsed body plus the raw status code and headers).
        """
        return AsyncRawLocationsClient(self)

    def list(  # type: ignore[override]
        self, *, xi_workspace_id: str, request_options: Optional[RequestOptions] = None
    ) -> Awaitable[List[ReceptionLocationResponse]]:
        """
        List all business locations.

        Parameters
        ----------
        xi_workspace_id : str
            The customer workspace a reseller's API key acts on.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[ReceptionLocationResponse]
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
            await client.reception.locations.list(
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
        address: Optional[str] = SENTINEL,
        notes: Optional[str] = SENTINEL,
        operating_hours: Optional[WorkingHours] = SENTINEL,
        customer_facing_name: Optional[str] = SENTINEL,
        max_concurrent_appointments: Optional[int] = SENTINEL,
        is_active: Optional[bool] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> Awaitable[ReceptionLocationResponse]:
        """
        Add a new business location.

        Parameters
        ----------
        name : str

        xi_workspace_id : str
            The customer workspace a reseller's API key acts on.

        address : typing.Optional[str]

        notes : typing.Optional[str]

        operating_hours : typing.Optional[WorkingHours]
            Per-location operating hours. On create, omit to have the server prefill from the most recently added active location.

        customer_facing_name : typing.Optional[str]

        max_concurrent_appointments : typing.Optional[int]
            Maximum number of appointments that may overlap at this location at a single instant. Only enforced while the booking page setting concurrent_limit_enabled is on.

        is_active : typing.Optional[bool]
            Whether the location is active. Inactive locations take no bookings.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ReceptionLocationResponse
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
            await client.reception.locations.create(
                xi_workspace_id="xi-workspace-id",
                name="mollit est ali",
                max_concurrent_appointments=3,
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
                        "address": address,
                        "notes": notes,
                        "operating_hours": operating_hours,
                        "customer_facing_name": customer_facing_name,
                        "max_concurrent_appointments": max_concurrent_appointments,
                        "is_active": is_active,
                    }.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )

    def get(  # type: ignore[override]
        self,
        location_id: str,
        *,
        xi_workspace_id: str,
        request_options: Optional[RequestOptions] = None,
    ) -> Awaitable[ReceptionLocationResponse]:
        """
        Get a single location by ID.

        Parameters
        ----------
        location_id : str
            ID of the location. Returned when you create one; list them with `GET /v1/reception/locations`.

        xi_workspace_id : str
            The customer workspace a reseller's API key acts on.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ReceptionLocationResponse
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
            await client.reception.locations.get(
                location_id="location_4801jx8k3m5n7p9q2r4s6t8v0w2y",
                xi_workspace_id="xi-workspace-id",
            )


        asyncio.run(main())
        """
        return to_async(super().get)(
            location_id,
            xi_workspace_id=xi_workspace_id,
            request_options=request_options,
        )

    def update(  # type: ignore[override]
        self,
        location_id: str,
        *,
        xi_workspace_id: str,
        name: Optional[str] = SENTINEL,
        address: Optional[str] = SENTINEL,
        notes: Optional[str] = SENTINEL,
        operating_hours: Optional[WorkingHours] = SENTINEL,
        customer_facing_name: Optional[str] = SENTINEL,
        max_concurrent_appointments: Optional[int] = SENTINEL,
        is_active: Optional[bool] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> Awaitable[ReceptionLocationResponse]:
        """
        Update an existing location. Only the fields sent are changed.

        Parameters
        ----------
        location_id : str
            ID of the location. Returned when you create one; list them with `GET /v1/reception/locations`.

        xi_workspace_id : str
            The customer workspace a reseller's API key acts on.

        name : typing.Optional[str]

        address : typing.Optional[str]

        notes : typing.Optional[str]

        operating_hours : typing.Optional[WorkingHours]
            Per-location operating hours. On create, omit to have the server prefill from the most recently added active location.

        customer_facing_name : typing.Optional[str]

        max_concurrent_appointments : typing.Optional[int]
            Maximum number of appointments that may overlap at this location at a single instant. Only enforced while the booking page setting concurrent_limit_enabled is on.

        is_active : typing.Optional[bool]
            Whether the location is active. Inactive locations take no bookings.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ReceptionLocationResponse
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
            await client.reception.locations.update(
                location_id="location_4801jx8k3m5n7p9q2r4s6t8v0w2y",
                xi_workspace_id="xi-workspace-id",
                max_concurrent_appointments=3,
            )


        asyncio.run(main())
        """
        return to_async(super().update)(
            location_id,
            xi_workspace_id=xi_workspace_id,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "name": name,
                        "address": address,
                        "notes": notes,
                        "operating_hours": operating_hours,
                        "customer_facing_name": customer_facing_name,
                        "max_concurrent_appointments": max_concurrent_appointments,
                        "is_active": is_active,
                    }.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )

    def delete(  # type: ignore[override]
        self,
        location_id: str,
        *,
        xi_workspace_id: str,
        request_options: Optional[RequestOptions] = None,
    ) -> Awaitable[dict]:
        """
        Delete a location.

        Parameters
        ----------
        location_id : str
            ID of the location. Returned when you create one; list them with `GET /v1/reception/locations`.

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
            await client.reception.locations.delete(
                location_id="location_4801jx8k3m5n7p9q2r4s6t8v0w2y",
                xi_workspace_id="xi-workspace-id",
            )


        asyncio.run(main())
        """
        return to_async(super().delete)(
            location_id,
            xi_workspace_id=xi_workspace_id,
            request_options=request_options,
        )


class AsyncRawLocationsClient:
    """
    Async raw-response client for AsyncLocationsClient.
    """

    def __init__(self, client: AsyncLocationsClient):
        self._client = client
        self._client_wrapper = client._client_wrapper

    async def list(
        self, *, xi_workspace_id: str, request_options: Optional[RequestOptions] = None
    ) -> HttpResponse[List[ReceptionLocationResponse]]:
        data = await AsyncLocationsClient.list(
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
        address: Optional[str] = SENTINEL,
        notes: Optional[str] = SENTINEL,
        operating_hours: Optional[WorkingHours] = SENTINEL,
        customer_facing_name: Optional[str] = SENTINEL,
        max_concurrent_appointments: Optional[int] = SENTINEL,
        is_active: Optional[bool] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[ReceptionLocationResponse]:
        data = await AsyncLocationsClient.create(
            self._client,
            name=name,
            xi_workspace_id=xi_workspace_id,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "address": address,
                        "notes": notes,
                        "operating_hours": operating_hours,
                        "customer_facing_name": customer_facing_name,
                        "max_concurrent_appointments": max_concurrent_appointments,
                        "is_active": is_active,
                    }.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)

    async def get(
        self,
        location_id: str,
        *,
        xi_workspace_id: str,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[ReceptionLocationResponse]:
        data = await AsyncLocationsClient.get(
            self._client,
            location_id,
            xi_workspace_id=xi_workspace_id,
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)

    async def update(
        self,
        location_id: str,
        *,
        xi_workspace_id: str,
        name: Optional[str] = SENTINEL,
        address: Optional[str] = SENTINEL,
        notes: Optional[str] = SENTINEL,
        operating_hours: Optional[WorkingHours] = SENTINEL,
        customer_facing_name: Optional[str] = SENTINEL,
        max_concurrent_appointments: Optional[int] = SENTINEL,
        is_active: Optional[bool] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[ReceptionLocationResponse]:
        data = await AsyncLocationsClient.update(
            self._client,
            location_id,
            xi_workspace_id=xi_workspace_id,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "name": name,
                        "address": address,
                        "notes": notes,
                        "operating_hours": operating_hours,
                        "customer_facing_name": customer_facing_name,
                        "max_concurrent_appointments": max_concurrent_appointments,
                        "is_active": is_active,
                    }.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)

    async def delete(
        self,
        location_id: str,
        *,
        xi_workspace_id: str,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[dict]:
        data = await AsyncLocationsClient.delete(
            self._client,
            location_id,
            xi_workspace_id=xi_workspace_id,
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)
