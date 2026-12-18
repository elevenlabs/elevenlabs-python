from typing import Any, Optional, cast as _typing_cast, Union
from ....services.utils.validator import Validator
from ....services.utils.base_service import BaseService
from ....types.utils.cast_models import cast_models
from ....types.utils.base_model import construct_lenient
from ....types.utils.base_model import build_request_model
from ....types import (
    BodySmbResellerResendWorkspaceInvite,
    BodySmbResellerRevokeWorkspaceInvite,
    CreateTeamInviteRequest,
    HttpValidationError,
    ReceptionResellerWorkspaceTeamResponse,
)
from ....net.transport.serializer import Serializer
from ....net.transport.http_response import HttpResponse
from ....net.sdk_config import should_validate_response
from ....net.sdk_config import SdkConfig
from ....net.environment.environment import ElevenLabsEnvironment
from ....core.request_options import RequestOptions
from ....services.async_.utils.to_async import to_async
from typing import Awaitable


class TeamClient(BaseService):
    """
    Fern-style resource client for TeamClient.
    Exposes this resource's endpoints and, when the resource has sub-resources, lazy
    accessors to its child clients (`client.<parent>.<child>.method(...)`).
    Inherits authentication, base-url and request handling from BaseService.
    """

    def __init__(self, *args, **kwargs):
        """Initialize the resource client, its child clients and method-level configs."""
        super().__init__(*args, **kwargs)
        self._raw_client = self.with_raw_response
        self._get_config: SdkConfig = {}
        self._invite_config: SdkConfig = {}
        self._resend_invite_config: SdkConfig = {}
        self._revoke_invite_config: SdkConfig = {}
        self._remove_member_config: SdkConfig = {}

    def set_get_config(self, config: SdkConfig):
        """
        Sets method-level configuration for get.

        :param SdkConfig config: Configuration dictionary to override service-level defaults.
        :return: The service instance for method chaining.
        """
        self._get_config = config
        return self

    def set_invite_config(self, config: SdkConfig):
        """
        Sets method-level configuration for invite.

        :param SdkConfig config: Configuration dictionary to override service-level defaults.
        :return: The service instance for method chaining.
        """
        self._invite_config = config
        return self

    def set_resend_invite_config(self, config: SdkConfig):
        """
        Sets method-level configuration for resend_invite.

        :param SdkConfig config: Configuration dictionary to override service-level defaults.
        :return: The service instance for method chaining.
        """
        self._resend_invite_config = config
        return self

    def set_revoke_invite_config(self, config: SdkConfig):
        """
        Sets method-level configuration for revoke_invite.

        :param SdkConfig config: Configuration dictionary to override service-level defaults.
        :return: The service instance for method chaining.
        """
        self._revoke_invite_config = config
        return self

    def set_remove_member_config(self, config: SdkConfig):
        """
        Sets method-level configuration for remove_member.

        :param SdkConfig config: Configuration dictionary to override service-level defaults.
        :return: The service instance for method chaining.
        """
        self._remove_member_config = config
        return self

    @property
    def with_raw_response(self) -> "RawTeamClient":
        """
        Returns a raw-response client whose methods mirror this resource but return
        ``HttpResponse[T]`` (parsed body plus the raw status code and headers) instead of
        the bare deserialized body.
        """
        return RawTeamClient(self)

    @cast_models
    def get(
        self, workspace_id: str, *, request_options: Optional[RequestOptions] = None
    ) -> ReceptionResellerWorkspaceTeamResponse:
        """
        The workspace's members, pending invites and team cap.

        Parameters
        ----------
        workspace_id : str
            ID of the customer workspace. Returned when you provision one; list them with `GET /v1/reception/reseller/workspaces`.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ReceptionResellerWorkspaceTeamResponse
            Successful Response

        Examples
        --------
        from elevenlabs import ElevenLabs
        from elevenlabs.environment import ElevenLabsEnvironment

        client = ElevenLabs(
            environment=ElevenLabsEnvironment.PRODUCTION,
        )
        client.reception.workspaces.team.get(
            workspace_id="3f2c9a7e1b4d4c8e9a6f0b2d5e7c1a93",
        )
        """

        Validator(str).validate(workspace_id, "workspace_id")

        resolved_config = self._get_resolved_config(self._get_config, request_options)

        serialized_request = (
            Serializer(
                f"{self._resolve_base_url(resolved_config) or ElevenLabsEnvironment.DEFAULT.url}/v1/reception/reseller/workspaces/{{workspace_id}}/team",
                [],
                resolved_config,
            )
            .add_header("xi-api-key", self._global_headers.get("xi-api-key"))
            .add_path("workspace_id", workspace_id)
            .serialize()
            .set_method("GET")
        )

        response, status, _ = self.send_request(serialized_request)
        return _typing_cast(
            ReceptionResellerWorkspaceTeamResponse,
            (
                None
                if response in (b"", "")
                else (
                    ReceptionResellerWorkspaceTeamResponse.model_validate(response)
                    if should_validate_response(resolved_config)
                    else construct_lenient(
                        ReceptionResellerWorkspaceTeamResponse, response
                    )
                )
            ),
        )

    @cast_models
    def invite(
        self,
        workspace_id: str,
        *,
        request: CreateTeamInviteRequest,
        request_options: Optional[RequestOptions] = None,
    ) -> ReceptionResellerWorkspaceTeamResponse:
        """
        Email an invite to join the workspace, within the plan's team limit. Returns the updated team.

        Parameters
        ----------
        workspace_id : str
            ID of the customer workspace. Returned when you provision one; list them with `GET /v1/reception/reseller/workspaces`.

        request : CreateTeamInviteRequest

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ReceptionResellerWorkspaceTeamResponse
            Successful Response

        Examples
        --------
        from elevenlabs import ElevenLabs
        from elevenlabs.environment import ElevenLabsEnvironment
        from elevenlabs.types import CreateTeamInviteRequest

        client = ElevenLabs(
            environment=ElevenLabsEnvironment.PRODUCTION,
        )
        client.reception.workspaces.team.invite(
            workspace_id="3f2c9a7e1b4d4c8e9a6f0b2d5e7c1a93",
            request=CreateTeamInviteRequest(
                email="sam@example.com"
            ),
        )
        """

        Validator(str).validate(workspace_id, "workspace_id")

        resolved_config = self._get_resolved_config(
            self._invite_config, request_options
        )

        request_body = request
        Validator(CreateTeamInviteRequest).validate(request_body, "request_body")
        serialized_request = (
            Serializer(
                f"{self._resolve_base_url(resolved_config) or ElevenLabsEnvironment.DEFAULT.url}/v1/reception/reseller/workspaces/{{workspace_id}}/team/invites",
                [],
                resolved_config,
            )
            .add_header("xi-api-key", self._global_headers.get("xi-api-key"))
            .add_path("workspace_id", workspace_id)
            .serialize()
            .set_method("POST")
            .set_body(request_body)
        )

        response, status, _ = self.send_request(serialized_request)
        return _typing_cast(
            ReceptionResellerWorkspaceTeamResponse,
            (
                None
                if response in (b"", "")
                else (
                    ReceptionResellerWorkspaceTeamResponse.model_validate(response)
                    if should_validate_response(resolved_config)
                    else construct_lenient(
                        ReceptionResellerWorkspaceTeamResponse, response
                    )
                )
            ),
        )

    @cast_models
    def resend_invite(
        self,
        workspace_id: str,
        *,
        email: str,
        request_options: Optional[RequestOptions] = None,
    ) -> ReceptionResellerWorkspaceTeamResponse:
        """
        Email a pending invite again. Returns the updated team.

        Parameters
        ----------
        workspace_id : str
            ID of the customer workspace. Returned when you provision one; list them with `GET /v1/reception/reseller/workspaces`.

        email : str
            Email address the invite was sent to.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ReceptionResellerWorkspaceTeamResponse
            Successful Response

        Examples
        --------
        from elevenlabs import ElevenLabs
        from elevenlabs.environment import ElevenLabsEnvironment

        client = ElevenLabs(
            environment=ElevenLabsEnvironment.PRODUCTION,
        )
        client.reception.workspaces.team.resend_invite(
            workspace_id="3f2c9a7e1b4d4c8e9a6f0b2d5e7c1a93",
            email="email",
        )
        """

        Validator(str).validate(workspace_id, "workspace_id")

        resolved_config = self._get_resolved_config(
            self._resend_invite_config, request_options
        )

        request_body = build_request_model(
            BodySmbResellerResendWorkspaceInvite, email=email
        )
        Validator(BodySmbResellerResendWorkspaceInvite).validate(
            request_body, "request_body"
        )
        serialized_request = (
            Serializer(
                f"{self._resolve_base_url(resolved_config) or ElevenLabsEnvironment.DEFAULT.url}/v1/reception/reseller/workspaces/{{workspace_id}}/team/invites/resend",
                [],
                resolved_config,
            )
            .add_header("xi-api-key", self._global_headers.get("xi-api-key"))
            .add_path("workspace_id", workspace_id)
            .serialize()
            .set_method("POST")
            .set_body(request_body)
        )

        response, status, _ = self.send_request(serialized_request)
        return _typing_cast(
            ReceptionResellerWorkspaceTeamResponse,
            (
                None
                if response in (b"", "")
                else (
                    ReceptionResellerWorkspaceTeamResponse.model_validate(response)
                    if should_validate_response(resolved_config)
                    else construct_lenient(
                        ReceptionResellerWorkspaceTeamResponse, response
                    )
                )
            ),
        )

    @cast_models
    def revoke_invite(
        self,
        workspace_id: str,
        *,
        email: str,
        request_options: Optional[RequestOptions] = None,
    ) -> ReceptionResellerWorkspaceTeamResponse:
        """
        Cancel a pending invite, freeing its seat. Returns the updated team.

        Parameters
        ----------
        workspace_id : str
            ID of the customer workspace. Returned when you provision one; list them with `GET /v1/reception/reseller/workspaces`.

        email : str
            Email address the invite was sent to.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ReceptionResellerWorkspaceTeamResponse
            Successful Response

        Examples
        --------
        from elevenlabs import ElevenLabs
        from elevenlabs.environment import ElevenLabsEnvironment

        client = ElevenLabs(
            environment=ElevenLabsEnvironment.PRODUCTION,
        )
        client.reception.workspaces.team.revoke_invite(
            workspace_id="3f2c9a7e1b4d4c8e9a6f0b2d5e7c1a93",
            email="email",
        )
        """

        Validator(str).validate(workspace_id, "workspace_id")

        resolved_config = self._get_resolved_config(
            self._revoke_invite_config, request_options
        )

        request_body = build_request_model(
            BodySmbResellerRevokeWorkspaceInvite, email=email
        )
        Validator(BodySmbResellerRevokeWorkspaceInvite).validate(
            request_body, "request_body"
        )
        serialized_request = (
            Serializer(
                f"{self._resolve_base_url(resolved_config) or ElevenLabsEnvironment.DEFAULT.url}/v1/reception/reseller/workspaces/{{workspace_id}}/team/invites/revoke",
                [],
                resolved_config,
            )
            .add_header("xi-api-key", self._global_headers.get("xi-api-key"))
            .add_path("workspace_id", workspace_id)
            .serialize()
            .set_method("POST")
            .set_body(request_body)
        )

        response, status, _ = self.send_request(serialized_request)
        return _typing_cast(
            ReceptionResellerWorkspaceTeamResponse,
            (
                None
                if response in (b"", "")
                else (
                    ReceptionResellerWorkspaceTeamResponse.model_validate(response)
                    if should_validate_response(resolved_config)
                    else construct_lenient(
                        ReceptionResellerWorkspaceTeamResponse, response
                    )
                )
            ),
        )

    @cast_models
    def remove_member(
        self,
        workspace_id: str,
        user_id: str,
        *,
        request_options: Optional[RequestOptions] = None,
    ) -> ReceptionResellerWorkspaceTeamResponse:
        """
        Remove a member from the workspace. Their seat goes to a suspended member, if any. Returns the updated team.

        Parameters
        ----------
        workspace_id : str
            ID of the customer workspace. Returned when you provision one; list them with `GET /v1/reception/reseller/workspaces`.

        user_id : str
            User ID of the member to remove

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ReceptionResellerWorkspaceTeamResponse
            Successful Response

        Examples
        --------
        from elevenlabs import ElevenLabs
        from elevenlabs.environment import ElevenLabsEnvironment

        client = ElevenLabs(
            environment=ElevenLabsEnvironment.PRODUCTION,
        )
        client.reception.workspaces.team.remove_member(
            workspace_id="3f2c9a7e1b4d4c8e9a6f0b2d5e7c1a93",
            user_id="user_id",
        )
        """

        Validator(str).validate(workspace_id, "workspace_id")
        Validator(str).validate(user_id, "user_id")

        resolved_config = self._get_resolved_config(
            self._remove_member_config, request_options
        )

        serialized_request = (
            Serializer(
                f"{self._resolve_base_url(resolved_config) or ElevenLabsEnvironment.DEFAULT.url}/v1/reception/reseller/workspaces/{{workspace_id}}/team/members/{{user_id}}",
                [],
                resolved_config,
            )
            .add_header("xi-api-key", self._global_headers.get("xi-api-key"))
            .add_path("workspace_id", workspace_id)
            .add_path("user_id", user_id)
            .serialize()
            .set_method("DELETE")
        )

        response, status, _ = self.send_request(serialized_request)
        return _typing_cast(
            ReceptionResellerWorkspaceTeamResponse,
            (
                None
                if response in (b"", "")
                else (
                    ReceptionResellerWorkspaceTeamResponse.model_validate(response)
                    if should_validate_response(resolved_config)
                    else construct_lenient(
                        ReceptionResellerWorkspaceTeamResponse, response
                    )
                )
            ),
        )


