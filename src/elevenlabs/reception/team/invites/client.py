from typing import Any, Optional, cast as _typing_cast, List, Union
from ....services.utils.validator import Validator
from ....services.utils.base_service import BaseService
from ....types.utils.sentinel import SENTINEL
from ....types.utils.cast_models import cast_models
from ....types.utils.base_model import construct_lenient
from ....types.utils.base_model import build_request_model
from ....types import (
    BodySmbCancelTeamInvite,
    CreateTeamInviteRequest,
    CreateTeamInviteRequestRole,
    HttpValidationError,
    ReceptionTeamInviteResponse,
)
from ....net.transport.serializer import Serializer
from ....net.transport.http_response import HttpResponse
from ....net.sdk_config import should_validate_response
from ....net.sdk_config import SdkConfig
from ....net.environment.environment import ElevenLabsEnvironment
from ....core.request_options import RequestOptions
from ....services.async_.utils.to_async import to_async
from typing import Awaitable


class InvitesClient(BaseService):
    """
    Fern-style resource client for InvitesClient.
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
        self._cancel_config: SdkConfig = {}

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

    def set_cancel_config(self, config: SdkConfig):
        """
        Sets method-level configuration for cancel.

        :param SdkConfig config: Configuration dictionary to override service-level defaults.
        :return: The service instance for method chaining.
        """
        self._cancel_config = config
        return self

    @property
    def with_raw_response(self) -> "RawInvitesClient":
        """
        Returns a raw-response client whose methods mirror this resource but return
        ``HttpResponse[T]`` (parsed body plus the raw status code and headers) instead of
        the bare deserialized body.
        """
        return RawInvitesClient(self)

    @cast_models
    def list(
        self, *, xi_workspace_id: str, request_options: Optional[RequestOptions] = None
    ) -> List[ReceptionTeamInviteResponse]:
        """
        List the workspace's pending invites.

        Parameters
        ----------
        xi_workspace_id : str
            The customer workspace a reseller's API key acts on.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[ReceptionTeamInviteResponse]
            Successful Response

        Examples
        --------
        from elevenlabs import ElevenLabs
        from elevenlabs.environment import ElevenLabsEnvironment

        client = ElevenLabs(
            environment=ElevenLabsEnvironment.PRODUCTION,
        )
        client.reception.team.invites.list(
            xi_workspace_id="xi-workspace-id",
        )
        """

        Validator(str).validate(xi_workspace_id, "xi_workspace_id")

        resolved_config = self._get_resolved_config(self._list_config, request_options)

        serialized_request = (
            Serializer(
                f"{self._resolve_base_url(resolved_config) or ElevenLabsEnvironment.DEFAULT.url}/v1/reception/team/invites",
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
            List[ReceptionTeamInviteResponse],
            (
                [
                    ReceptionTeamInviteResponse.model_validate(item)
                    for item in (response if isinstance(response, list) else [])
                ]
                if should_validate_response(resolved_config)
                else construct_lenient(
                    List[ReceptionTeamInviteResponse],
                    (response if isinstance(response, list) else []),
                )
            ),
        )

    @cast_models
    def create(
        self,
        *,
        email: str,
        xi_workspace_id: str,
        role: Optional[CreateTeamInviteRequestRole] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> dict:
        """
        Email an invite to join the workspace. A pending invite takes a seat, so this is refused once members and invites reach the plan's team limit.

        Parameters
        ----------
        email : str
            The email address to invite.

        xi_workspace_id : str
            The customer workspace a reseller's API key acts on.

        role : typing.Optional[CreateTeamInviteRequestRole]
            The role the invitee joins with: 'workspace_admin' or 'workspace_member'.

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
        client.reception.team.invites.create(
            xi_workspace_id="xi-workspace-id",
            email="sam@example.com",
        )
        """

        Validator(str).validate(xi_workspace_id, "xi_workspace_id")

        resolved_config = self._get_resolved_config(
            self._create_config, request_options
        )

        request_body = build_request_model(
            CreateTeamInviteRequest,
            email=email,
            **dict[str, Any](
                {k: v for k, v in {"role": role}.items() if v is not SENTINEL}
            ),
        )
        Validator(CreateTeamInviteRequest).validate(request_body, "request_body")
        serialized_request = (
            Serializer(
                f"{self._resolve_base_url(resolved_config) or ElevenLabsEnvironment.DEFAULT.url}/v1/reception/team/invites",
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
        return _typing_cast(dict, response)

    @cast_models
    def cancel(
        self,
        *,
        email: str,
        xi_workspace_id: str,
        request_options: Optional[RequestOptions] = None,
    ) -> dict:
        """
        Cancel a pending invite, freeing its seat.

        Parameters
        ----------
        email : str
            Email address the pending invite was sent to.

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
        client.reception.team.invites.cancel(
            xi_workspace_id="xi-workspace-id",
            email="jane@example.com",
        )
        """

        Validator(str).validate(xi_workspace_id, "xi_workspace_id")

        resolved_config = self._get_resolved_config(
            self._cancel_config, request_options
        )

        request_body = build_request_model(BodySmbCancelTeamInvite, email=email)
        Validator(BodySmbCancelTeamInvite).validate(request_body, "request_body")
        serialized_request = (
            Serializer(
                f"{self._resolve_base_url(resolved_config) or ElevenLabsEnvironment.DEFAULT.url}/v1/reception/team/invites",
                [],
                resolved_config,
            )
            .add_header("xi-api-key", self._global_headers.get("xi-api-key"))
            .add_header("xi-workspace-id", xi_workspace_id)
            .serialize()
            .set_method("DELETE")
            .set_body(request_body)
        )

        response, status, _ = self.send_request(serialized_request)
        return _typing_cast(dict, response)


class RawInvitesClient:
    """
    Raw-response client for InvitesClient.

    Each method delegates to the matching :class:`InvitesClient` method and wraps the result in
    an ``HttpResponse[T]`` so callers can read ``.data`` alongside ``.status_code`` and
    ``.headers``.
    """

    def __init__(self, client: InvitesClient):
        self._client = client
        self._client_wrapper = client._client_wrapper

    def list(
        self, *, xi_workspace_id: str, request_options: Optional[RequestOptions] = None
    ) -> HttpResponse[List[ReceptionTeamInviteResponse]]:
        data = InvitesClient.list(
            self._client,
            xi_workspace_id=xi_workspace_id,
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)

    def create(
        self,
        *,
        email: str,
        xi_workspace_id: str,
        role: Optional[CreateTeamInviteRequestRole] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[dict]:
        data = InvitesClient.create(
            self._client,
            email=email,
            xi_workspace_id=xi_workspace_id,
            **dict[str, Any](
                {k: v for k, v in {"role": role}.items() if v is not SENTINEL}
            ),
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)

    def cancel(
        self,
        *,
        email: str,
        xi_workspace_id: str,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[dict]:
        data = InvitesClient.cancel(
            self._client,
            email=email,
            xi_workspace_id=xi_workspace_id,
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)


class AsyncInvitesClient(InvitesClient):
    """
    Async wrapper for InvitesClient. Mirrors the sync client's endpoints (awaitable) and, for a
    resource with sub-resources, its lazy child accessors (returning the async child clients).
    """

    @property
    def with_raw_response(self) -> "AsyncRawInvitesClient":  # type: ignore[override]
        """
        Returns an async raw-response client whose methods mirror this resource but return
        ``HttpResponse[T]`` (parsed body plus the raw status code and headers).
        """
        return AsyncRawInvitesClient(self)

    def list(  # type: ignore[override]
        self, *, xi_workspace_id: str, request_options: Optional[RequestOptions] = None
    ) -> Awaitable[List[ReceptionTeamInviteResponse]]:
        """
        List the workspace's pending invites.

        Parameters
        ----------
        xi_workspace_id : str
            The customer workspace a reseller's API key acts on.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[ReceptionTeamInviteResponse]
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
            await client.reception.team.invites.list(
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
        email: str,
        xi_workspace_id: str,
        role: Optional[CreateTeamInviteRequestRole] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> Awaitable[dict]:
        """
        Email an invite to join the workspace. A pending invite takes a seat, so this is refused once members and invites reach the plan's team limit.

        Parameters
        ----------
        email : str
            The email address to invite.

        xi_workspace_id : str
            The customer workspace a reseller's API key acts on.

        role : typing.Optional[CreateTeamInviteRequestRole]
            The role the invitee joins with: 'workspace_admin' or 'workspace_member'.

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
            await client.reception.team.invites.create(
                xi_workspace_id="xi-workspace-id",
                email="sam@example.com",
            )


        asyncio.run(main())
        """
        return to_async(super().create)(
            email=email,
            xi_workspace_id=xi_workspace_id,
            **dict[str, Any](
                {k: v for k, v in {"role": role}.items() if v is not SENTINEL}
            ),
            request_options=request_options,
        )

    def cancel(  # type: ignore[override]
        self,
        *,
        email: str,
        xi_workspace_id: str,
        request_options: Optional[RequestOptions] = None,
    ) -> Awaitable[dict]:
        """
        Cancel a pending invite, freeing its seat.

        Parameters
        ----------
        email : str
            Email address the pending invite was sent to.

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
            await client.reception.team.invites.cancel(
                xi_workspace_id="xi-workspace-id",
                email="jane@example.com",
            )


        asyncio.run(main())
        """
        return to_async(super().cancel)(
            email=email,
            xi_workspace_id=xi_workspace_id,
            request_options=request_options,
        )


class AsyncRawInvitesClient:
    """
    Async raw-response client for AsyncInvitesClient.
    """

    def __init__(self, client: AsyncInvitesClient):
        self._client = client
        self._client_wrapper = client._client_wrapper

    async def list(
        self, *, xi_workspace_id: str, request_options: Optional[RequestOptions] = None
    ) -> HttpResponse[List[ReceptionTeamInviteResponse]]:
        data = await AsyncInvitesClient.list(
            self._client,
            xi_workspace_id=xi_workspace_id,
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)

    async def create(
        self,
        *,
        email: str,
        xi_workspace_id: str,
        role: Optional[CreateTeamInviteRequestRole] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[dict]:
        data = await AsyncInvitesClient.create(
            self._client,
            email=email,
            xi_workspace_id=xi_workspace_id,
            **dict[str, Any](
                {k: v for k, v in {"role": role}.items() if v is not SENTINEL}
            ),
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)

    async def cancel(
        self,
        *,
        email: str,
        xi_workspace_id: str,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[dict]:
        data = await AsyncInvitesClient.cancel(
            self._client,
            email=email,
            xi_workspace_id=xi_workspace_id,
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)
