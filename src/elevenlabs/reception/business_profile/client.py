from typing import Any, Optional, cast as _typing_cast, Union
from ...services.utils.validator import Validator
from ...services.utils.base_service import BaseService
from ...types.utils.sentinel import SENTINEL
from ...types.utils.cast_models import cast_models
from ...types.utils.base_model import construct_lenient
from ...types.utils.base_model import build_request_model
from ...types import (
    HttpValidationError,
    ReceptionAgentInfoResponse,
    ReceptionUpdateAgentInfoRequest,
    ReceptionUpdateAgentInfoRequestCurrency,
    ToolCallSoundType,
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


class BusinessProfileClient(BaseService):
    """
    Fern-style resource client for BusinessProfileClient.
    Exposes this resource's endpoints and, when the resource has sub-resources, lazy
    accessors to its child clients (`client.<parent>.<child>.method(...)`).
    Inherits authentication, base-url and request handling from BaseService.
    """

    def __init__(self, *args, **kwargs):
        """Initialize the resource client, its child clients and method-level configs."""
        super().__init__(*args, **kwargs)
        self._raw_client = self.with_raw_response
        self._get_config: SdkConfig = {}
        self._update_config: SdkConfig = {}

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

    @property
    def with_raw_response(self) -> "RawBusinessProfileClient":
        """
        Returns a raw-response client whose methods mirror this resource but return
        ``HttpResponse[T]`` (parsed body plus the raw status code and headers) instead of
        the bare deserialized body.
        """
        return RawBusinessProfileClient(self)

    @cast_models
    def get(
        self, *, xi_workspace_id: str, request_options: Optional[RequestOptions] = None
    ) -> ReceptionAgentInfoResponse:
        """
        Get the business profile the receptionists answer from, with the current time in the business's timezone.

        Parameters
        ----------
        xi_workspace_id : str
            The customer workspace a reseller's API key acts on.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ReceptionAgentInfoResponse
            Successful Response

        Examples
        --------
        from elevenlabs import ElevenLabs
        from elevenlabs.environment import ElevenLabsEnvironment

        client = ElevenLabs(
            environment=ElevenLabsEnvironment.PRODUCTION,
        )
        client.reception.business_profile.get(
            xi_workspace_id="xi-workspace-id",
        )
        """

        Validator(str).validate(xi_workspace_id, "xi_workspace_id")

        resolved_config = self._get_resolved_config(self._get_config, request_options)

        serialized_request = (
            Serializer(
                f"{self._resolve_base_url(resolved_config) or ElevenLabsEnvironment.DEFAULT.url}/v1/reception/agent-info",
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
            ReceptionAgentInfoResponse,
            (
                None
                if response in (b"", "")
                else (
                    ReceptionAgentInfoResponse.model_validate(response)
                    if should_validate_response(resolved_config)
                    else construct_lenient(ReceptionAgentInfoResponse, response)
                )
            ),
        )

    @cast_models
    def update(
        self,
        *,
        xi_workspace_id: str,
        business_name: Optional[str] = SENTINEL,
        business_country: Union[str, None] = SENTINEL,
        business_description: Optional[str] = SENTINEL,
        timezone: Optional[str] = SENTINEL,
        currency: Optional[ReceptionUpdateAgentInfoRequestCurrency] = SENTINEL,
        operating_hours: Optional[WorkingHours] = SENTINEL,
        tool_call_sound: Optional[ToolCallSoundType] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> ReceptionAgentInfoResponse:
        """
        Update the business profile. Every receptionist is updated to match.

        Parameters
        ----------
        xi_workspace_id : str
            The customer workspace a reseller's API key acts on.

        business_name : typing.Optional[str]
            Name of the business.

        business_country : typing.Optional[str]
            ISO 3166-1 alpha-2 country code where the business is based (e.g. 'US', 'PL', 'DE').

        business_description : typing.Optional[str]
            What the business does, given to the receptionist.

        timezone : typing.Optional[str]
            IANA timezone of the business.

        currency : typing.Optional[ReceptionUpdateAgentInfoRequestCurrency]
            Currency code for all prices (ISO 4217)

        operating_hours : typing.Optional[WorkingHours]

        tool_call_sound : typing.Optional[ToolCallSoundType]
            Ambient sound played while any receptionist runs a tool (e.g. checking availability or looking up a client), filling the silence callers would otherwise hear. One sound for the whole workspace, because custom webhook and MCP tools are shared by every receptionist. Off when null.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ReceptionAgentInfoResponse
            Successful Response

        Examples
        --------
        from elevenlabs import ElevenLabs
        from elevenlabs.environment import ElevenLabsEnvironment

        client = ElevenLabs(
            environment=ElevenLabsEnvironment.PRODUCTION,
        )
        client.reception.business_profile.update(
            xi_workspace_id="xi-workspace-id",
            business_name="Bloom Salon",
            business_description="A hair salon offering cuts, color and styling.",
            timezone="America/New_York",
        )
        """

        Validator(str).validate(xi_workspace_id, "xi_workspace_id")

        resolved_config = self._get_resolved_config(
            self._update_config, request_options
        )

        request_body = build_request_model(
            ReceptionUpdateAgentInfoRequest,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "business_name": business_name,
                        "business_country": business_country,
                        "business_description": business_description,
                        "timezone": timezone,
                        "currency": currency,
                        "operating_hours": operating_hours,
                        "tool_call_sound": tool_call_sound,
                    }.items()
                    if v is not SENTINEL
                }
            ),
        )
        Validator(ReceptionUpdateAgentInfoRequest).validate(
            request_body, "request_body"
        )
        serialized_request = (
            Serializer(
                f"{self._resolve_base_url(resolved_config) or ElevenLabsEnvironment.DEFAULT.url}/v1/reception/agent-info",
                [],
                resolved_config,
            )
            .add_header("xi-api-key", self._global_headers.get("xi-api-key"))
            .add_header("xi-workspace-id", xi_workspace_id)
            .serialize()
            .set_method("PUT")
            .set_body(request_body)
        )

        response, status, _ = self.send_request(serialized_request)
        return _typing_cast(
            ReceptionAgentInfoResponse,
            (
                None
                if response in (b"", "")
                else (
                    ReceptionAgentInfoResponse.model_validate(response)
                    if should_validate_response(resolved_config)
                    else construct_lenient(ReceptionAgentInfoResponse, response)
                )
            ),
        )


