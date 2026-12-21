from typing import Any, Optional, cast as _typing_cast, List, Union
from ...services.utils.validator import Validator
from ...services.utils.base_service import BaseService
from ...types.utils.sentinel import SENTINEL
from ...types.utils.cast_models import cast_models
from ...types.utils.base_model import construct_lenient
from ...types.utils.base_model import build_request_model
from ...types import (
    CreateTicketSlaPolicyRequest,
    HttpValidationError,
    PaginatedResultTicketSlaPolicyResponse,
    TicketSlaPolicyResponse,
    TicketSlaPolicyTargetInput,
    UpdateTicketSlaPolicyRequest,
)
from ...net.transport.serializer import Serializer
from ...net.transport.http_response import HttpResponse
from ...net.sdk_config import should_validate_response
from ...net.sdk_config import SdkConfig
from ...net.environment.environment import ElevenLabsEnvironment
from ...core.request_options import RequestOptions
from ...services.async_.utils.to_async import to_async
from typing import Awaitable


class SlaPoliciesClient(BaseService):
    """
    Fern-style resource client for SlaPoliciesClient.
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

    @property
    def with_raw_response(self) -> "RawSlaPoliciesClient":
        """
        Returns a raw-response client whose methods mirror this resource but return
        ``HttpResponse[T]`` (parsed body plus the raw status code and headers) instead of
        the bare deserialized body.
        """
        return RawSlaPoliciesClient(self)

    @cast_models
    def list(
        self,
        *,
        include_archived: Union[bool, None] = SENTINEL,
        page_size: Union[int, None] = SENTINEL,
        cursor: Union[str, None] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> PaginatedResultTicketSlaPolicyResponse:
        """
        List ticket SLA policies for the workspace, newest first.

        Parameters
        ----------
        include_archived : typing.Optional[bool]
            Whether to include archived SLA policies.

        page_size : typing.Optional[int]
            Number of ticket SLA policies to return.

        cursor : typing.Optional[str]
            Used for fetching next page. Cursor is returned in the response.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PaginatedResultTicketSlaPolicyResponse
            Successful Response

        Examples
        --------
        from elevenlabs import ElevenLabs
        from elevenlabs.environment import ElevenLabsEnvironment

        client = ElevenLabs(
            environment=ElevenLabsEnvironment.PRODUCTION,
        )
        client.customer_support.sla_policies.list(
            include_archived=False,
            page_size=100,
            cursor="cursor",
        )
        """

        Validator(bool).is_optional().is_nullable().validate(
            include_archived, "include_archived"
        )
        Validator(int).is_optional().is_nullable().validate(page_size, "page_size")
        Validator(str).is_optional().is_nullable().validate(cursor, "cursor")

        resolved_config = self._get_resolved_config(self._list_config, request_options)

        serialized_request = (
            Serializer(
                f"{self._resolve_base_url(resolved_config) or ElevenLabsEnvironment.DEFAULT.url}/v1/support/sla-policies",
                [],
                resolved_config,
            )
            .add_header("xi-api-key", self._global_headers.get("xi-api-key"))
            .add_query("include_archived", include_archived)
            .add_query("page_size", page_size)
            .add_query("cursor", cursor)
            .serialize()
            .set_method("GET")
        )

        response, status, _ = self.send_request(serialized_request)
        return _typing_cast(
            PaginatedResultTicketSlaPolicyResponse,
            (
                None
                if response in (b"", "")
                else (
                    PaginatedResultTicketSlaPolicyResponse.model_validate(response)
                    if should_validate_response(resolved_config)
                    else construct_lenient(
                        PaginatedResultTicketSlaPolicyResponse, response
                    )
                )
            ),
        )

    @cast_models
    def create(
        self,
        *,
        name: str,
        targets: List[TicketSlaPolicyTargetInput],
        description: Union[str, None] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> TicketSlaPolicyResponse:
        """
        Create a ticket SLA policy for the workspace. Requires support write permission.

        Parameters
        ----------
        name : str

        targets : typing.Sequence[TicketSlaPolicyTargetInput]

        description : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        TicketSlaPolicyResponse
            Successful Response

        Examples
        --------
        from elevenlabs import ElevenLabs
        from elevenlabs.environment import ElevenLabsEnvironment

        client = ElevenLabs(
            environment=ElevenLabsEnvironment.PRODUCTION,
        )
        client.customer_support.sla_policies.create(
            name="name",
            targets=[
                {
                    "metric": "first_response",
                    "duration_secs": 10
                }
            ],
        )
        """

        resolved_config = self._get_resolved_config(
            self._create_config, request_options
        )

        request_body = build_request_model(
            CreateTicketSlaPolicyRequest,
            name=name,
            targets=targets,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {"description": description}.items()
                    if v is not SENTINEL
                }
            ),
        )
        Validator(CreateTicketSlaPolicyRequest).validate(request_body, "request_body")
        serialized_request = (
            Serializer(
                f"{self._resolve_base_url(resolved_config) or ElevenLabsEnvironment.DEFAULT.url}/v1/support/sla-policies",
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
            TicketSlaPolicyResponse,
            (
                None
                if response in (b"", "")
                else (
                    TicketSlaPolicyResponse.model_validate(response)
                    if should_validate_response(resolved_config)
                    else construct_lenient(TicketSlaPolicyResponse, response)
                )
            ),
        )

    @cast_models
    def get(
        self, policy_id: str, *, request_options: Optional[RequestOptions] = None
    ) -> TicketSlaPolicyResponse:
        """
        Get a ticket SLA policy for the workspace.

        Parameters
        ----------
        policy_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        TicketSlaPolicyResponse
            Successful Response

        Examples
        --------
        from elevenlabs import ElevenLabs
        from elevenlabs.environment import ElevenLabsEnvironment

        client = ElevenLabs(
            environment=ElevenLabsEnvironment.PRODUCTION,
        )
        client.customer_support.sla_policies.get(
            policy_id="policy_id",
        )
        """

        Validator(str).validate(policy_id, "policy_id")

        resolved_config = self._get_resolved_config(self._get_config, request_options)

        serialized_request = (
            Serializer(
                f"{self._resolve_base_url(resolved_config) or ElevenLabsEnvironment.DEFAULT.url}/v1/support/sla-policies/{{policy_id}}",
                [],
                resolved_config,
            )
            .add_header("xi-api-key", self._global_headers.get("xi-api-key"))
            .add_path("policy_id", policy_id)
            .serialize()
            .set_method("GET")
        )

        response, status, _ = self.send_request(serialized_request)
        return _typing_cast(
            TicketSlaPolicyResponse,
            (
                None
                if response in (b"", "")
                else (
                    TicketSlaPolicyResponse.model_validate(response)
                    if should_validate_response(resolved_config)
                    else construct_lenient(TicketSlaPolicyResponse, response)
                )
            ),
        )

    @cast_models
    def update(
        self,
        policy_id: str,
        *,
        name: Union[str, None] = SENTINEL,
        description: Union[str, None] = SENTINEL,
        targets: Union[List[TicketSlaPolicyTargetInput], None] = SENTINEL,
        archived: Union[bool, None] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> TicketSlaPolicyResponse:
        """
        Update a ticket SLA policy, including archiving or restoring it. Requires support write permission.

        Parameters
        ----------
        policy_id : str

        name : typing.Optional[str]

        description : typing.Optional[str]

        targets : typing.Optional[typing.Sequence[TicketSlaPolicyTargetInput]]

        archived : typing.Optional[bool]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        TicketSlaPolicyResponse
            Successful Response

        Examples
        --------
        from elevenlabs import ElevenLabs
        from elevenlabs.environment import ElevenLabsEnvironment

        client = ElevenLabs(
            environment=ElevenLabsEnvironment.PRODUCTION,
        )
        client.customer_support.sla_policies.update(
            policy_id="policy_id",
        )
        """

        Validator(str).validate(policy_id, "policy_id")

        resolved_config = self._get_resolved_config(
            self._update_config, request_options
        )

        request_body = build_request_model(
            UpdateTicketSlaPolicyRequest,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "name": name,
                        "description": description,
                        "targets": targets,
                        "archived": archived,
                    }.items()
                    if v is not SENTINEL
                }
            ),
        )
        Validator(UpdateTicketSlaPolicyRequest).validate(request_body, "request_body")
        serialized_request = (
            Serializer(
                f"{self._resolve_base_url(resolved_config) or ElevenLabsEnvironment.DEFAULT.url}/v1/support/sla-policies/{{policy_id}}",
                [],
                resolved_config,
            )
            .add_header("xi-api-key", self._global_headers.get("xi-api-key"))
            .add_path("policy_id", policy_id)
            .serialize()
            .set_method("PATCH")
            .set_body(request_body)
        )

        response, status, _ = self.send_request(serialized_request)
        return _typing_cast(
            TicketSlaPolicyResponse,
            (
                None
                if response in (b"", "")
                else (
                    TicketSlaPolicyResponse.model_validate(response)
                    if should_validate_response(resolved_config)
                    else construct_lenient(TicketSlaPolicyResponse, response)
                )
            ),
        )


class RawSlaPoliciesClient:
    """
    Raw-response client for SlaPoliciesClient.

    Each method delegates to the matching :class:`SlaPoliciesClient` method and wraps the result in
    an ``HttpResponse[T]`` so callers can read ``.data`` alongside ``.status_code`` and
    ``.headers``.
    """

    def __init__(self, client: SlaPoliciesClient):
        self._client = client
        self._client_wrapper = client._client_wrapper

    def list(
        self,
        *,
        include_archived: Union[bool, None] = SENTINEL,
        page_size: Union[int, None] = SENTINEL,
        cursor: Union[str, None] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[PaginatedResultTicketSlaPolicyResponse]:
        data = SlaPoliciesClient.list(
            self._client,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "include_archived": include_archived,
                        "page_size": page_size,
                        "cursor": cursor,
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
        targets: List[TicketSlaPolicyTargetInput],
        description: Union[str, None] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[TicketSlaPolicyResponse]:
        data = SlaPoliciesClient.create(
            self._client,
            name=name,
            targets=targets,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {"description": description}.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)

    def get(
        self, policy_id: str, *, request_options: Optional[RequestOptions] = None
    ) -> HttpResponse[TicketSlaPolicyResponse]:
        data = SlaPoliciesClient.get(
            self._client, policy_id, request_options=request_options
        )
        return HttpResponse(data=data, response=self._client._last_response)

    def update(
        self,
        policy_id: str,
        *,
        name: Union[str, None] = SENTINEL,
        description: Union[str, None] = SENTINEL,
        targets: Union[List[TicketSlaPolicyTargetInput], None] = SENTINEL,
        archived: Union[bool, None] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[TicketSlaPolicyResponse]:
        data = SlaPoliciesClient.update(
            self._client,
            policy_id,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "name": name,
                        "description": description,
                        "targets": targets,
                        "archived": archived,
                    }.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)


class AsyncSlaPoliciesClient(SlaPoliciesClient):
    """
    Async wrapper for SlaPoliciesClient. Mirrors the sync client's endpoints (awaitable) and, for a
    resource with sub-resources, its lazy child accessors (returning the async child clients).
    """

    @property
    def with_raw_response(self) -> "AsyncRawSlaPoliciesClient":  # type: ignore[override]
        """
        Returns an async raw-response client whose methods mirror this resource but return
        ``HttpResponse[T]`` (parsed body plus the raw status code and headers).
        """
        return AsyncRawSlaPoliciesClient(self)

    def list(  # type: ignore[override]
        self,
        *,
        include_archived: Union[bool, None] = SENTINEL,
        page_size: Union[int, None] = SENTINEL,
        cursor: Union[str, None] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> Awaitable[PaginatedResultTicketSlaPolicyResponse]:
        """
        List ticket SLA policies for the workspace, newest first.

        Parameters
        ----------
        include_archived : typing.Optional[bool]
            Whether to include archived SLA policies.

        page_size : typing.Optional[int]
            Number of ticket SLA policies to return.

        cursor : typing.Optional[str]
            Used for fetching next page. Cursor is returned in the response.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PaginatedResultTicketSlaPolicyResponse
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
            await client.customer_support.sla_policies.list(
                include_archived=False,
                page_size=100,
                cursor="cursor",
            )


        asyncio.run(main())
        """
        return to_async(super().list)(
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "include_archived": include_archived,
                        "page_size": page_size,
                        "cursor": cursor,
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
        targets: List[TicketSlaPolicyTargetInput],
        description: Union[str, None] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> Awaitable[TicketSlaPolicyResponse]:
        """
        Create a ticket SLA policy for the workspace. Requires support write permission.

        Parameters
        ----------
        name : str

        targets : typing.Sequence[TicketSlaPolicyTargetInput]

        description : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        TicketSlaPolicyResponse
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
            await client.customer_support.sla_policies.create(
                name="name",
                targets=[
                    {
                        "metric": "first_response",
                        "duration_secs": 10
                    }
                ],
            )


        asyncio.run(main())
        """
        return to_async(super().create)(
            name=name,
            targets=targets,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {"description": description}.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )

    def get(  # type: ignore[override]
        self, policy_id: str, *, request_options: Optional[RequestOptions] = None
    ) -> Awaitable[TicketSlaPolicyResponse]:
        """
        Get a ticket SLA policy for the workspace.

        Parameters
        ----------
        policy_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        TicketSlaPolicyResponse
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
            await client.customer_support.sla_policies.get(
                policy_id="policy_id",
            )


        asyncio.run(main())
        """
        return to_async(super().get)(policy_id, request_options=request_options)

    def update(  # type: ignore[override]
        self,
        policy_id: str,
        *,
        name: Union[str, None] = SENTINEL,
        description: Union[str, None] = SENTINEL,
        targets: Union[List[TicketSlaPolicyTargetInput], None] = SENTINEL,
        archived: Union[bool, None] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> Awaitable[TicketSlaPolicyResponse]:
        """
        Update a ticket SLA policy, including archiving or restoring it. Requires support write permission.

        Parameters
        ----------
        policy_id : str

        name : typing.Optional[str]

        description : typing.Optional[str]

        targets : typing.Optional[typing.Sequence[TicketSlaPolicyTargetInput]]

        archived : typing.Optional[bool]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        TicketSlaPolicyResponse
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
            await client.customer_support.sla_policies.update(
                policy_id="policy_id",
            )


        asyncio.run(main())
        """
        return to_async(super().update)(
            policy_id,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "name": name,
                        "description": description,
                        "targets": targets,
                        "archived": archived,
                    }.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )


class AsyncRawSlaPoliciesClient:
    """
    Async raw-response client for AsyncSlaPoliciesClient.
    """

    def __init__(self, client: AsyncSlaPoliciesClient):
        self._client = client
        self._client_wrapper = client._client_wrapper

    async def list(
        self,
        *,
        include_archived: Union[bool, None] = SENTINEL,
        page_size: Union[int, None] = SENTINEL,
        cursor: Union[str, None] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[PaginatedResultTicketSlaPolicyResponse]:
        data = await AsyncSlaPoliciesClient.list(
            self._client,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "include_archived": include_archived,
                        "page_size": page_size,
                        "cursor": cursor,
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
        targets: List[TicketSlaPolicyTargetInput],
        description: Union[str, None] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[TicketSlaPolicyResponse]:
        data = await AsyncSlaPoliciesClient.create(
            self._client,
            name=name,
            targets=targets,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {"description": description}.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)

    async def get(
        self, policy_id: str, *, request_options: Optional[RequestOptions] = None
    ) -> HttpResponse[TicketSlaPolicyResponse]:
        data = await AsyncSlaPoliciesClient.get(
            self._client, policy_id, request_options=request_options
        )
        return HttpResponse(data=data, response=self._client._last_response)

    async def update(
        self,
        policy_id: str,
        *,
        name: Union[str, None] = SENTINEL,
        description: Union[str, None] = SENTINEL,
        targets: Union[List[TicketSlaPolicyTargetInput], None] = SENTINEL,
        archived: Union[bool, None] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[TicketSlaPolicyResponse]:
        data = await AsyncSlaPoliciesClient.update(
            self._client,
            policy_id,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "name": name,
                        "description": description,
                        "targets": targets,
                        "archived": archived,
                    }.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)
