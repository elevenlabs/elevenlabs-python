from typing import Any, Optional, cast as _typing_cast, List, Union
from ...services.utils.validator import Validator
from ...services.utils.base_service import BaseService
from ...types.utils.sentinel import SENTINEL
from ...types.utils.cast_models import cast_models
from ...types.utils.base_model import construct_lenient
from ...types.utils.base_model import build_request_model
from ...types import (
    ApplicationNumberType,
    CreatePhoneAssignmentRequest,
    HttpValidationError,
    ReassignPhoneRequest,
    ReceptionPhoneAssignment,
)
from ...net.transport.serializer import Serializer
from ...net.transport.http_response import HttpResponse
from ...net.sdk_config import should_validate_response
from ...net.sdk_config import SdkConfig
from ...net.environment.environment import ElevenLabsEnvironment
from ...core.request_options import RequestOptions
from ...services.async_.utils.to_async import to_async
from typing import Awaitable


class PhoneNumbersClient(BaseService):
    """
    Fern-style resource client for PhoneNumbersClient.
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
    def with_raw_response(self) -> "RawPhoneNumbersClient":
        """
        Returns a raw-response client whose methods mirror this resource but return
        ``HttpResponse[T]`` (parsed body plus the raw status code and headers) instead of
        the bare deserialized body.
        """
        return RawPhoneNumbersClient(self)

    @cast_models
    def list(
        self, *, xi_workspace_id: str, request_options: Optional[RequestOptions] = None
    ) -> List[ReceptionPhoneAssignment]:
        """
        List the workspace's phone numbers and the receptionist each one rings. A number with no `customer_facing_agent_id` is held by the workspace but not attached to a receptionist yet.

        Parameters
        ----------
        xi_workspace_id : str
            The customer workspace a reseller's API key acts on.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[ReceptionPhoneAssignment]
            Successful Response

        Examples
        --------
        from elevenlabs import ElevenLabs
        from elevenlabs.environment import ElevenLabsEnvironment

        client = ElevenLabs(
            environment=ElevenLabsEnvironment.PRODUCTION,
        )
        client.reception.phone_numbers.list(
            xi_workspace_id="xi-workspace-id",
        )
        """

        Validator(str).validate(xi_workspace_id, "xi_workspace_id")

        resolved_config = self._get_resolved_config(self._list_config, request_options)

        serialized_request = (
            Serializer(
                f"{self._resolve_base_url(resolved_config) or ElevenLabsEnvironment.DEFAULT.url}/v1/reception/phone-numbers/assignments",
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
            List[ReceptionPhoneAssignment],
            (
                [
                    ReceptionPhoneAssignment.model_validate(item)
                    for item in (response if isinstance(response, list) else [])
                ]
                if should_validate_response(resolved_config)
                else construct_lenient(
                    List[ReceptionPhoneAssignment],
                    (response if isinstance(response, list) else []),
                )
            ),
        )

    @cast_models
    def create(
        self,
        *,
        customer_facing_agent_id: str,
        xi_workspace_id: str,
        area_codes: Union[List[str], None] = SENTINEL,
        number_type: Optional[ApplicationNumberType] = SENTINEL,
        idempotency_key: Union[str, None] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> ReceptionPhoneAssignment:
        """
        Give a receptionist a phone number. A number the workspace already holds but has not attached is used first. Otherwise, in the US and Canada, a number with one of the requested `area_codes` is taken from the pool or bought, falling back to any number in the business's country. In countries that require paperwork, the number is issued right away but takes public calls only once the workspace's own registration is approved (see `accepts_public_calls`). Counts toward the plan's phone number limit, and free plans can take only a few new numbers a day. Returns 404 when no number is available and 403 `telephony_managed_by_reseller` when the reseller supplies the workspace's numbers from its own Twilio account or SIP trunk and none is free.

        Parameters
        ----------
        customer_facing_agent_id : str
            The receptionist that answers calls to the number.

        xi_workspace_id : str
            The customer workspace a reseller's API key acts on.

        area_codes : typing.Optional[typing.Sequence[str]]
            Preferred area codes, e.g. `["415", "628"]`. In the US and Canada, codes outside the business's country are ignored, and any number is given when none of these is available. For a local number in a country that requires paperwork, give the code as dialed in that country, e.g. `["020"]` for London, and only a number in one of the first five of these areas is issued. Ignored where a local number has to be in the business address's own area, or where numbers have no area.

        number_type : typing.Optional[ApplicationNumberType]
            Local or mobile, in a country that requires paperwork before a number takes calls. Leave unset to try mobile first. Ignored in the US and Canada.

        idempotency_key : typing.Optional[str]
            Client-generated key that makes a retry safe. The same key and body within 24 hours returns the first result without running again. While that first request is still running, a retry gets 409 `idempotency_key_in_progress`; a different body with the same key gets 400 `idempotency_key_reused`. A request that fails is not saved, so it can be retried with the same key.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ReceptionPhoneAssignment
            Successful Response

        Examples
        --------
        from elevenlabs import ElevenLabs
        from elevenlabs.environment import ElevenLabsEnvironment

        client = ElevenLabs(
            environment=ElevenLabsEnvironment.PRODUCTION,
        )
        client.reception.phone_numbers.create(
            xi_workspace_id="xi-workspace-id",
            customer_facing_agent_id="agent_4801jx8k3m5n7p9q2r4s6t8v0w2y",
        )
        """

        Validator(str).validate(xi_workspace_id, "xi_workspace_id")

        resolved_config = self._get_resolved_config(
            self._create_config, request_options
        )

        request_body = build_request_model(
            CreatePhoneAssignmentRequest,
            customer_facing_agent_id=customer_facing_agent_id,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "area_codes": area_codes,
                        "number_type": number_type,
                        "idempotency_key": idempotency_key,
                    }.items()
                    if v is not SENTINEL
                }
            ),
        )
        Validator(CreatePhoneAssignmentRequest).validate(request_body, "request_body")
        serialized_request = (
            Serializer(
                f"{self._resolve_base_url(resolved_config) or ElevenLabsEnvironment.DEFAULT.url}/v1/reception/phone-numbers/assignments",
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
            ReceptionPhoneAssignment,
            (
                None
                if response in (b"", "")
                else (
                    ReceptionPhoneAssignment.model_validate(response)
                    if should_validate_response(resolved_config)
                    else construct_lenient(ReceptionPhoneAssignment, response)
                )
            ),
        )

    @cast_models
    def update(
        self,
        phone_assignment_id: str,
        *,
        customer_facing_agent_id: str,
        xi_workspace_id: str,
        request_options: Optional[RequestOptions] = None,
    ) -> ReceptionPhoneAssignment:
        """
        Move a phone number to a different receptionist in the same workspace, which answers its calls from then on. Returns 409 `phone_number_not_attached` for a number no receptionist answers yet (attach it with `POST /v1/reception/phone-numbers/assignments`).

        Parameters
        ----------
        phone_assignment_id : str
            ID of the phone number assignment. Returned when you assign a number; list them with `GET /v1/reception/phone-numbers/assignments`.

        customer_facing_agent_id : str
            The receptionist that answers calls to the number from now on.

        xi_workspace_id : str
            The customer workspace a reseller's API key acts on.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ReceptionPhoneAssignment
            Successful Response

        Examples
        --------
        from elevenlabs import ElevenLabs
        from elevenlabs.environment import ElevenLabsEnvironment

        client = ElevenLabs(
            environment=ElevenLabsEnvironment.PRODUCTION,
        )
        client.reception.phone_numbers.update(
            phone_assignment_id="phone_4801jx8k3m5n7p9q2r4s6t8v0w2y",
            xi_workspace_id="xi-workspace-id",
            customer_facing_agent_id="agent_4801jx8k3m5n7p9q2r4s6t8v0w2y",
        )
        """

        Validator(str).validate(phone_assignment_id, "phone_assignment_id")
        Validator(str).validate(xi_workspace_id, "xi_workspace_id")

        resolved_config = self._get_resolved_config(
            self._update_config, request_options
        )

        request_body = build_request_model(
            ReassignPhoneRequest, customer_facing_agent_id=customer_facing_agent_id
        )
        Validator(ReassignPhoneRequest).validate(request_body, "request_body")
        serialized_request = (
            Serializer(
                f"{self._resolve_base_url(resolved_config) or ElevenLabsEnvironment.DEFAULT.url}/v1/reception/phone-numbers/assignments/{{phone_assignment_id}}",
                [],
                resolved_config,
            )
            .add_header("xi-api-key", self._global_headers.get("xi-api-key"))
            .add_header("xi-workspace-id", xi_workspace_id)
            .add_path("phone_assignment_id", phone_assignment_id)
            .serialize()
            .set_method("PATCH")
            .set_body(request_body)
        )

        response, status, _ = self.send_request(serialized_request)
        return _typing_cast(
            ReceptionPhoneAssignment,
            (
                None
                if response in (b"", "")
                else (
                    ReceptionPhoneAssignment.model_validate(response)
                    if should_validate_response(resolved_config)
                    else construct_lenient(ReceptionPhoneAssignment, response)
                )
            ),
        )

    @cast_models
    def delete(
        self,
        phone_assignment_id: str,
        *,
        xi_workspace_id: str,
        request_options: Optional[RequestOptions] = None,
    ) -> None:
        """
        Remove a phone number from the workspace. A pool number goes back to the pool it came from. A number the business brought from its own Twilio account, or one issued in a country that requires paperwork, is released at Twilio and cannot be recovered. Returns 403 `telephony_managed_by_reseller` when the reseller supplies the workspace's numbers from its own Twilio account or SIP trunk.

        Parameters
        ----------
        phone_assignment_id : str
            ID of the phone number assignment. Returned when you assign a number; list them with `GET /v1/reception/phone-numbers/assignments`.

        xi_workspace_id : str
            The customer workspace a reseller's API key acts on.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None
            Successful Response

        Examples
        --------
        from elevenlabs import ElevenLabs
        from elevenlabs.environment import ElevenLabsEnvironment

        client = ElevenLabs(
            environment=ElevenLabsEnvironment.PRODUCTION,
        )
        client.reception.phone_numbers.delete(
            phone_assignment_id="phone_4801jx8k3m5n7p9q2r4s6t8v0w2y",
            xi_workspace_id="xi-workspace-id",
        )
        """

        Validator(str).validate(phone_assignment_id, "phone_assignment_id")
        Validator(str).validate(xi_workspace_id, "xi_workspace_id")

        resolved_config = self._get_resolved_config(
            self._delete_config, request_options
        )

        serialized_request = (
            Serializer(
                f"{self._resolve_base_url(resolved_config) or ElevenLabsEnvironment.DEFAULT.url}/v1/reception/phone-numbers/assignments/{{phone_assignment_id}}",
                [],
                resolved_config,
            )
            .add_header("xi-api-key", self._global_headers.get("xi-api-key"))
            .add_header("xi-workspace-id", xi_workspace_id)
            .add_path("phone_assignment_id", phone_assignment_id)
            .serialize()
            .set_method("DELETE")
        )

        response, status, content = self.send_request(serialized_request)


class RawPhoneNumbersClient:
    """
    Raw-response client for PhoneNumbersClient.

    Each method delegates to the matching :class:`PhoneNumbersClient` method and wraps the result in
    an ``HttpResponse[T]`` so callers can read ``.data`` alongside ``.status_code`` and
    ``.headers``.
    """

    def __init__(self, client: PhoneNumbersClient):
        self._client = client
        self._client_wrapper = client._client_wrapper

    def list(
        self, *, xi_workspace_id: str, request_options: Optional[RequestOptions] = None
    ) -> HttpResponse[List[ReceptionPhoneAssignment]]:
        data = PhoneNumbersClient.list(
            self._client,
            xi_workspace_id=xi_workspace_id,
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)

    def create(
        self,
        *,
        customer_facing_agent_id: str,
        xi_workspace_id: str,
        area_codes: Union[List[str], None] = SENTINEL,
        number_type: Optional[ApplicationNumberType] = SENTINEL,
        idempotency_key: Union[str, None] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[ReceptionPhoneAssignment]:
        data = PhoneNumbersClient.create(
            self._client,
            customer_facing_agent_id=customer_facing_agent_id,
            xi_workspace_id=xi_workspace_id,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "area_codes": area_codes,
                        "number_type": number_type,
                        "idempotency_key": idempotency_key,
                    }.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)

    def update(
        self,
        phone_assignment_id: str,
        *,
        customer_facing_agent_id: str,
        xi_workspace_id: str,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[ReceptionPhoneAssignment]:
        data = PhoneNumbersClient.update(
            self._client,
            phone_assignment_id,
            customer_facing_agent_id=customer_facing_agent_id,
            xi_workspace_id=xi_workspace_id,
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)

    def delete(
        self,
        phone_assignment_id: str,
        *,
        xi_workspace_id: str,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[None]:
        PhoneNumbersClient.delete(
            self._client,
            phone_assignment_id,
            xi_workspace_id=xi_workspace_id,
            request_options=request_options,
        )
        return HttpResponse(data=None, response=self._client._last_response)


class AsyncPhoneNumbersClient(PhoneNumbersClient):
    """
    Async wrapper for PhoneNumbersClient. Mirrors the sync client's endpoints (awaitable) and, for a
    resource with sub-resources, its lazy child accessors (returning the async child clients).
    """

    @property
    def with_raw_response(self) -> "AsyncRawPhoneNumbersClient":  # type: ignore[override]
        """
        Returns an async raw-response client whose methods mirror this resource but return
        ``HttpResponse[T]`` (parsed body plus the raw status code and headers).
        """
        return AsyncRawPhoneNumbersClient(self)

    def list(  # type: ignore[override]
        self, *, xi_workspace_id: str, request_options: Optional[RequestOptions] = None
    ) -> Awaitable[List[ReceptionPhoneAssignment]]:
        """
        List the workspace's phone numbers and the receptionist each one rings. A number with no `customer_facing_agent_id` is held by the workspace but not attached to a receptionist yet.

        Parameters
        ----------
        xi_workspace_id : str
            The customer workspace a reseller's API key acts on.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[ReceptionPhoneAssignment]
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
            await client.reception.phone_numbers.list(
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
        customer_facing_agent_id: str,
        xi_workspace_id: str,
        area_codes: Union[List[str], None] = SENTINEL,
        number_type: Optional[ApplicationNumberType] = SENTINEL,
        idempotency_key: Union[str, None] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> Awaitable[ReceptionPhoneAssignment]:
        """
        Give a receptionist a phone number. A number the workspace already holds but has not attached is used first. Otherwise, in the US and Canada, a number with one of the requested `area_codes` is taken from the pool or bought, falling back to any number in the business's country. In countries that require paperwork, the number is issued right away but takes public calls only once the workspace's own registration is approved (see `accepts_public_calls`). Counts toward the plan's phone number limit, and free plans can take only a few new numbers a day. Returns 404 when no number is available and 403 `telephony_managed_by_reseller` when the reseller supplies the workspace's numbers from its own Twilio account or SIP trunk and none is free.

        Parameters
        ----------
        customer_facing_agent_id : str
            The receptionist that answers calls to the number.

        xi_workspace_id : str
            The customer workspace a reseller's API key acts on.

        area_codes : typing.Optional[typing.Sequence[str]]
            Preferred area codes, e.g. `["415", "628"]`. In the US and Canada, codes outside the business's country are ignored, and any number is given when none of these is available. For a local number in a country that requires paperwork, give the code as dialed in that country, e.g. `["020"]` for London, and only a number in one of the first five of these areas is issued. Ignored where a local number has to be in the business address's own area, or where numbers have no area.

        number_type : typing.Optional[ApplicationNumberType]
            Local or mobile, in a country that requires paperwork before a number takes calls. Leave unset to try mobile first. Ignored in the US and Canada.

        idempotency_key : typing.Optional[str]
            Client-generated key that makes a retry safe. The same key and body within 24 hours returns the first result without running again. While that first request is still running, a retry gets 409 `idempotency_key_in_progress`; a different body with the same key gets 400 `idempotency_key_reused`. A request that fails is not saved, so it can be retried with the same key.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ReceptionPhoneAssignment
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
            await client.reception.phone_numbers.create(
                xi_workspace_id="xi-workspace-id",
                customer_facing_agent_id="agent_4801jx8k3m5n7p9q2r4s6t8v0w2y",
            )


        asyncio.run(main())
        """
        return to_async(super().create)(
            customer_facing_agent_id=customer_facing_agent_id,
            xi_workspace_id=xi_workspace_id,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "area_codes": area_codes,
                        "number_type": number_type,
                        "idempotency_key": idempotency_key,
                    }.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )

    def update(  # type: ignore[override]
        self,
        phone_assignment_id: str,
        *,
        customer_facing_agent_id: str,
        xi_workspace_id: str,
        request_options: Optional[RequestOptions] = None,
    ) -> Awaitable[ReceptionPhoneAssignment]:
        """
        Move a phone number to a different receptionist in the same workspace, which answers its calls from then on. Returns 409 `phone_number_not_attached` for a number no receptionist answers yet (attach it with `POST /v1/reception/phone-numbers/assignments`).

        Parameters
        ----------
        phone_assignment_id : str
            ID of the phone number assignment. Returned when you assign a number; list them with `GET /v1/reception/phone-numbers/assignments`.

        customer_facing_agent_id : str
            The receptionist that answers calls to the number from now on.

        xi_workspace_id : str
            The customer workspace a reseller's API key acts on.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ReceptionPhoneAssignment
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
            await client.reception.phone_numbers.update(
                phone_assignment_id="phone_4801jx8k3m5n7p9q2r4s6t8v0w2y",
                xi_workspace_id="xi-workspace-id",
                customer_facing_agent_id="agent_4801jx8k3m5n7p9q2r4s6t8v0w2y",
            )


        asyncio.run(main())
        """
        return to_async(super().update)(
            phone_assignment_id,
            customer_facing_agent_id=customer_facing_agent_id,
            xi_workspace_id=xi_workspace_id,
            request_options=request_options,
        )

    def delete(  # type: ignore[override]
        self,
        phone_assignment_id: str,
        *,
        xi_workspace_id: str,
        request_options: Optional[RequestOptions] = None,
    ) -> Awaitable[None]:
        """
        Remove a phone number from the workspace. A pool number goes back to the pool it came from. A number the business brought from its own Twilio account, or one issued in a country that requires paperwork, is released at Twilio and cannot be recovered. Returns 403 `telephony_managed_by_reseller` when the reseller supplies the workspace's numbers from its own Twilio account or SIP trunk.

        Parameters
        ----------
        phone_assignment_id : str
            ID of the phone number assignment. Returned when you assign a number; list them with `GET /v1/reception/phone-numbers/assignments`.

        xi_workspace_id : str
            The customer workspace a reseller's API key acts on.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None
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
            await client.reception.phone_numbers.delete(
                phone_assignment_id="phone_4801jx8k3m5n7p9q2r4s6t8v0w2y",
                xi_workspace_id="xi-workspace-id",
            )


        asyncio.run(main())
        """
        return to_async(super().delete)(
            phone_assignment_id,
            xi_workspace_id=xi_workspace_id,
            request_options=request_options,
        )