class RawBusinessProfileClient:
    """
    Raw-response client for BusinessProfileClient.

    Each method delegates to the matching :class:`BusinessProfileClient` method and wraps the result in
    an ``HttpResponse[T]`` so callers can read ``.data`` alongside ``.status_code`` and
    ``.headers``.
    """

    def __init__(self, client: BusinessProfileClient):
        self._client = client
        self._client_wrapper = client._client_wrapper

    def get(
        self, *, xi_workspace_id: str, request_options: Optional[RequestOptions] = None
    ) -> HttpResponse[ReceptionAgentInfoResponse]:
        data = BusinessProfileClient.get(
            self._client,
            xi_workspace_id=xi_workspace_id,
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)

    def update(
        self,
        *,
        xi_workspace_id: str,
        business_name: Optional[str] = SENTINEL,
        business_country: Union[str, None] = SENTINEL,
        business_description: Optional[str] = SENTINEL,
        timezone: Optional[str] = SENTINEL,
        currency: Optional[ReceptionUpdateAgentInfoRequestCurrency] = SENTINEL,
        operating_hours: Optional[WorkingHours] = SENTINEL,
        tool_call_sound: Optional[ToolCallSoundType] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[ReceptionAgentInfoResponse]:
        data = BusinessProfileClient.update(
            self._client,
            xi_workspace_id=xi_workspace_id,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "business_name": business_name,
                        "business_country": business_country,
                        "business_description": business_description,
                        "timezone": timezone,
                        "currency": currency,
                        "operating_hours": operating_hours,
                        "tool_call_sound": tool_call_sound,
                    }.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)


