from typing import Any, Optional, cast as _typing_cast, List, Union
from ....services.utils.validator import Validator
from ....services.utils.base_service import BaseService
from ....types.utils.cast_models import cast_models
from ....types.utils.base_model import construct_lenient
from ....types.utils.base_model import build_request_model
from ....types import (
    BodySmbUpdateTeamMemberRole,
    BodySmbUpdateTeamMemberRoleRole,
    HttpValidationError,
    ReceptionTeamMemberResponse,
)
from ....net.transport.serializer import Serializer
from ....net.transport.http_response import HttpResponse
from ....net.sdk_config import should_validate_response
from ....net.sdk_config import SdkConfig
from ....net.environment.environment import ElevenLabsEnvironment
from ....core.request_options import RequestOptions
from ....services.async_.utils.to_async import to_async
from typing import Awaitable


class MembersClient(BaseService):
    """
    Fern-style resource client for MembersClient.
    Exposes this resource's endpoints and, when the resource has sub-resources, lazy
    accessors to its child clients (`client.<parent>.<child>.method(...)`).
    Inherits authentication, base-url and request handling from BaseService.
    """

    def __init__(self, *args, **kwargs):
        """Initialize the resource client, its child clients and method-level configs."""
        super().__init__(*args, **kwargs)
        self._raw_client = self.with_raw_response
        self._list_config: SdkConfig = {}
        self._update_role_config: SdkConfig = {}
        self._remove_config: SdkConfig = {}

    def set_list_config(self, config: SdkConfig):
        """
        Sets method-level configuration for list.

        :param SdkConfig config: Configuration dictionary to override service-level defaults.
        :return: The service instance for method chaining.
        """
        self._list_config = config
        return self

    def set_update_role_config(self, config: SdkConfig):
        """
        Sets method-level configuration for update_role.

        :param SdkConfig config: Configuration dictionary to override service-level defaults.
        :return: The service instance for method chaining.
        """
        self._update_role_config = config
        return self

    def set_remove_config(self, config: SdkConfig):
        """
        Sets method-level configuration for remove.

        :param SdkConfig config: Configuration dictionary to override service-level defaults.
        :return: The service instance for method chaining.
        """
        self._remove_config = config
        return self

    @property
    def with_raw_response(self) -> "RawMembersClient":
        """
        Returns a raw-response client whose methods mirror this resource but return
        ``HttpResponse[T]`` (parsed body plus the raw status code and headers) instead of
        the bare deserialized body.
        """
        return RawMembersClient(self)

    @cast_models
    def list(
        self, *, xi_workspace_id: str, request_options: Optional[RequestOptions] = None
    ) -> List[ReceptionTeamMemberResponse]:
        """
        List the workspace's members, suspended members last.

        Parameters
        ----------
        xi_workspace_id : str
            The customer workspace a reseller's API key acts on.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[ReceptionTeamMemberResponse]
            Successful Response

        Examples
        --------
        from elevenlabs import ElevenLabs
        from elevenlabs.environment import ElevenLabsEnvironment

        client = ElevenLabs(
            environment=ElevenLabsEnvironment.PRODUCTION,
        )
        client.reception.team.members.list(
            xi_workspace_id="xi-workspace-id",
        )
        """

        Validator(str).validate(xi_workspace_id, "xi_workspace_id")

        resolved_config = self._get_resolved_config(self._list_config, request_options)

        serialized_request = (
            Serializer(
                f"{self._resolve_base_url(resolved_config) or ElevenLabsEnvironment.DEFAULT.url}/v1/reception/team/members",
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
            List[ReceptionTeamMemberResponse],
            (
                [
                    ReceptionTeamMemberResponse.model_validate(item)
                    for item in (response if isinstance(response, list) else [])
                ]
                if should_validate_response(resolved_config)
                else construct_lenient(
                    List[ReceptionTeamMemberResponse],
                    (response if isinstance(response, list) else []),
                )
            ),
        )

    @cast_models
    def update_role(
        self,
        user_id: str,
        *,
        role: BodySmbUpdateTeamMemberRoleRole,
        xi_workspace_id: str,
        request_options: Optional[RequestOptions] = None,
    ) -> dict:
        """
        Promote a member to admin or demote an admin to member.

        Parameters
        ----------
        user_id : str
            User ID of the member to update

        role : BodySmbUpdateTeamMemberRoleRole
            The member's new role.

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
        client.reception.team.members.update_role(
            user_id="user_id",
            xi_workspace_id="xi-workspace-id",
            role="workspace_admin",
        )
        """

        Validator(str).validate(user_id, "user_id")
        Validator(str).validate(xi_workspace_id, "xi_workspace_id")

        resolved_config = self._get_resolved_config(
            self._update_role_config, request_options
        )

        request_body = build_request_model(BodySmbUpdateTeamMemberRole, role=role)
        Validator(BodySmbUpdateTeamMemberRole).validate(request_body, "request_body")
        serialized_request = (
            Serializer(
                f"{self._resolve_base_url(resolved_config) or ElevenLabsEnvironment.DEFAULT.url}/v1/reception/team/members/{{user_id}}",
                [],
                resolved_config,
            )
            .add_header("xi-api-key", self._global_headers.get("xi-api-key"))
            .add_header("xi-workspace-id", xi_workspace_id)
            .add_path("user_id", user_id)
            .serialize()
            .set_method("PATCH")
            .set_body(request_body)
        )

        response, status, _ = self.send_request(serialized_request)
        return _typing_cast(dict, response)

    @cast_models
    def remove(
        self,
        user_id: str,
        *,
        xi_workspace_id: str,
        request_options: Optional[RequestOptions] = None,
    ) -> dict:
        """
        Remove a member from the workspace. Their seat goes to a suspended member, if any.

        Parameters
        ----------
        user_id : str
            User ID of the member to remove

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
        client.reception.team.members.remove(
            user_id="user_id",
            xi_workspace_id="xi-workspace-id",
        )
        """

        Validator(str).validate(user_id, "user_id")
        Validator(str).validate(xi_workspace_id, "xi_workspace_id")

        resolved_config = self._get_resolved_config(
            self._remove_config, request_options
        )

        serialized_request = (
            Serializer(
                f"{self._resolve_base_url(resolved_config) or ElevenLabsEnvironment.DEFAULT.url}/v1/reception/team/members/{{user_id}}",
                [],
                resolved_config,
            )
            .add_header("xi-api-key", self._global_headers.get("xi-api-key"))
            .add_header("xi-workspace-id", xi_workspace_id)
            .add_path("user_id", user_id)
            .serialize()
            .set_method("DELETE")
        )

        response, status, _ = self.send_request(serialized_request)
        return _typing_cast(dict, response)


class RawMembersClient:
    """
    Raw-response client for MembersClient.

    Each method delegates to the matching :class:`MembersClient` method and wraps the result in
    an ``HttpResponse[T]`` so callers can read ``.data`` alongside ``.status_code`` and
    ``.headers``.
    """

    def __init__(self, client: MembersClient):
        self._client = client
        self._client_wrapper = client._client_wrapper

    def list(
        self, *, xi_workspace_id: str, request_options: Optional[RequestOptions] = None
    ) -> HttpResponse[List[ReceptionTeamMemberResponse]]:
        data = MembersClient.list(
            self._client,
            xi_workspace_id=xi_workspace_id,
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)

    def update_role(
        self,
        user_id: str,
        *,
        role: BodySmbUpdateTeamMemberRoleRole,
        xi_workspace_id: str,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[dict]:
        data = MembersClient.update_role(
            self._client,
            user_id,
            role=role,
            xi_workspace_id=xi_workspace_id,
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)

    def remove(
        self,
        user_id: str,
        *,
        xi_workspace_id: str,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[dict]:
        data = MembersClient.remove(
            self._client,
            user_id,
            xi_workspace_id=xi_workspace_id,
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)


class AsyncMembersClient(MembersClient):
    """
    Async wrapper for MembersClient. Mirrors the sync client's endpoints (awaitable) and, for a
    resource with sub-resources, its lazy child accessors (returning the async child clients).
    """

    @property
    def with_raw_response(self) -> "AsyncRawMembersClient":  # type: ignore[override]
        """
        Returns an async raw-response client whose methods mirror this resource but return
        ``HttpResponse[T]`` (parsed body plus the raw status code and headers).
        """
        return AsyncRawMembersClient(self)

    def list(  # type: ignore[override]
        self, *, xi_workspace_id: str, request_options: Optional[RequestOptions] = None
    ) -> Awaitable[List[ReceptionTeamMemberResponse]]:
        """
        List the workspace's members, suspended members last.

        Parameters
        ----------
        xi_workspace_id : str
            The customer workspace a reseller's API key acts on.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[ReceptionTeamMemberResponse]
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
            await client.reception.team.members.list(
                xi_workspace_id="xi-workspace-id",
            )


        asyncio.run(main())
        """
        return to_async(super().list)(
            xi_workspace_id=xi_workspace_id, request_options=request_options
        )

    def update_role(  # type: ignore[override]
        self,
        user_id: str,
        *,
        role: BodySmbUpdateTeamMemberRoleRole,
        xi_workspace_id: str,
        request_options: Optional[RequestOptions] = None,
    ) -> Awaitable[dict]:
        """
        Promote a member to admin or demote an admin to member.

        Parameters
        ----------
        user_id : str
            User ID of the member to update

        role : BodySmbUpdateTeamMemberRoleRole
            The member's new role.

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
            await client.reception.team.members.update_role(
                user_id="user_id",
                xi_workspace_id="xi-workspace-id",
                role="workspace_admin",
            )


        asyncio.run(main())
        """
        return to_async(super().update_role)(
            user_id,
            role=role,
            xi_workspace_id=xi_workspace_id,
            request_options=request_options,
        )

    def remove(  # type: ignore[override]
        self,
        user_id: str,
        *,
        xi_workspace_id: str,
        request_options: Optional[RequestOptions] = None,
    ) -> Awaitable[dict]:
        """
        Remove a member from the workspace. Their seat goes to a suspended member, if any.

        Parameters
        ----------
        user_id : str
            User ID of the member to remove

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
            await client.reception.team.members.remove(
                user_id="user_id",
                xi_workspace_id="xi-workspace-id",
            )


        asyncio.run(main())
        """
        return to_async(super().remove)(
            user_id, xi_workspace_id=xi_workspace_id, request_options=request_options
        )


class AsyncRawMembersClient:
    """
    Async raw-response client for AsyncMembersClient.
    """

    def __init__(self, client: AsyncMembersClient):
        self._client = client
        self._client_wrapper = client._client_wrapper

    async def list(
        self, *, xi_workspace_id: str, request_options: Optional[RequestOptions] = None
    ) -> HttpResponse[List[ReceptionTeamMemberResponse]]:
        data = await AsyncMembersClient.list(
            self._client,
            xi_workspace_id=xi_workspace_id,
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)

    async def update_role(
        self,
        user_id: str,
        *,
        role: BodySmbUpdateTeamMemberRoleRole,
        xi_workspace_id: str,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[dict]:
        data = await AsyncMembersClient.update_role(
            self._client,
            user_id,
            role=role,
            xi_workspace_id=xi_workspace_id,
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)

    async def remove(
        self,
        user_id: str,
        *,
        xi_workspace_id: str,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[dict]:
        data = await AsyncMembersClient.remove(
            self._client,
            user_id,
            xi_workspace_id=xi_workspace_id,
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)