class AsyncRawPhoneNumbersClient:
    """
    Async raw-response client for AsyncPhoneNumbersClient.
    """

    def __init__(self, client: AsyncPhoneNumbersClient):
        self._client = client
        self._client_wrapper = client._client_wrapper

    async def list(
        self, *, xi_workspace_id: str, request_options: Optional[RequestOptions] = None
    ) -> HttpResponse[List[ReceptionPhoneAssignment]]:
        data = await AsyncPhoneNumbersClient.list(
            self._client,
            xi_workspace_id=xi_workspace_id,
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)

    async def create(
        self,
        *,
        customer_facing_agent_id: str,
        xi_workspace_id: str,
        area_codes: Union[List[str], None] = SENTINEL,
        number_type: Optional[ApplicationNumberType] = SENTINEL,
        idempotency_key: Union[str, None] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[ReceptionPhoneAssignment]:
        data = await AsyncPhoneNumbersClient.create(
            self._client,
            customer_facing_agent_id=customer_facing_agent_id,
            xi_workspace_id=xi_workspace_id,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "area_codes": area_codes,
                        "number_type": number_type,
                        "idempotency_key": idempotency_key,
                    }.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)

    async def update(
        self,
        phone_assignment_id: str,
        *,
        customer_facing_agent_id: str,
        xi_workspace_id: str,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[ReceptionPhoneAssignment]:
        data = await AsyncPhoneNumbersClient.update(
            self._client,
            phone_assignment_id,
            customer_facing_agent_id=customer_facing_agent_id,
            xi_workspace_id=xi_workspace_id,
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)

    async def delete(
        self,
        phone_assignment_id: str,
        *,
        xi_workspace_id: str,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[None]:
        await AsyncPhoneNumbersClient.delete(
            self._client,
            phone_assignment_id,
            xi_workspace_id=xi_workspace_id,
            request_options=request_options,
        )
        return HttpResponse(data=None, response=self._client._last_response)