class AsyncBusinessProfileClient(BusinessProfileClient):
    """
    Async wrapper for BusinessProfileClient. Mirrors the sync client's endpoints (awaitable) and, for a
    resource with sub-resources, its lazy child accessors (returning the async child clients).
    """

    @property
    def with_raw_response(self) -> "AsyncRawBusinessProfileClient":  # type: ignore[override]
        """
        Returns an async raw-response client whose methods mirror this resource but return
        ``HttpResponse[T]`` (parsed body plus the raw status code and headers).
        """
        return AsyncRawBusinessProfileClient(self)

    def get(  # type: ignore[override]
        self, *, xi_workspace_id: str, request_options: Optional[RequestOptions] = None
    ) -> Awaitable[ReceptionAgentInfoResponse]:
        """
        Get the business profile the receptionists answer from, with the current time in the business's timezone.

        Parameters
        ----------
        xi_workspace_id : str
            The customer workspace a reseller's API key acts on.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ReceptionAgentInfoResponse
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
            await client.reception.business_profile.get(
                xi_workspace_id="xi-workspace-id",
            )


        asyncio.run(main())
        """
        return to_async(super().get)(
            xi_workspace_id=xi_workspace_id, request_options=request_options
        )

    def update(  # type: ignore[override]
        self,
        *,
        xi_workspace_id: str,
        business_name: Optional[str] = SENTINEL,
        business_country: Union[str, None] = SENTINEL,
        business_description: Optional[str] = SENTINEL,
        timezone: Optional[str] = SENTINEL,
        currency: Optional[ReceptionUpdateAgentInfoRequestCurrency] = SENTINEL,
        operating_hours: Optional[WorkingHours] = SENTINEL,
        tool_call_sound: Optional[ToolCallSoundType] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> Awaitable[ReceptionAgentInfoResponse]:
        """
        Update the business profile. Every receptionist is updated to match.

        Parameters
        ----------
        xi_workspace_id : str
            The customer workspace a reseller's API key acts on.

        business_name : typing.Optional[str]
            Name of the business.

        business_country : typing.Optional[str]
            ISO 3166-1 alpha-2 country code where the business is based (e.g. 'US', 'PL', 'DE').

        business_description : typing.Optional[str]
            What the business does, given to the receptionist.

        timezone : typing.Optional[str]
            IANA timezone of the business.

        currency : typing.Optional[ReceptionUpdateAgentInfoRequestCurrency]
            Currency code for all prices (ISO 4217)

        operating_hours : typing.Optional[WorkingHours]

        tool_call_sound : typing.Optional[ToolCallSoundType]
            Ambient sound played while any receptionist runs a tool (e.g. checking availability or looking up a client), filling the silence callers would otherwise hear. One sound for the whole workspace, because custom webhook and MCP tools are shared by every receptionist. Off when null.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ReceptionAgentInfoResponse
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
            await client.reception.business_profile.update(
                xi_workspace_id="xi-workspace-id",
                business_name="Bloom Salon",
                business_description="A hair salon offering cuts, color and styling.",
                timezone="America/New_York",
            )


        asyncio.run(main())
        """
        return to_async(super().update)(
            xi_workspace_id=xi_workspace_id,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "business_name": business_name,
                        "business_country": business_country,
                        "business_description": business_description,
                        "timezone": timezone,
                        "currency": currency,
                        "operating_hours": operating_hours,
                        "tool_call_sound": tool_call_sound,
                    }.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )


class AsyncRawBusinessProfileClient:
    """
    Async raw-response client for AsyncBusinessProfileClient.
    """

    def __init__(self, client: AsyncBusinessProfileClient):
        self._client = client
        self._client_wrapper = client._client_wrapper

    async def get(
        self, *, xi_workspace_id: str, request_options: Optional[RequestOptions] = None
    ) -> HttpResponse[ReceptionAgentInfoResponse]:
        data = await AsyncBusinessProfileClient.get(
            self._client,
            xi_workspace_id=xi_workspace_id,
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)

    async def update(
        self,
        *,
        xi_workspace_id: str,
        business_name: Optional[str] = SENTINEL,
        business_country: Union[str, None] = SENTINEL,
        business_description: Optional[str] = SENTINEL,
        timezone: Optional[str] = SENTINEL,
        currency: Optional[ReceptionUpdateAgentInfoRequestCurrency] = SENTINEL,
        operating_hours: Optional[WorkingHours] = SENTINEL,
        tool_call_sound: Optional[ToolCallSoundType] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[ReceptionAgentInfoResponse]:
        data = await AsyncBusinessProfileClient.update(
            self._client,
            xi_workspace_id=xi_workspace_id,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "business_name": business_name,
                        "business_country": business_country,
                        "business_description": business_description,
                        "timezone": timezone,
                        "currency": currency,
                        "operating_hours": operating_hours,
                        "tool_call_sound": tool_call_sound,
                    }.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)
