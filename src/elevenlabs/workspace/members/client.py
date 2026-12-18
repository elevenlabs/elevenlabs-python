from typing import Any, Optional, cast as _typing_cast, List, Union
from ...services.utils.validator import Validator
from ...services.utils.base_service import BaseService
from ...types.utils.sentinel import SENTINEL
from ...types.utils.cast_models import cast_models
from ...types.utils.base_model import construct_lenient
from ...types.utils.base_model import build_request_model
from ...types import (
    GetMemberUsageLimitResponseModel,
    HttpValidationError,
    SeatType,
    UpdateMemberRequest,
    UpdateMemberUsageLimitRequestModel,
    UpdateMemberUsageLimitResponseModel,
    UpdateWorkspaceMemberResponseModel,
    WorkspaceMemberResponseModel,
)
from ...net.transport.serializer import Serializer
from ...net.transport.http_response import HttpResponse
from ...net.sdk_config import should_validate_response
from ...net.sdk_config import SdkConfig
from ...net.environment.environment import ElevenLabsEnvironment
from ...core.request_options import RequestOptions
from ...services.async_.utils.to_async import to_async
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
        self._update_config: SdkConfig = {}
        self._get_usage_limit_config: SdkConfig = {}
        self._update_usage_limit_config: SdkConfig = {}

    def set_list_config(self, config: SdkConfig):
        """
        Sets method-level configuration for list.

        :param SdkConfig config: Configuration dictionary to override service-level defaults.
        :return: The service instance for method chaining.
        """
        self._list_config = config
        return self

    def set_update_config(self, config: SdkConfig):
        """
        Sets method-level configuration for update.

        :param SdkConfig config: Configuration dictionary to override service-level defaults.
        :return: The service instance for method chaining.
        """
        self._update_config = config
        return self

    def set_get_usage_limit_config(self, config: SdkConfig):
        """
        Sets method-level configuration for get_usage_limit.

        :param SdkConfig config: Configuration dictionary to override service-level defaults.
        :return: The service instance for method chaining.
        """
        self._get_usage_limit_config = config
        return self

    def set_update_usage_limit_config(self, config: SdkConfig):
        """
        Sets method-level configuration for update_usage_limit.

        :param SdkConfig config: Configuration dictionary to override service-level defaults.
        :return: The service instance for method chaining.
        """
        self._update_usage_limit_config = config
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
        self, *, request_options: Optional[RequestOptions] = None
    ) -> List[WorkspaceMemberResponseModel]:
        """
        Gets a list of all members of the workspace, including locked members. Service accounts are excluded. Requires the workspace_members_read permission.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[WorkspaceMemberResponseModel]
            Successful Response

        Examples
        --------
        from elevenlabs import ElevenLabs
        from elevenlabs.environment import ElevenLabsEnvironment

        client = ElevenLabs(
            environment=ElevenLabsEnvironment.PRODUCTION,
        )
        client.workspace.members.list()
        """

        resolved_config = self._get_resolved_config(self._list_config, request_options)

        serialized_request = (
            Serializer(
                f"{self._resolve_base_url(resolved_config) or ElevenLabsEnvironment.DEFAULT.url}/v1/workspace/members",
                [],
                resolved_config,
            )
            .add_header("xi-api-key", self._global_headers.get("xi-api-key"))
            .serialize()
            .set_method("GET")
        )

        response, status, _ = self.send_request(serialized_request)
        return _typing_cast(
            List[WorkspaceMemberResponseModel],
            (
                [
                    WorkspaceMemberResponseModel.model_validate(item)
                    for item in (response if isinstance(response, list) else [])
                ]
                if should_validate_response(resolved_config)
                else construct_lenient(
                    List[WorkspaceMemberResponseModel],
                    (response if isinstance(response, list) else []),
                )
            ),
        )

    @cast_models
    def update(
        self,
        *,
        email: str,
        is_locked: Union[bool, None] = SENTINEL,
        workspace_role: Optional[SeatType] = SENTINEL,
        workspace_seat_type: Optional[SeatType] = SENTINEL,
        allow_downgrade_to_basic_seat: Optional[bool] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> UpdateWorkspaceMemberResponseModel:
        """
        Updates attributes of a workspace member. Apart from the email identifier, all parameters will remain unchanged unless specified. This endpoint may only be called by workspace administrators.

        Parameters
        ----------
        email : str
            Email of the target user.

        is_locked : typing.Optional[bool]
            Whether to lock or unlock the user account.

        workspace_role : typing.Optional[SeatType]
            The workspace role of the user. This is deprecated, use `workspace_seat_type` instead.

        workspace_seat_type : typing.Optional[SeatType]
            The workspace seat type

        allow_downgrade_to_basic_seat : typing.Optional[bool]
            When unlocking a user whose original seat type has no seats available but a basic seat is available, downgrade the user to a basic seat instead of failing.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        UpdateWorkspaceMemberResponseModel
            Successful Response

        Examples
        --------
        from elevenlabs import ElevenLabs
        from elevenlabs.environment import ElevenLabsEnvironment

        client = ElevenLabs(
            environment=ElevenLabsEnvironment.PRODUCTION,
        )
        client.workspace.members.update(
            email="email",
        )
        """

        resolved_config = self._get_resolved_config(
            self._update_config, request_options
        )

        request_body = build_request_model(
            UpdateMemberRequest,
            email=email,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "is_locked": is_locked,
                        "workspace_role": workspace_role,
                        "workspace_seat_type": workspace_seat_type,
                        "allow_downgrade_to_basic_seat": allow_downgrade_to_basic_seat,
                    }.items()
                    if v is not SENTINEL
                }
            ),
        )
        Validator(UpdateMemberRequest).validate(request_body, "request_body")
        serialized_request = (
            Serializer(
                f"{self._resolve_base_url(resolved_config) or ElevenLabsEnvironment.DEFAULT.url}/v1/workspace/members",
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
            UpdateWorkspaceMemberResponseModel,
            (
                None
                if response in (b"", "")
                else (
                    UpdateWorkspaceMemberResponseModel.model_validate(response)
                    if should_validate_response(resolved_config)
                    else construct_lenient(UpdateWorkspaceMemberResponseModel, response)
                )
            ),
        )

    @cast_models
    def get_usage_limit(
        self, user_id: str, *, request_options: Optional[RequestOptions] = None
    ) -> GetMemberUsageLimitResponseModel:
        """
        Returns the monthly credit usage limit of a workspace member or service account. Limited to workspace administrators and to service accounts with the `usage_limits_manage` workspace permission.

        Parameters
        ----------
        user_id : str
            User ID of the target user.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetMemberUsageLimitResponseModel
            Successful Response

        Examples
        --------
        from elevenlabs import ElevenLabs
        from elevenlabs.environment import ElevenLabsEnvironment

        client = ElevenLabs(
            environment=ElevenLabsEnvironment.PRODUCTION,
        )
        client.workspace.members.get_usage_limit(
            user_id="user_id",
        )
        """

        Validator(str).validate(user_id, "user_id")

        resolved_config = self._get_resolved_config(
            self._get_usage_limit_config, request_options
        )

        serialized_request = (
            Serializer(
                f"{self._resolve_base_url(resolved_config) or ElevenLabsEnvironment.DEFAULT.url}/v1/workspace/members/{{user_id}}/usage-limit",
                [],
                resolved_config,
            )
            .add_header("xi-api-key", self._global_headers.get("xi-api-key"))
            .add_path("user_id", user_id)
            .serialize()
            .set_method("GET")
        )

        response, status, _ = self.send_request(serialized_request)
        return _typing_cast(
            GetMemberUsageLimitResponseModel,
            (
                None
                if response in (b"", "")
                else (
                    GetMemberUsageLimitResponseModel.model_validate(response)
                    if should_validate_response(resolved_config)
                    else construct_lenient(GetMemberUsageLimitResponseModel, response)
                )
            ),
        )

    @cast_models
    def update_usage_limit(
        self,
        user_id: str,
        *,
        usage_limit: Union[int, None] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> UpdateMemberUsageLimitResponseModel:
        """
        Sets or clears the monthly credit usage limit of a workspace member or service account. Limited to workspace administrators and to service accounts with the `usage_limits_manage` workspace permission.

        Parameters
        ----------
        user_id : str
            User ID of the target user.

        usage_limit : typing.Optional[int]
            Monthly credit usage limit for the member. Set to null to remove the limit.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        UpdateMemberUsageLimitResponseModel
            Successful Response

        Examples
        --------
        from elevenlabs import ElevenLabs
        from elevenlabs.environment import ElevenLabsEnvironment

        client = ElevenLabs(
            environment=ElevenLabsEnvironment.PRODUCTION,
        )
        client.workspace.members.update_usage_limit(
            user_id="user_id",
            usage_limit=4,
        )
        """

        Validator(str).validate(user_id, "user_id")

        resolved_config = self._get_resolved_config(
            self._update_usage_limit_config, request_options
        )

        request_body = build_request_model(
            UpdateMemberUsageLimitRequestModel,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {"usage_limit": usage_limit}.items()
                    if v is not SENTINEL
                }
            ),
        )
        Validator(UpdateMemberUsageLimitRequestModel).validate(
            request_body, "request_body"
        )
        serialized_request = (
            Serializer(
                f"{self._resolve_base_url(resolved_config) or ElevenLabsEnvironment.DEFAULT.url}/v1/workspace/members/{{user_id}}/usage-limit",
                [],
                resolved_config,
            )
            .add_header("xi-api-key", self._global_headers.get("xi-api-key"))
            .add_path("user_id", user_id)
            .serialize()
            .set_method("PUT")
            .set_body(request_body)
        )

        response, status, _ = self.send_request(serialized_request)
        return _typing_cast(
            UpdateMemberUsageLimitResponseModel,
            (
                None
                if response in (b"", "")
                else (
                    UpdateMemberUsageLimitResponseModel.model_validate(response)
                    if should_validate_response(resolved_config)
                    else construct_lenient(
                        UpdateMemberUsageLimitResponseModel, response
                    )
                )
            ),
        )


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
        self, *, request_options: Optional[RequestOptions] = None
    ) -> HttpResponse[List[WorkspaceMemberResponseModel]]:
        data = MembersClient.list(self._client, request_options=request_options)
        return HttpResponse(data=data, response=self._client._last_response)

    def update(
        self,
        *,
        email: str,
        is_locked: Union[bool, None] = SENTINEL,
        workspace_role: Optional[SeatType] = SENTINEL,
        workspace_seat_type: Optional[SeatType] = SENTINEL,
        allow_downgrade_to_basic_seat: Optional[bool] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[UpdateWorkspaceMemberResponseModel]:
        data = MembersClient.update(
            self._client,
            email=email,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "is_locked": is_locked,
                        "workspace_role": workspace_role,
                        "workspace_seat_type": workspace_seat_type,
                        "allow_downgrade_to_basic_seat": allow_downgrade_to_basic_seat,
                    }.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)

    def get_usage_limit(
        self, user_id: str, *, request_options: Optional[RequestOptions] = None
    ) -> HttpResponse[GetMemberUsageLimitResponseModel]:
        data = MembersClient.get_usage_limit(
            self._client, user_id, request_options=request_options
        )
        return HttpResponse(data=data, response=self._client._last_response)

    def update_usage_limit(
        self,
        user_id: str,
        *,
        usage_limit: Union[int, None] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[UpdateMemberUsageLimitResponseModel]:
        data = MembersClient.update_usage_limit(
            self._client,
            user_id,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {"usage_limit": usage_limit}.items()
                    if v is not SENTINEL
                }
            ),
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
        self, *, request_options: Optional[RequestOptions] = None
    ) -> Awaitable[List[WorkspaceMemberResponseModel]]:
        """
        Gets a list of all members of the workspace, including locked members. Service accounts are excluded. Requires the workspace_members_read permission.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[WorkspaceMemberResponseModel]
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
            await client.workspace.members.list()


        asyncio.run(main())
        """
        return to_async(super().list)(request_options=request_options)

    def update(  # type: ignore[override]
        self,
        *,
        email: str,
        is_locked: Union[bool, None] = SENTINEL,
        workspace_role: Optional[SeatType] = SENTINEL,
        workspace_seat_type: Optional[SeatType] = SENTINEL,
        allow_downgrade_to_basic_seat: Optional[bool] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> Awaitable[UpdateWorkspaceMemberResponseModel]:
        """
        Updates attributes of a workspace member. Apart from the email identifier, all parameters will remain unchanged unless specified. This endpoint may only be called by workspace administrators.

        Parameters
        ----------
        email : str
            Email of the target user.

        is_locked : typing.Optional[bool]
            Whether to lock or unlock the user account.

        workspace_role : typing.Optional[SeatType]
            The workspace role of the user. This is deprecated, use `workspace_seat_type` instead.

        workspace_seat_type : typing.Optional[SeatType]
            The workspace seat type

        allow_downgrade_to_basic_seat : typing.Optional[bool]
            When unlocking a user whose original seat type has no seats available but a basic seat is available, downgrade the user to a basic seat instead of failing.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        UpdateWorkspaceMemberResponseModel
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
            await client.workspace.members.update(
                email="email",
            )


        asyncio.run(main())
        """
        return to_async(super().update)(
            email=email,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "is_locked": is_locked,
                        "workspace_role": workspace_role,
                        "workspace_seat_type": workspace_seat_type,
                        "allow_downgrade_to_basic_seat": allow_downgrade_to_basic_seat,
                    }.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )

    def get_usage_limit(  # type: ignore[override]
        self, user_id: str, *, request_options: Optional[RequestOptions] = None
    ) -> Awaitable[GetMemberUsageLimitResponseModel]:
        """
        Returns the monthly credit usage limit of a workspace member or service account. Limited to workspace administrators and to service accounts with the `usage_limits_manage` workspace permission.

        Parameters
        ----------
        user_id : str
            User ID of the target user.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetMemberUsageLimitResponseModel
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
            await client.workspace.members.get_usage_limit(
                user_id="user_id",
            )


        asyncio.run(main())
        """
        return to_async(super().get_usage_limit)(
            user_id, request_options=request_options
        )

    def update_usage_limit(  # type: ignore[override]
        self,
        user_id: str,
        *,
        usage_limit: Union[int, None] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> Awaitable[UpdateMemberUsageLimitResponseModel]:
        """
        Sets or clears the monthly credit usage limit of a workspace member or service account. Limited to workspace administrators and to service accounts with the `usage_limits_manage` workspace permission.

        Parameters
        ----------
        user_id : str
            User ID of the target user.

        usage_limit : typing.Optional[int]
            Monthly credit usage limit for the member. Set to null to remove the limit.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        UpdateMemberUsageLimitResponseModel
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
            await client.workspace.members.update_usage_limit(
                user_id="user_id",
                usage_limit=4,
            )


        asyncio.run(main())
        """
        return to_async(super().update_usage_limit)(
            user_id,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {"usage_limit": usage_limit}.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )


class AsyncRawMembersClient:
    """
    Async raw-response client for AsyncMembersClient.
    """

    def __init__(self, client: AsyncMembersClient):
        self._client = client
        self._client_wrapper = client._client_wrapper

    async def list(
        self, *, request_options: Optional[RequestOptions] = None
    ) -> HttpResponse[List[WorkspaceMemberResponseModel]]:
        data = await AsyncMembersClient.list(
            self._client, request_options=request_options
        )
        return HttpResponse(data=data, response=self._client._last_response)

    async def update(
        self,
        *,
        email: str,
        is_locked: Union[bool, None] = SENTINEL,
        workspace_role: Optional[SeatType] = SENTINEL,
        workspace_seat_type: Optional[SeatType] = SENTINEL,
        allow_downgrade_to_basic_seat: Optional[bool] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[UpdateWorkspaceMemberResponseModel]:
        data = await AsyncMembersClient.update(
            self._client,
            email=email,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "is_locked": is_locked,
                        "workspace_role": workspace_role,
                        "workspace_seat_type": workspace_seat_type,
                        "allow_downgrade_to_basic_seat": allow_downgrade_to_basic_seat,
                    }.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)

    async def get_usage_limit(
        self, user_id: str, *, request_options: Optional[RequestOptions] = None
    ) -> HttpResponse[GetMemberUsageLimitResponseModel]:
        data = await AsyncMembersClient.get_usage_limit(
            self._client, user_id, request_options=request_options
        )
        return HttpResponse(data=data, response=self._client._last_response)

    async def update_usage_limit(
        self,
        user_id: str,
        *,
        usage_limit: Union[int, None] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[UpdateMemberUsageLimitResponseModel]:
        data = await AsyncMembersClient.update_usage_limit(
            self._client,
            user_id,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {"usage_limit": usage_limit}.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)
