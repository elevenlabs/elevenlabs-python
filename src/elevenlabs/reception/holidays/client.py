from typing import Any, Optional, cast as _typing_cast, List, Union
from ...services.utils.validator import Validator
from ...services.utils.base_service import BaseService
from ...types.utils.sentinel import SENTINEL
from ...types.utils.cast_models import cast_models
from ...types.utils.base_model import construct_lenient
from ...types.utils.base_model import build_request_model
from ...types import (
    DateModel,
    HolidayResponseModel,
    HolidayType,
    HttpValidationError,
    ReceptionCreateHolidayRequest,
    ReceptionUpdateHolidayRequestPatch,
    TimeOffType,
    TimeRangeModel,
)
from ...net.transport.serializer import Serializer
from ...net.transport.http_response import HttpResponse
from ...net.sdk_config import should_validate_response
from ...net.sdk_config import SdkConfig
from ...net.environment.environment import ElevenLabsEnvironment
from ...core.request_options import RequestOptions
from ...services.async_.utils.to_async import to_async
from typing import Awaitable


class HolidaysClient(BaseService):
    """
    Fern-style resource client for HolidaysClient.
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
    def with_raw_response(self) -> "RawHolidaysClient":
        """
        Returns a raw-response client whose methods mirror this resource but return
        ``HttpResponse[T]`` (parsed body plus the raw status code and headers) instead of
        the bare deserialized body.
        """
        return RawHolidaysClient(self)

    @cast_models
    def list(
        self,
        *,
        xi_workspace_id: str,
        start_unix: Union[int, None] = SENTINEL,
        end_unix: Union[int, None] = SENTINEL,
        time_off_type: Union[TimeOffType, None] = SENTINEL,
        resource_id: Union[str, None] = SENTINEL,
        location_id: Union[str, None] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> List[HolidayResponseModel]:
        """
        Get all holidays/time-off entries for the current workspace with optional filters

        Parameters
        ----------
        xi_workspace_id : str
            The customer workspace a reseller's API key acts on.

        start_unix : typing.Optional[int]
            Filter entries overlapping from this timestamp

        end_unix : typing.Optional[int]
            Filter entries overlapping before this timestamp

        time_off_type : typing.Optional[TimeOffType]
            Filter by type: location, staff, or asset

        resource_id : typing.Optional[str]
            Filter by associated resource ID (staff/asset)

        location_id : typing.Optional[str]
            Filter by location ID

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[HolidayResponseModel]
            Successful Response

        Examples
        --------
        from elevenlabs import ElevenLabs
        from elevenlabs.environment import ElevenLabsEnvironment
        from elevenlabs.types import TimeOffType

        client = ElevenLabs(
            environment=ElevenLabsEnvironment.PRODUCTION,
        )
        client.reception.holidays.list(
            xi_workspace_id="xi-workspace-id",
            start_unix=10,
            end_unix=0,
            time_off_type="staff",
            resource_id="resource_id",
            location_id="location_id",
        )
        """

        Validator(str).validate(xi_workspace_id, "xi_workspace_id")
        Validator(int).is_optional().is_nullable().validate(start_unix, "start_unix")
        Validator(int).is_optional().is_nullable().validate(end_unix, "end_unix")
        Validator(TimeOffType).is_optional().is_nullable().validate(
            time_off_type, "time_off_type"
        )
        Validator(str).is_optional().is_nullable().validate(resource_id, "resource_id")
        Validator(str).is_optional().is_nullable().validate(location_id, "location_id")

        resolved_config = self._get_resolved_config(self._list_config, request_options)

        serialized_request = (
            Serializer(
                f"{self._resolve_base_url(resolved_config) or ElevenLabsEnvironment.DEFAULT.url}/v1/reception/holidays",
                [],
                resolved_config,
            )
            .add_header("xi-api-key", self._global_headers.get("xi-api-key"))
            .add_header("xi-workspace-id", xi_workspace_id)
            .add_query("start_unix", start_unix)
            .add_query("end_unix", end_unix)
            .add_query("time_off_type", time_off_type)
            .add_query("resource_id", resource_id)
            .add_query("location_id", location_id)
            .serialize()
            .set_method("GET")
        )

        response, status, _ = self.send_request(serialized_request)
        return _typing_cast(
            List[HolidayResponseModel],
            (
                [
                    HolidayResponseModel.model_validate(item)
                    for item in (response if isinstance(response, list) else [])
                ]
                if should_validate_response(resolved_config)
                else construct_lenient(
                    List[HolidayResponseModel],
                    (response if isinstance(response, list) else []),
                )
            ),
        )

    @cast_models
    def create(
        self,
        *,
        name: str,
        start_date: DateModel,
        end_date: DateModel,
        time_off_type: TimeOffType,
        xi_workspace_id: str,
        holiday_type: Optional[HolidayType] = SENTINEL,
        override_hours: Union[List[TimeRangeModel], None] = SENTINEL,
        resource_id: Union[str, None] = SENTINEL,
        location_id: Union[str, None] = SENTINEL,
        reason: Union[str, None] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HolidayResponseModel:
        """
        Create a new holiday

        Parameters
        ----------
        name : str
            Display name of the closure or time off.

        start_date : DateModel
            Represents a calendar date as individual numeric components.

        end_date : DateModel
            Represents a calendar date as individual numeric components.

        time_off_type : TimeOffType
            What a time-off entry blocks: a staff member, an asset, or a location.

        xi_workspace_id : str
            The customer workspace a reseller's API key acts on.

        holiday_type : typing.Optional[HolidayType]
            Whether the entry closes the target for the whole range or replaces its working hours.

        override_hours : typing.Optional[typing.Sequence[TimeRangeModel]]
            Replacement working hours when holiday_type is 'override'.

        resource_id : typing.Optional[str]
            The staff member or asset ID; required when time_off_type is 'staff' or 'asset'.

        location_id : typing.Optional[str]
            For LOCATION type: the location this closure applies to.

        reason : typing.Optional[str]
            Optional note on why the closure or time off happens, up to 500 characters.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HolidayResponseModel
            Successful Response

        Examples
        --------
        from elevenlabs import ElevenLabs
        from elevenlabs.environment import ElevenLabsEnvironment

        client = ElevenLabs(
            environment=ElevenLabsEnvironment.PRODUCTION,
        )
        client.reception.holidays.create(
            xi_workspace_id="xi-workspace-id",
            name="Christmas Eve",
            start_date={
                "year": 2026,
                "month": 12,
                "day": 25
            },
            end_date={
                "year": 2026,
                "month": 12,
                "day": 25
            },
            override_hours=[
                {
                    "start_hour": 9,
                    "start_minute": 2,
                    "end_hour": 17,
                    "end_minute": 30
                }
            ],
            time_off_type="staff",
        )
        """

        Validator(str).validate(xi_workspace_id, "xi_workspace_id")

        resolved_config = self._get_resolved_config(
            self._create_config, request_options
        )

        request_body = build_request_model(
            ReceptionCreateHolidayRequest,
            name=name,
            start_date=start_date,
            end_date=end_date,
            time_off_type=time_off_type,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "holiday_type": holiday_type,
                        "override_hours": override_hours,
                        "resource_id": resource_id,
                        "location_id": location_id,
                        "reason": reason,
                    }.items()
                    if v is not SENTINEL
                }
            ),
        )
        Validator(ReceptionCreateHolidayRequest).validate(request_body, "request_body")
        serialized_request = (
            Serializer(
                f"{self._resolve_base_url(resolved_config) or ElevenLabsEnvironment.DEFAULT.url}/v1/reception/holidays",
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
            HolidayResponseModel,
            (
                None
                if response in (b"", "")
                else (
                    HolidayResponseModel.model_validate(response)
                    if should_validate_response(resolved_config)
                    else construct_lenient(HolidayResponseModel, response)
                )
            ),
        )

    @cast_models
    def get(
        self,
        holiday_id: str,
        *,
        xi_workspace_id: str,
        request_options: Optional[RequestOptions] = None,
    ) -> HolidayResponseModel:
        """
        Get a specific holiday by ID

        Parameters
        ----------
        holiday_id : str
            ID of the holiday or time-off entry. Returned when you create one; list them with `GET /v1/reception/holidays`.

        xi_workspace_id : str
            The customer workspace a reseller's API key acts on.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HolidayResponseModel
            Successful Response

        Examples
        --------
        from elevenlabs import ElevenLabs
        from elevenlabs.environment import ElevenLabsEnvironment

        client = ElevenLabs(
            environment=ElevenLabsEnvironment.PRODUCTION,
        )
        client.reception.holidays.get(
            holiday_id="holiday_4801jx8k3m5n7p9q2r4s6t8v0w2y",
            xi_workspace_id="xi-workspace-id",
        )
        """

        Validator(str).validate(holiday_id, "holiday_id")
        Validator(str).validate(xi_workspace_id, "xi_workspace_id")

        resolved_config = self._get_resolved_config(self._get_config, request_options)

        serialized_request = (
            Serializer(
                f"{self._resolve_base_url(resolved_config) or ElevenLabsEnvironment.DEFAULT.url}/v1/reception/holidays/{{holiday_id}}",
                [],
                resolved_config,
            )
            .add_header("xi-api-key", self._global_headers.get("xi-api-key"))
            .add_header("xi-workspace-id", xi_workspace_id)
            .add_path("holiday_id", holiday_id)
            .serialize()
            .set_method("GET")
        )

        response, status, _ = self.send_request(serialized_request)
        return _typing_cast(
            HolidayResponseModel,
            (
                None
                if response in (b"", "")
                else (
                    HolidayResponseModel.model_validate(response)
                    if should_validate_response(resolved_config)
                    else construct_lenient(HolidayResponseModel, response)
                )
            ),
        )

    @cast_models
    def update(
        self,
        holiday_id: str,
        *,
        xi_workspace_id: str,
        name: Optional[str] = SENTINEL,
        start_date: Optional[DateModel] = SENTINEL,
        end_date: Optional[DateModel] = SENTINEL,
        holiday_type: Optional[HolidayType] = SENTINEL,
        override_hours: Union[List[TimeRangeModel], None] = SENTINEL,
        time_off_type: Optional[TimeOffType] = SENTINEL,
        resource_id: Union[str, None] = SENTINEL,
        location_id: Union[str, None] = SENTINEL,
        reason: Union[str, None] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HolidayResponseModel:
        """
        Update an existing holiday. Only the fields sent are changed.

        Parameters
        ----------
        holiday_id : str
            ID of the holiday or time-off entry. Returned when you create one; list them with `GET /v1/reception/holidays`.

        xi_workspace_id : str
            The customer workspace a reseller's API key acts on.

        name : typing.Optional[str]
            Display name of the closure or time off.

        start_date : typing.Optional[DateModel]
            Represents a calendar date as individual numeric components.

        end_date : typing.Optional[DateModel]
            Represents a calendar date as individual numeric components.

        holiday_type : typing.Optional[HolidayType]
            Whether the entry closes the target for the whole range or replaces its working hours.

        override_hours : typing.Optional[typing.Sequence[TimeRangeModel]]
            Replacement working hours when holiday_type is 'override'.

        time_off_type : typing.Optional[TimeOffType]
            What a time-off entry blocks: a staff member, an asset, or a location.

        resource_id : typing.Optional[str]
            The staff member or asset ID; required when time_off_type is 'staff' or 'asset'.

        location_id : typing.Optional[str]
            For LOCATION type: the location this closure applies to.

        reason : typing.Optional[str]
            Optional note on why the closure or time off happens, up to 500 characters.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HolidayResponseModel
            Successful Response

        Examples
        --------
        from elevenlabs import ElevenLabs
        from elevenlabs.environment import ElevenLabsEnvironment

        client = ElevenLabs(
            environment=ElevenLabsEnvironment.PRODUCTION,
        )
        client.reception.holidays.update(
            holiday_id="holiday_4801jx8k3m5n7p9q2r4s6t8v0w2y",
            xi_workspace_id="xi-workspace-id",
            name="Christmas Eve",
            start_date={
                "year": 2026,
                "month": 12,
                "day": 25
            },
            end_date={
                "year": 2026,
                "month": 12,
                "day": 25
            },
            override_hours=[
                {
                    "start_hour": 9,
                    "start_minute": 2,
                    "end_hour": 17,
                    "end_minute": 30
                }
            ],
        )
        """

        Validator(str).validate(holiday_id, "holiday_id")
        Validator(str).validate(xi_workspace_id, "xi_workspace_id")

        resolved_config = self._get_resolved_config(
            self._update_config, request_options
        )

        request_body = build_request_model(
            ReceptionUpdateHolidayRequestPatch,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "name": name,
                        "start_date": start_date,
                        "end_date": end_date,
                        "holiday_type": holiday_type,
                        "override_hours": override_hours,
                        "time_off_type": time_off_type,
                        "resource_id": resource_id,
                        "location_id": location_id,
                        "reason": reason,
                    }.items()
                    if v is not SENTINEL
                }
            ),
        )
        Validator(ReceptionUpdateHolidayRequestPatch).validate(
            request_body, "request_body"
        )
        serialized_request = (
            Serializer(
                f"{self._resolve_base_url(resolved_config) or ElevenLabsEnvironment.DEFAULT.url}/v1/reception/holidays/{{holiday_id}}",
                [],
                resolved_config,
            )
            .add_header("xi-api-key", self._global_headers.get("xi-api-key"))
            .add_header("xi-workspace-id", xi_workspace_id)
            .add_path("holiday_id", holiday_id)
            .serialize()
            .set_method("PUT")
            .set_body(request_body)
        )

        response, status, _ = self.send_request(serialized_request)
        return _typing_cast(
            HolidayResponseModel,
            (
                None
                if response in (b"", "")
                else (
                    HolidayResponseModel.model_validate(response)
                    if should_validate_response(resolved_config)
                    else construct_lenient(HolidayResponseModel, response)
                )
            ),
        )

    @cast_models
    def delete(
        self,
        holiday_id: str,
        *,
        xi_workspace_id: str,
        request_options: Optional[RequestOptions] = None,
    ) -> dict:
        """
        Delete a holiday

        Parameters
        ----------
        holiday_id : str
            ID of the holiday or time-off entry. Returned when you create one; list them with `GET /v1/reception/holidays`.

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
        client.reception.holidays.delete(
            holiday_id="holiday_4801jx8k3m5n7p9q2r4s6t8v0w2y",
            xi_workspace_id="xi-workspace-id",
        )
        """

        Validator(str).validate(holiday_id, "holiday_id")
        Validator(str).validate(xi_workspace_id, "xi_workspace_id")

        resolved_config = self._get_resolved_config(
            self._delete_config, request_options
        )

        serialized_request = (
            Serializer(
                f"{self._resolve_base_url(resolved_config) or ElevenLabsEnvironment.DEFAULT.url}/v1/reception/holidays/{{holiday_id}}",
                [],
                resolved_config,
            )
            .add_header("xi-api-key", self._global_headers.get("xi-api-key"))
            .add_header("xi-workspace-id", xi_workspace_id)
            .add_path("holiday_id", holiday_id)
            .serialize()
            .set_method("DELETE")
        )

        response, status, _ = self.send_request(serialized_request)
        return _typing_cast(dict, response)


class RawHolidaysClient:
    """
    Raw-response client for HolidaysClient.

    Each method delegates to the matching :class:`HolidaysClient` method and wraps the result in
    an ``HttpResponse[T]`` so callers can read ``.data`` alongside ``.status_code`` and
    ``.headers``.
    """

    def __init__(self, client: HolidaysClient):
        self._client = client
        self._client_wrapper = client._client_wrapper

    def list(
        self,
        *,
        xi_workspace_id: str,
        start_unix: Union[int, None] = SENTINEL,
        end_unix: Union[int, None] = SENTINEL,
        time_off_type: Union[TimeOffType, None] = SENTINEL,
        resource_id: Union[str, None] = SENTINEL,
        location_id: Union[str, None] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[List[HolidayResponseModel]]:
        data = HolidaysClient.list(
            self._client,
            xi_workspace_id=xi_workspace_id,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "start_unix": start_unix,
                        "end_unix": end_unix,
                        "time_off_type": time_off_type,
                        "resource_id": resource_id,
                        "location_id": location_id,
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
        start_date: DateModel,
        end_date: DateModel,
        time_off_type: TimeOffType,
        xi_workspace_id: str,
        holiday_type: Optional[HolidayType] = SENTINEL,
        override_hours: Union[List[TimeRangeModel], None] = SENTINEL,
        resource_id: Union[str, None] = SENTINEL,
        location_id: Union[str, None] = SENTINEL,
        reason: Union[str, None] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[HolidayResponseModel]:
        data = HolidaysClient.create(
            self._client,
            name=name,
            start_date=start_date,
            end_date=end_date,
            time_off_type=time_off_type,
            xi_workspace_id=xi_workspace_id,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "holiday_type": holiday_type,
                        "override_hours": override_hours,
                        "resource_id": resource_id,
                        "location_id": location_id,
                        "reason": reason,
                    }.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)

    def get(
        self,
        holiday_id: str,
        *,
        xi_workspace_id: str,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[HolidayResponseModel]:
        data = HolidaysClient.get(
            self._client,
            holiday_id,
            xi_workspace_id=xi_workspace_id,
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)

    def update(
        self,
        holiday_id: str,
        *,
        xi_workspace_id: str,
        name: Optional[str] = SENTINEL,
        start_date: Optional[DateModel] = SENTINEL,
        end_date: Optional[DateModel] = SENTINEL,
        holiday_type: Optional[HolidayType] = SENTINEL,
        override_hours: Union[List[TimeRangeModel], None] = SENTINEL,
        time_off_type: Optional[TimeOffType] = SENTINEL,
        resource_id: Union[str, None] = SENTINEL,
        location_id: Union[str, None] = SENTINEL,
        reason: Union[str, None] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[HolidayResponseModel]:
        data = HolidaysClient.update(
            self._client,
            holiday_id,
            xi_workspace_id=xi_workspace_id,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "name": name,
                        "start_date": start_date,
                        "end_date": end_date,
                        "holiday_type": holiday_type,
                        "override_hours": override_hours,
                        "time_off_type": time_off_type,
                        "resource_id": resource_id,
                        "location_id": location_id,
                        "reason": reason,
                    }.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)

    def delete(
        self,
        holiday_id: str,
        *,
        xi_workspace_id: str,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[dict]:
        data = HolidaysClient.delete(
            self._client,
            holiday_id,
            xi_workspace_id=xi_workspace_id,
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)


class AsyncHolidaysClient(HolidaysClient):
    """
    Async wrapper for HolidaysClient. Mirrors the sync client's endpoints (awaitable) and, for a
    resource with sub-resources, its lazy child accessors (returning the async child clients).
    """

    @property
    def with_raw_response(self) -> "AsyncRawHolidaysClient":  # type: ignore[override]
        """
        Returns an async raw-response client whose methods mirror this resource but return
        ``HttpResponse[T]`` (parsed body plus the raw status code and headers).
        """
        return AsyncRawHolidaysClient(self)

    def list(  # type: ignore[override]
        self,
        *,
        xi_workspace_id: str,
        start_unix: Union[int, None] = SENTINEL,
        end_unix: Union[int, None] = SENTINEL,
        time_off_type: Union[TimeOffType, None] = SENTINEL,
        resource_id: Union[str, None] = SENTINEL,
        location_id: Union[str, None] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> Awaitable[List[HolidayResponseModel]]:
        """
        Get all holidays/time-off entries for the current workspace with optional filters

        Parameters
        ----------
        xi_workspace_id : str
            The customer workspace a reseller's API key acts on.

        start_unix : typing.Optional[int]
            Filter entries overlapping from this timestamp

        end_unix : typing.Optional[int]
            Filter entries overlapping before this timestamp

        time_off_type : typing.Optional[TimeOffType]
            Filter by type: location, staff, or asset

        resource_id : typing.Optional[str]
            Filter by associated resource ID (staff/asset)

        location_id : typing.Optional[str]
            Filter by location ID

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[HolidayResponseModel]
            Successful Response

        Examples
        --------
        import asyncio

        from elevenlabs import AsyncElevenLabs
        from elevenlabs.environment import ElevenLabsEnvironment
        from elevenlabs.types import TimeOffType

        client = AsyncElevenLabs(
            environment=ElevenLabsEnvironment.PRODUCTION,
        )


        async def main() -> None:
            await client.reception.holidays.list(
                xi_workspace_id="xi-workspace-id",
                start_unix=10,
                end_unix=0,
                time_off_type="staff",
                resource_id="resource_id",
                location_id="location_id",
            )


        asyncio.run(main())
        """
        return to_async(super().list)(
            xi_workspace_id=xi_workspace_id,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "start_unix": start_unix,
                        "end_unix": end_unix,
                        "time_off_type": time_off_type,
                        "resource_id": resource_id,
                        "location_id": location_id,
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
        start_date: DateModel,
        end_date: DateModel,
        time_off_type: TimeOffType,
        xi_workspace_id: str,
        holiday_type: Optional[HolidayType] = SENTINEL,
        override_hours: Union[List[TimeRangeModel], None] = SENTINEL,
        resource_id: Union[str, None] = SENTINEL,
        location_id: Union[str, None] = SENTINEL,
        reason: Union[str, None] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> Awaitable[HolidayResponseModel]:
        """
        Create a new holiday

        Parameters
        ----------
        name : str
            Display name of the closure or time off.

        start_date : DateModel
            Represents a calendar date as individual numeric components.

        end_date : DateModel
            Represents a calendar date as individual numeric components.

        time_off_type : TimeOffType
            What a time-off entry blocks: a staff member, an asset, or a location.

        xi_workspace_id : str
            The customer workspace a reseller's API key acts on.

        holiday_type : typing.Optional[HolidayType]
            Whether the entry closes the target for the whole range or replaces its working hours.

        override_hours : typing.Optional[typing.Sequence[TimeRangeModel]]
            Replacement working hours when holiday_type is 'override'.

        resource_id : typing.Optional[str]
            The staff member or asset ID; required when time_off_type is 'staff' or 'asset'.

        location_id : typing.Optional[str]
            For LOCATION type: the location this closure applies to.

        reason : typing.Optional[str]
            Optional note on why the closure or time off happens, up to 500 characters.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HolidayResponseModel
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
            await client.reception.holidays.create(
                xi_workspace_id="xi-workspace-id",
                name="Christmas Eve",
                start_date={
                    "year": 2026,
                    "month": 12,
                    "day": 25
                },
                end_date={
                    "year": 2026,
                    "month": 12,
                    "day": 25
                },
                override_hours=[
                    {
                        "start_hour": 9,
                        "start_minute": 2,
                        "end_hour": 17,
                        "end_minute": 30
                    }
                ],
                time_off_type="staff",
            )


        asyncio.run(main())
        """
        return to_async(super().create)(
            name=name,
            start_date=start_date,
            end_date=end_date,
            time_off_type=time_off_type,
            xi_workspace_id=xi_workspace_id,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "holiday_type": holiday_type,
                        "override_hours": override_hours,
                        "resource_id": resource_id,
                        "location_id": location_id,
                        "reason": reason,
                    }.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )

    def get(  # type: ignore[override]
        self,
        holiday_id: str,
        *,
        xi_workspace_id: str,
        request_options: Optional[RequestOptions] = None,
    ) -> Awaitable[HolidayResponseModel]:
        """
        Get a specific holiday by ID

        Parameters
        ----------
        holiday_id : str
            ID of the holiday or time-off entry. Returned when you create one; list them with `GET /v1/reception/holidays`.

        xi_workspace_id : str
            The customer workspace a reseller's API key acts on.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HolidayResponseModel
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
            await client.reception.holidays.get(
                holiday_id="holiday_4801jx8k3m5n7p9q2r4s6t8v0w2y",
                xi_workspace_id="xi-workspace-id",
            )


        asyncio.run(main())
        """
        return to_async(super().get)(
            holiday_id, xi_workspace_id=xi_workspace_id, request_options=request_options
        )

    def update(  # type: ignore[override]
        self,
        holiday_id: str,
        *,
        xi_workspace_id: str,
        name: Optional[str] = SENTINEL,
        start_date: Optional[DateModel] = SENTINEL,
        end_date: Optional[DateModel] = SENTINEL,
        holiday_type: Optional[HolidayType] = SENTINEL,
        override_hours: Union[List[TimeRangeModel], None] = SENTINEL,
        time_off_type: Optional[TimeOffType] = SENTINEL,
        resource_id: Union[str, None] = SENTINEL,
        location_id: Union[str, None] = SENTINEL,
        reason: Union[str, None] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> Awaitable[HolidayResponseModel]:
        """
        Update an existing holiday. Only the fields sent are changed.

        Parameters
        ----------
        holiday_id : str
            ID of the holiday or time-off entry. Returned when you create one; list them with `GET /v1/reception/holidays`.

        xi_workspace_id : str
            The customer workspace a reseller's API key acts on.

        name : typing.Optional[str]
            Display name of the closure or time off.

        start_date : typing.Optional[DateModel]
            Represents a calendar date as individual numeric components.

        end_date : typing.Optional[DateModel]
            Represents a calendar date as individual numeric components.

        holiday_type : typing.Optional[HolidayType]
            Whether the entry closes the target for the whole range or replaces its working hours.

        override_hours : typing.Optional[typing.Sequence[TimeRangeModel]]
            Replacement working hours when holiday_type is 'override'.

        time_off_type : typing.Optional[TimeOffType]
            What a time-off entry blocks: a staff member, an asset, or a location.

        resource_id : typing.Optional[str]
            The staff member or asset ID; required when time_off_type is 'staff' or 'asset'.

        location_id : typing.Optional[str]
            For LOCATION type: the location this closure applies to.

        reason : typing.Optional[str]
            Optional note on why the closure or time off happens, up to 500 characters.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HolidayResponseModel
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
            await client.reception.holidays.update(
                holiday_id="holiday_4801jx8k3m5n7p9q2r4s6t8v0w2y",
                xi_workspace_id="xi-workspace-id",
                name="Christmas Eve",
                start_date={
                    "year": 2026,
                    "month": 12,
                    "day": 25
                },
                end_date={
                    "year": 2026,
                    "month": 12,
                    "day": 25
                },
                override_hours=[
                    {
                        "start_hour": 9,
                        "start_minute": 2,
                        "end_hour": 17,
                        "end_minute": 30
                    }
                ],
            )


        asyncio.run(main())
        """
        return to_async(super().update)(
            holiday_id,
            xi_workspace_id=xi_workspace_id,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "name": name,
                        "start_date": start_date,
                        "end_date": end_date,
                        "holiday_type": holiday_type,
                        "override_hours": override_hours,
                        "time_off_type": time_off_type,
                        "resource_id": resource_id,
                        "location_id": location_id,
                        "reason": reason,
                    }.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )

    def delete(  # type: ignore[override]
        self,
        holiday_id: str,
        *,
        xi_workspace_id: str,
        request_options: Optional[RequestOptions] = None,
    ) -> Awaitable[dict]:
        """
        Delete a holiday

        Parameters
        ----------
        holiday_id : str
            ID of the holiday or time-off entry. Returned when you create one; list them with `GET /v1/reception/holidays`.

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
            await client.reception.holidays.delete(
                holiday_id="holiday_4801jx8k3m5n7p9q2r4s6t8v0w2y",
                xi_workspace_id="xi-workspace-id",
            )


        asyncio.run(main())
        """
        return to_async(super().delete)(
            holiday_id, xi_workspace_id=xi_workspace_id, request_options=request_options
        )


class AsyncRawHolidaysClient:
    """
    Async raw-response client for AsyncHolidaysClient.
    """

    def __init__(self, client: AsyncHolidaysClient):
        self._client = client
        self._client_wrapper = client._client_wrapper

    async def list(
        self,
        *,
        xi_workspace_id: str,
        start_unix: Union[int, None] = SENTINEL,
        end_unix: Union[int, None] = SENTINEL,
        time_off_type: Union[TimeOffType, None] = SENTINEL,
        resource_id: Union[str, None] = SENTINEL,
        location_id: Union[str, None] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[List[HolidayResponseModel]]:
        data = await AsyncHolidaysClient.list(
            self._client,
            xi_workspace_id=xi_workspace_id,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "start_unix": start_unix,
                        "end_unix": end_unix,
                        "time_off_type": time_off_type,
                        "resource_id": resource_id,
                        "location_id": location_id,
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
        start_date: DateModel,
        end_date: DateModel,
        time_off_type: TimeOffType,
        xi_workspace_id: str,
        holiday_type: Optional[HolidayType] = SENTINEL,
        override_hours: Union[List[TimeRangeModel], None] = SENTINEL,
        resource_id: Union[str, None] = SENTINEL,
        location_id: Union[str, None] = SENTINEL,
        reason: Union[str, None] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[HolidayResponseModel]:
        data = await AsyncHolidaysClient.create(
            self._client,
            name=name,
            start_date=start_date,
            end_date=end_date,
            time_off_type=time_off_type,
            xi_workspace_id=xi_workspace_id,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "holiday_type": holiday_type,
                        "override_hours": override_hours,
                        "resource_id": resource_id,
                        "location_id": location_id,
                        "reason": reason,
                    }.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)

    async def get(
        self,
        holiday_id: str,
        *,
        xi_workspace_id: str,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[HolidayResponseModel]:
        data = await AsyncHolidaysClient.get(
            self._client,
            holiday_id,
            xi_workspace_id=xi_workspace_id,
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)

    async def update(
        self,
        holiday_id: str,
        *,
        xi_workspace_id: str,
        name: Optional[str] = SENTINEL,
        start_date: Optional[DateModel] = SENTINEL,
        end_date: Optional[DateModel] = SENTINEL,
        holiday_type: Optional[HolidayType] = SENTINEL,
        override_hours: Union[List[TimeRangeModel], None] = SENTINEL,
        time_off_type: Optional[TimeOffType] = SENTINEL,
        resource_id: Union[str, None] = SENTINEL,
        location_id: Union[str, None] = SENTINEL,
        reason: Union[str, None] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[HolidayResponseModel]:
        data = await AsyncHolidaysClient.update(
            self._client,
            holiday_id,
            xi_workspace_id=xi_workspace_id,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "name": name,
                        "start_date": start_date,
                        "end_date": end_date,
                        "holiday_type": holiday_type,
                        "override_hours": override_hours,
                        "time_off_type": time_off_type,
                        "resource_id": resource_id,
                        "location_id": location_id,
                        "reason": reason,
                    }.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)

    async def delete(
        self,
        holiday_id: str,
        *,
        xi_workspace_id: str,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[dict]:
        data = await AsyncHolidaysClient.delete(
            self._client,
            holiday_id,
            xi_workspace_id=xi_workspace_id,
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)