class RawTeamClient:
    """
    Raw-response client for TeamClient.

    Each method delegates to the matching :class:`TeamClient` method and wraps the result in
    an ``HttpResponse[T]`` so callers can read ``.data`` alongside ``.status_code`` and
    ``.headers``.
    """

    def __init__(self, client: TeamClient):
        self._client = client
        self._client_wrapper = client._client_wrapper

    def get(
        self, workspace_id: str, *, request_options: Optional[RequestOptions] = None
    ) -> HttpResponse[ReceptionResellerWorkspaceTeamResponse]:
        data = TeamClient.get(
            self._client, workspace_id, request_options=request_options
        )
        return HttpResponse(data=data, response=self._client._last_response)

    def invite(
        self,
        workspace_id: str,
        *,
        request: CreateTeamInviteRequest,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[ReceptionResellerWorkspaceTeamResponse]:
        data = TeamClient.invite(
            self._client, workspace_id, request=request, request_options=request_options
        )
        return HttpResponse(data=data, response=self._client._last_response)

    def resend_invite(
        self,
        workspace_id: str,
        *,
        email: str,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[ReceptionResellerWorkspaceTeamResponse]:
        data = TeamClient.resend_invite(
            self._client, workspace_id, email=email, request_options=request_options
        )
        return HttpResponse(data=data, response=self._client._last_response)

    def revoke_invite(
        self,
        workspace_id: str,
        *,
        email: str,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[ReceptionResellerWorkspaceTeamResponse]:
        data = TeamClient.revoke_invite(
            self._client, workspace_id, email=email, request_options=request_options
        )
        return HttpResponse(data=data, response=self._client._last_response)

    def remove_member(
        self,
        workspace_id: str,
        user_id: str,
        *,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[ReceptionResellerWorkspaceTeamResponse]:
        data = TeamClient.remove_member(
            self._client, workspace_id, user_id, request_options=request_options
        )
        return HttpResponse(data=data, response=self._client._last_response)


class AsyncTeamClient(TeamClient):
    """
    Async wrapper for TeamClient. Mirrors the sync client's endpoints (awaitable) and, for a
    resource with sub-resources, its lazy child accessors (returning the async child clients).
    """

    @property
    def with_raw_response(self) -> "AsyncRawTeamClient":  # type: ignore[override]
        """
        Returns an async raw-response client whose methods mirror this resource but return
        ``HttpResponse[T]`` (parsed body plus the raw status code and headers).
        """
        return AsyncRawTeamClient(self)

    def get(  # type: ignore[override]
        self, workspace_id: str, *, request_options: Optional[RequestOptions] = None
    ) -> Awaitable[ReceptionResellerWorkspaceTeamResponse]:
        """
        The workspace's members, pending invites and team cap.

        Parameters
        ----------
        workspace_id : str
            ID of the customer workspace. Returned when you provision one; list them with `GET /v1/reception/reseller/workspaces`.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ReceptionResellerWorkspaceTeamResponse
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
            await client.reception.workspaces.team.get(
                workspace_id="3f2c9a7e1b4d4c8e9a6f0b2d5e7c1a93",
            )


        asyncio.run(main())
        """
        return to_async(super().get)(workspace_id, request_options=request_options)

    def invite(  # type: ignore[override]
        self,
        workspace_id: str,
        *,
        request: CreateTeamInviteRequest,
        request_options: Optional[RequestOptions] = None,
    ) -> Awaitable[ReceptionResellerWorkspaceTeamResponse]:
        """
        Email an invite to join the workspace, within the plan's team limit. Returns the updated team.

        Parameters
        ----------
        workspace_id : str
            ID of the customer workspace. Returned when you provision one; list them with `GET /v1/reception/reseller/workspaces`.

        request : CreateTeamInviteRequest

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ReceptionResellerWorkspaceTeamResponse
            Successful Response

        Examples
        --------
        import asyncio

        from elevenlabs import AsyncElevenLabs
        from elevenlabs.environment import ElevenLabsEnvironment
        from elevenlabs.types import CreateTeamInviteRequest

        client = AsyncElevenLabs(
            environment=ElevenLabsEnvironment.PRODUCTION,
        )


        async def main() -> None:
            await client.reception.workspaces.team.invite(
                workspace_id="3f2c9a7e1b4d4c8e9a6f0b2d5e7c1a93",
                request=CreateTeamInviteRequest(
                    email="sam@example.com"
                ),
            )


        asyncio.run(main())
        """
        return to_async(super().invite)(
            workspace_id, request=request, request_options=request_options
        )

    def resend_invite(  # type: ignore[override]
        self,
        workspace_id: str,
        *,
        email: str,
        request_options: Optional[RequestOptions] = None,
    ) -> Awaitable[ReceptionResellerWorkspaceTeamResponse]:
        """
        Email a pending invite again. Returns the updated team.

        Parameters
        ----------
        workspace_id : str
            ID of the customer workspace. Returned when you provision one; list them with `GET /v1/reception/reseller/workspaces`.

        email : str
            Email address the invite was sent to.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ReceptionResellerWorkspaceTeamResponse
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
            await client.reception.workspaces.team.resend_invite(
                workspace_id="3f2c9a7e1b4d4c8e9a6f0b2d5e7c1a93",
                email="email",
            )


        asyncio.run(main())
        """
        return to_async(super().resend_invite)(
            workspace_id, email=email, request_options=request_options
        )

    def revoke_invite(  # type: ignore[override]
        self,
        workspace_id: str,
        *,
        email: str,
        request_options: Optional[RequestOptions] = None,
    ) -> Awaitable[ReceptionResellerWorkspaceTeamResponse]:
        """
        Cancel a pending invite, freeing its seat. Returns the updated team.

        Parameters
        ----------
        workspace_id : str
            ID of the customer workspace. Returned when you provision one; list them with `GET /v1/reception/reseller/workspaces`.

        email : str
            Email address the invite was sent to.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ReceptionResellerWorkspaceTeamResponse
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
            await client.reception.workspaces.team.revoke_invite(
                workspace_id="3f2c9a7e1b4d4c8e9a6f0b2d5e7c1a93",
                email="email",
            )


        asyncio.run(main())
        """
        return to_async(super().revoke_invite)(
            workspace_id, email=email, request_options=request_options
        )

    def remove_member(  # type: ignore[override]
        self,
        workspace_id: str,
        user_id: str,
        *,
        request_options: Optional[RequestOptions] = None,
    ) -> Awaitable[ReceptionResellerWorkspaceTeamResponse]:
        """
        Remove a member from the workspace. Their seat goes to a suspended member, if any. Returns the updated team.

        Parameters
        ----------
        workspace_id : str
            ID of the customer workspace. Returned when you provision one; list them with `GET /v1/reception/reseller/workspaces`.

        user_id : str
            User ID of the member to remove

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ReceptionResellerWorkspaceTeamResponse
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
            await client.reception.workspaces.team.remove_member(
                workspace_id="3f2c9a7e1b4d4c8e9a6f0b2d5e7c1a93",
                user_id="user_id",
            )


        asyncio.run(main())
        """
        return to_async(super().remove_member)(
            workspace_id, user_id, request_options=request_options
        )


class AsyncRawTeamClient:
    """
    Async raw-response client for AsyncTeamClient.
    """

    def __init__(self, client: AsyncTeamClient):
        self._client = client
        self._client_wrapper = client._client_wrapper

    async def get(
        self, workspace_id: str, *, request_options: Optional[RequestOptions] = None
    ) -> HttpResponse[ReceptionResellerWorkspaceTeamResponse]:
        data = await AsyncTeamClient.get(
            self._client, workspace_id, request_options=request_options
        )
        return HttpResponse(data=data, response=self._client._last_response)

    async def invite(
        self,
        workspace_id: str,
        *,
        request: CreateTeamInviteRequest,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[ReceptionResellerWorkspaceTeamResponse]:
        data = await AsyncTeamClient.invite(
            self._client, workspace_id, request=request, request_options=request_options
        )
        return HttpResponse(data=data, response=self._client._last_response)

    async def resend_invite(
        self,
        workspace_id: str,
        *,
        email: str,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[ReceptionResellerWorkspaceTeamResponse]:
        data = await AsyncTeamClient.resend_invite(
            self._client, workspace_id, email=email, request_options=request_options
        )
        return HttpResponse(data=data, response=self._client._last_response)

    async def revoke_invite(
        self,
        workspace_id: str,
        *,
        email: str,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[ReceptionResellerWorkspaceTeamResponse]:
        data = await AsyncTeamClient.revoke_invite(
            self._client, workspace_id, email=email, request_options=request_options
        )
        return HttpResponse(data=data, response=self._client._last_response)

    async def remove_member(
        self,
        workspace_id: str,
        user_id: str,
        *,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[ReceptionResellerWorkspaceTeamResponse]:
        data = await AsyncTeamClient.remove_member(
            self._client, workspace_id, user_id, request_options=request_options
        )
        return HttpResponse(data=data, response=self._client._last_response)
