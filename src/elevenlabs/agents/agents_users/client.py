from typing import Any, Optional, cast as _typing_cast, Union
from ...services.utils.validator import Validator
from ...services.utils.base_service import BaseService
from ...types.utils.sentinel import SENTINEL
from ...types.utils.cast_models import cast_models
from ...types.utils.base_model import construct_lenient
from ...types.utils.base_model import build_request_model
from ...types import (
    FindAgentsUserByIdentityRequestModel,
    FindAgentsUserByIdentityResponseModel,
    HttpValidationError,
)
from ...net.transport.serializer import Serializer
from ...net.transport.http_response import HttpResponse
from ...net.sdk_config import should_validate_response
from ...net.sdk_config import SdkConfig
from ...net.environment.environment import ElevenLabsEnvironment
from ...core.request_options import RequestOptions
from ...services.async_.utils.to_async import to_async
from typing import Awaitable


class AgentsUsersClient(BaseService):
    """
    Fern-style resource client for AgentsUsersClient.
    Exposes this resource's endpoints and, when the resource has sub-resources, lazy
    accessors to its child clients (`client.<parent>.<child>.method(...)`).
    Inherits authentication, base-url and request handling from BaseService.
    """

    def __init__(self, *args, **kwargs):
        """Initialize the resource client, its child clients and method-level configs."""
        super().__init__(*args, **kwargs)
        self._raw_client = self.with_raw_response
        self._find_by_identity_config: SdkConfig = {}

    def set_find_by_identity_config(self, config: SdkConfig):
        """
        Sets method-level configuration for find_by_identity.

        :param SdkConfig config: Configuration dictionary to override service-level defaults.
        :return: The service instance for method chaining.
        """
        self._find_by_identity_config = config
        return self

    @property
    def with_raw_response(self) -> "RawAgentsUsersClient":
        """
        Returns a raw-response client whose methods mirror this resource but return
        ``HttpResponse[T]`` (parsed body plus the raw status code and headers) instead of
        the bare deserialized body.
        """
        return RawAgentsUsersClient(self)

    @cast_models
    def find_by_identity(
        self,
        *,
        value: str,
        namespace: Optional[str] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> FindAgentsUserByIdentityResponseModel:
        """
        The end user an active identity belongs to in the caller's workspace, e.g. the `user_id` your conversation initiation data sent for them. Use the returned `user_id` with Erase User Memory or Export User Memory. Never creates a user or identity.

        Parameters
        ----------
        value : str
            Value of the identity.

        namespace : typing.Optional[str]
            Namespace of the identity, e.g. `external` for the `user_id` a conversation initiation webhook or API request gave, or `email`.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        FindAgentsUserByIdentityResponseModel
            Successful Response

        Examples
        --------
        from elevenlabs import ElevenLabs
        from elevenlabs.environment import ElevenLabsEnvironment

        client = ElevenLabs(
            environment=ElevenLabsEnvironment.PRODUCTION,
        )
        client.agents.agents_users.find_by_identity(
            namespace="external",
            value="jane@example.com",
        )
        """

        resolved_config = self._get_resolved_config(
            self._find_by_identity_config, request_options
        )

        request_body = build_request_model(
            FindAgentsUserByIdentityRequestModel,
            value=value,
            **dict[str, Any](
                {k: v for k, v in {"namespace": namespace}.items() if v is not SENTINEL}
            ),
        )
        Validator(FindAgentsUserByIdentityRequestModel).validate(
            request_body, "request_body"
        )
        serialized_request = (
            Serializer(
                f"{self._resolve_base_url(resolved_config) or ElevenLabsEnvironment.DEFAULT.url}/v1/convai/users/find-by-identity",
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
            FindAgentsUserByIdentityResponseModel,
            (
                None
                if response in (b"", "")
                else (
                    FindAgentsUserByIdentityResponseModel.model_validate(response)
                    if should_validate_response(resolved_config)
                    else construct_lenient(
                        FindAgentsUserByIdentityResponseModel, response
                    )
                )
            ),
        )


class RawAgentsUsersClient:
    """
    Raw-response client for AgentsUsersClient.

    Each method delegates to the matching :class:`AgentsUsersClient` method and wraps the result in
    an ``HttpResponse[T]`` so callers can read ``.data`` alongside ``.status_code`` and
    ``.headers``.
    """

    def __init__(self, client: AgentsUsersClient):
        self._client = client
        self._client_wrapper = client._client_wrapper

    def find_by_identity(
        self,
        *,
        value: str,
        namespace: Optional[str] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[FindAgentsUserByIdentityResponseModel]:
        data = AgentsUsersClient.find_by_identity(
            self._client,
            value=value,
            **dict[str, Any](
                {k: v for k, v in {"namespace": namespace}.items() if v is not SENTINEL}
            ),
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)


class AsyncAgentsUsersClient(AgentsUsersClient):
    """
    Async wrapper for AgentsUsersClient. Mirrors the sync client's endpoints (awaitable) and, for a
    resource with sub-resources, its lazy child accessors (returning the async child clients).
    """

    @property
    def with_raw_response(self) -> "AsyncRawAgentsUsersClient":  # type: ignore[override]
        """
        Returns an async raw-response client whose methods mirror this resource but return
        ``HttpResponse[T]`` (parsed body plus the raw status code and headers).
        """
        return AsyncRawAgentsUsersClient(self)

    def find_by_identity(  # type: ignore[override]
        self,
        *,
        value: str,
        namespace: Optional[str] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> Awaitable[FindAgentsUserByIdentityResponseModel]:
        """
        The end user an active identity belongs to in the caller's workspace, e.g. the `user_id` your conversation initiation data sent for them. Use the returned `user_id` with Erase User Memory or Export User Memory. Never creates a user or identity.

        Parameters
        ----------
        value : str
            Value of the identity.

        namespace : typing.Optional[str]
            Namespace of the identity, e.g. `external` for the `user_id` a conversation initiation webhook or API request gave, or `email`.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        FindAgentsUserByIdentityResponseModel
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
            await client.agents.agents_users.find_by_identity(
                namespace="external",
                value="jane@example.com",
            )


        asyncio.run(main())
        """
        return to_async(super().find_by_identity)(
            value=value,
            **dict[str, Any](
                {k: v for k, v in {"namespace": namespace}.items() if v is not SENTINEL}
            ),
            request_options=request_options,
        )


class AsyncRawAgentsUsersClient:
    """
    Async raw-response client for AsyncAgentsUsersClient.
    """

    def __init__(self, client: AsyncAgentsUsersClient):
        self._client = client
        self._client_wrapper = client._client_wrapper

    async def find_by_identity(
        self,
        *,
        value: str,
        namespace: Optional[str] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[FindAgentsUserByIdentityResponseModel]:
        data = await AsyncAgentsUsersClient.find_by_identity(
            self._client,
            value=value,
            **dict[str, Any](
                {k: v for k, v in {"namespace": namespace}.items() if v is not SENTINEL}
            ),
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)
