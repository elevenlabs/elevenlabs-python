from typing import Any, Optional, cast as _typing_cast, Union
from ...services.utils.validator import Validator
from ...services.utils.base_service import BaseService
from ...types.utils.sentinel import SENTINEL
from ...types.utils.cast_models import cast_models
from ...types.utils.base_model import construct_lenient
from ...types.utils.base_model import build_request_model
from ...types import (
    ClientSecretResponse,
    CreateClientSecretRequest,
    CreateRealtimeConversationGroupRequestModel,
    HttpValidationError,
    RealtimeConversationGroupResponseModel,
    RealtimeConversationGroupsResponseModel,
    SetConversationGroupRequestModel,
    UpdateRealtimeConversationGroupRequestModel,
)
from ...net.transport.serializer import Serializer
from ...net.transport.http_response import HttpResponse
from ...net.sdk_config import should_validate_response
from ...net.sdk_config import SdkConfig
from ...net.environment.environment import ElevenLabsEnvironment
from ...core.request_options import RequestOptions
from ...services.async_.utils.to_async import to_async
from typing import Awaitable


class RealtimeClient(BaseService):
    """
    Fern-style resource client for RealtimeClient.
    Exposes this resource's endpoints and, when the resource has sub-resources, lazy
    accessors to its child clients (`client.<parent>.<child>.method(...)`).
    Inherits authentication, base-url and request handling from BaseService.
    """

    def __init__(self, *args, **kwargs):
        """Initialize the resource client, its child clients and method-level configs."""
        super().__init__(*args, **kwargs)
        self._raw_client = self.with_raw_response
        self._list_conversation_groups_config: SdkConfig = {}
        self._create_conversation_group_config: SdkConfig = {}
        self._get_conversation_group_config: SdkConfig = {}
        self._update_conversation_group_config: SdkConfig = {}
        self._delete_conversation_group_config: SdkConfig = {}
        self._set_conversation_group_config: SdkConfig = {}
        self._clear_conversation_group_config: SdkConfig = {}
        self._create_client_secret_config: SdkConfig = {}

    def set_list_conversation_groups_config(self, config: SdkConfig):
        """
        Sets method-level configuration for list_conversation_groups.

        :param SdkConfig config: Configuration dictionary to override service-level defaults.
        :return: The service instance for method chaining.
        """
        self._list_conversation_groups_config = config
        return self

    def set_create_conversation_group_config(self, config: SdkConfig):
        """
        Sets method-level configuration for create_conversation_group.

        :param SdkConfig config: Configuration dictionary to override service-level defaults.
        :return: The service instance for method chaining.
        """
        self._create_conversation_group_config = config
        return self

    def set_get_conversation_group_config(self, config: SdkConfig):
        """
        Sets method-level configuration for get_conversation_group.

        :param SdkConfig config: Configuration dictionary to override service-level defaults.
        :return: The service instance for method chaining.
        """
        self._get_conversation_group_config = config
        return self

    def set_update_conversation_group_config(self, config: SdkConfig):
        """
        Sets method-level configuration for update_conversation_group.

        :param SdkConfig config: Configuration dictionary to override service-level defaults.
        :return: The service instance for method chaining.
        """
        self._update_conversation_group_config = config
        return self

    def set_delete_conversation_group_config(self, config: SdkConfig):
        """
        Sets method-level configuration for delete_conversation_group.

        :param SdkConfig config: Configuration dictionary to override service-level defaults.
        :return: The service instance for method chaining.
        """
        self._delete_conversation_group_config = config
        return self

    def set_set_conversation_group_config(self, config: SdkConfig):
        """
        Sets method-level configuration for set_conversation_group.

        :param SdkConfig config: Configuration dictionary to override service-level defaults.
        :return: The service instance for method chaining.
        """
        self._set_conversation_group_config = config
        return self

    def set_clear_conversation_group_config(self, config: SdkConfig):
        """
        Sets method-level configuration for clear_conversation_group.

        :param SdkConfig config: Configuration dictionary to override service-level defaults.
        :return: The service instance for method chaining.
        """
        self._clear_conversation_group_config = config
        return self

    def set_create_client_secret_config(self, config: SdkConfig):
        """
        Sets method-level configuration for create_client_secret.

        :param SdkConfig config: Configuration dictionary to override service-level defaults.
        :return: The service instance for method chaining.
        """
        self._create_client_secret_config = config
        return self

    @property
    def with_raw_response(self) -> "RawRealtimeClient":
        """
        Returns a raw-response client whose methods mirror this resource but return
        ``HttpResponse[T]`` (parsed body plus the raw status code and headers) instead of
        the bare deserialized body.
        """
        return RawRealtimeClient(self)

    @cast_models
    def list_conversation_groups(
        self,
        *,
        page_size: Union[int, None] = SENTINEL,
        search: Union[str, None] = SENTINEL,
        cursor: Union[str, None] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> RealtimeConversationGroupsResponseModel:
        """
        List the realtime conversation groups the current user can view.

        Parameters
        ----------
        page_size : typing.Optional[int]
            How many conversation groups to return. Can not exceed 100.

        search : typing.Optional[str]
            If specified, only conversation groups whose title or description contains this string (case-insensitive) are returned.

        cursor : typing.Optional[str]
            Used for fetching next page. Cursor is returned in the response.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        RealtimeConversationGroupsResponseModel
            Successful Response

        Examples
        --------
        from elevenlabs import ElevenLabs
        from elevenlabs.environment import ElevenLabsEnvironment

        client = ElevenLabs(
            environment=ElevenLabsEnvironment.PRODUCTION,
        )
        client.agents.realtime.list_conversation_groups(
            page_size=100,
            search="search",
            cursor="cursor",
        )
        """

        Validator(int).is_optional().is_nullable().validate(page_size, "page_size")
        Validator(str).is_optional().is_nullable().validate(search, "search")
        Validator(str).is_optional().is_nullable().validate(cursor, "cursor")

        resolved_config = self._get_resolved_config(
            self._list_conversation_groups_config, request_options
        )

        serialized_request = (
            Serializer(
                f"{self._resolve_base_url(resolved_config) or ElevenLabsEnvironment.DEFAULT.url}/v1/convai/realtime/conversation-groups",
                [],
                resolved_config,
            )
            .add_header("xi-api-key", self._global_headers.get("xi-api-key"))
            .add_query("page_size", page_size)
            .add_query("search", search)
            .add_query("cursor", cursor)
            .serialize()
            .set_method("GET")
        )

        response, status, _ = self.send_request(serialized_request)
        return _typing_cast(
            RealtimeConversationGroupsResponseModel,
            (
                None
                if response in (b"", "")
                else (
                    RealtimeConversationGroupsResponseModel.model_validate(response)
                    if should_validate_response(resolved_config)
                    else construct_lenient(
                        RealtimeConversationGroupsResponseModel, response
                    )
                )
            ),
        )

    @cast_models
    def create_conversation_group(
        self,
        *,
        title: str,
        description: Union[str, None] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> RealtimeConversationGroupResponseModel:
        """
        Create a realtime conversation group owned by the current user.

        Parameters
        ----------
        title : str
            Name of the conversation group. Names are unique per workspace, ignoring case and extra whitespace, and at most 64 characters.

        description : typing.Optional[str]
            Optional description of the conversation group.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        RealtimeConversationGroupResponseModel
            Successful Response

        Examples
        --------
        from elevenlabs import ElevenLabs
        from elevenlabs.environment import ElevenLabsEnvironment

        client = ElevenLabs(
            environment=ElevenLabsEnvironment.PRODUCTION,
        )
        client.agents.realtime.create_conversation_group(
            title="title",
        )
        """

        resolved_config = self._get_resolved_config(
            self._create_conversation_group_config, request_options
        )

        request_body = build_request_model(
            CreateRealtimeConversationGroupRequestModel,
            title=title,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {"description": description}.items()
                    if v is not SENTINEL
                }
            ),
        )
        Validator(CreateRealtimeConversationGroupRequestModel).validate(
            request_body, "request_body"
        )
        serialized_request = (
            Serializer(
                f"{self._resolve_base_url(resolved_config) or ElevenLabsEnvironment.DEFAULT.url}/v1/convai/realtime/conversation-groups",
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
            RealtimeConversationGroupResponseModel,
            (
                None
                if response in (b"", "")
                else (
                    RealtimeConversationGroupResponseModel.model_validate(response)
                    if should_validate_response(resolved_config)
                    else construct_lenient(
                        RealtimeConversationGroupResponseModel, response
                    )
                )
            ),
        )

    @cast_models
    def get_conversation_group(
        self,
        conversation_group_id: str,
        *,
        request_options: Optional[RequestOptions] = None,
    ) -> RealtimeConversationGroupResponseModel:
        """
        Get a realtime conversation group by id.

        Parameters
        ----------
        conversation_group_id : str
            The id of a realtime conversation group.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        RealtimeConversationGroupResponseModel
            Successful Response

        Examples
        --------
        from elevenlabs import ElevenLabs
        from elevenlabs.environment import ElevenLabsEnvironment

        client = ElevenLabs(
            environment=ElevenLabsEnvironment.PRODUCTION,
        )
        client.agents.realtime.get_conversation_group(
            conversation_group_id="conversation_group_id",
        )
        """

        Validator(str).validate(conversation_group_id, "conversation_group_id")

        resolved_config = self._get_resolved_config(
            self._get_conversation_group_config, request_options
        )

        serialized_request = (
            Serializer(
                f"{self._resolve_base_url(resolved_config) or ElevenLabsEnvironment.DEFAULT.url}/v1/convai/realtime/conversation-groups/{{conversation_group_id}}",
                [],
                resolved_config,
            )
            .add_header("xi-api-key", self._global_headers.get("xi-api-key"))
            .add_path("conversation_group_id", conversation_group_id)
            .serialize()
            .set_method("GET")
        )

        response, status, _ = self.send_request(serialized_request)
        return _typing_cast(
            RealtimeConversationGroupResponseModel,
            (
                None
                if response in (b"", "")
                else (
                    RealtimeConversationGroupResponseModel.model_validate(response)
                    if should_validate_response(resolved_config)
                    else construct_lenient(
                        RealtimeConversationGroupResponseModel, response
                    )
                )
            ),
        )

    @cast_models
    def update_conversation_group(
        self,
        conversation_group_id: str,
        *,
        title: Union[str, None] = SENTINEL,
        description: Union[str, None] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> RealtimeConversationGroupResponseModel:
        """
        Rename or re-describe a realtime conversation group.

        Parameters
        ----------
        conversation_group_id : str
            The id of a realtime conversation group.

        title : typing.Optional[str]
            Name of the conversation group. Names are unique per workspace, ignoring case and extra whitespace, and at most 64 characters.

        description : typing.Optional[str]
            New description of the conversation group.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        RealtimeConversationGroupResponseModel
            Successful Response

        Examples
        --------
        from elevenlabs import ElevenLabs
        from elevenlabs.environment import ElevenLabsEnvironment

        client = ElevenLabs(
            environment=ElevenLabsEnvironment.PRODUCTION,
        )
        client.agents.realtime.update_conversation_group(
            conversation_group_id="conversation_group_id",
        )
        """

        Validator(str).validate(conversation_group_id, "conversation_group_id")

        resolved_config = self._get_resolved_config(
            self._update_conversation_group_config, request_options
        )

        request_body = build_request_model(
            UpdateRealtimeConversationGroupRequestModel,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {"title": title, "description": description}.items()
                    if v is not SENTINEL
                }
            ),
        )
        Validator(UpdateRealtimeConversationGroupRequestModel).validate(
            request_body, "request_body"
        )
        serialized_request = (
            Serializer(
                f"{self._resolve_base_url(resolved_config) or ElevenLabsEnvironment.DEFAULT.url}/v1/convai/realtime/conversation-groups/{{conversation_group_id}}",
                [],
                resolved_config,
            )
            .add_header("xi-api-key", self._global_headers.get("xi-api-key"))
            .add_path("conversation_group_id", conversation_group_id)
            .serialize()
            .set_method("PATCH")
            .set_body(request_body)
        )

        response, status, _ = self.send_request(serialized_request)
        return _typing_cast(
            RealtimeConversationGroupResponseModel,
            (
                None
                if response in (b"", "")
                else (
                    RealtimeConversationGroupResponseModel.model_validate(response)
                    if should_validate_response(resolved_config)
                    else construct_lenient(
                        RealtimeConversationGroupResponseModel, response
                    )
                )
            ),
        )

    @cast_models
    def delete_conversation_group(
        self,
        conversation_group_id: str,
        *,
        request_options: Optional[RequestOptions] = None,
    ) -> Any:
        """
        Delete a realtime conversation group. Every conversation in it becomes ungrouped, so access granted through the group is revoked.

        Parameters
        ----------
        conversation_group_id : str
            The id of a realtime conversation group.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Any
            Successful Response

        Examples
        --------
        from elevenlabs import ElevenLabs
        from elevenlabs.environment import ElevenLabsEnvironment

        client = ElevenLabs(
            environment=ElevenLabsEnvironment.PRODUCTION,
        )
        client.agents.realtime.delete_conversation_group(
            conversation_group_id="conversation_group_id",
        )
        """

        Validator(str).validate(conversation_group_id, "conversation_group_id")

        resolved_config = self._get_resolved_config(
            self._delete_conversation_group_config, request_options
        )

        serialized_request = (
            Serializer(
                f"{self._resolve_base_url(resolved_config) or ElevenLabsEnvironment.DEFAULT.url}/v1/convai/realtime/conversation-groups/{{conversation_group_id}}",
                [],
                resolved_config,
            )
            .add_header("xi-api-key", self._global_headers.get("xi-api-key"))
            .add_path("conversation_group_id", conversation_group_id)
            .serialize()
            .set_method("DELETE")
        )

        response, status, _ = self.send_request(serialized_request)
        return _typing_cast(Any, response)

    @cast_models
    def set_conversation_group(
        self,
        conversation_id: str,
        *,
        conversation_group_id: str,
        request_options: Optional[RequestOptions] = None,
    ) -> Any:
        """
        Place a realtime conversation in a conversation group, moving it out of its current group if it has one.

        Parameters
        ----------
        conversation_id : str
            The id of a realtime conversation.

        conversation_group_id : str
            The conversation group to place the conversation in. A conversation belongs to at most one group, so this moves it out of any current group.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Any
            Successful Response

        Examples
        --------
        from elevenlabs import ElevenLabs
        from elevenlabs.environment import ElevenLabsEnvironment

        client = ElevenLabs(
            environment=ElevenLabsEnvironment.PRODUCTION,
        )
        client.agents.realtime.set_conversation_group(
            conversation_id="conversation_id",
            conversation_group_id="conversation_group_id",
        )
        """

        Validator(str).validate(conversation_id, "conversation_id")

        resolved_config = self._get_resolved_config(
            self._set_conversation_group_config, request_options
        )

        request_body = build_request_model(
            SetConversationGroupRequestModel,
            conversation_group_id=conversation_group_id,
        )
        Validator(SetConversationGroupRequestModel).validate(
            request_body, "request_body"
        )
        serialized_request = (
            Serializer(
                f"{self._resolve_base_url(resolved_config) or ElevenLabsEnvironment.DEFAULT.url}/v1/convai/realtime/conversations/{{conversation_id}}/conversation-group",
                [],
                resolved_config,
            )
            .add_header("xi-api-key", self._global_headers.get("xi-api-key"))
            .add_path("conversation_id", conversation_id)
            .serialize()
            .set_method("PUT")
            .set_body(request_body)
        )

        response, status, _ = self.send_request(serialized_request)
        return _typing_cast(Any, response)

    @cast_models
    def clear_conversation_group(
        self, conversation_id: str, *, request_options: Optional[RequestOptions] = None
    ) -> Any:
        """
        Remove a realtime conversation from its conversation group.

        Parameters
        ----------
        conversation_id : str
            The id of a realtime conversation.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Any
            Successful Response

        Examples
        --------
        from elevenlabs import ElevenLabs
        from elevenlabs.environment import ElevenLabsEnvironment

        client = ElevenLabs(
            environment=ElevenLabsEnvironment.PRODUCTION,
        )
        client.agents.realtime.clear_conversation_group(
            conversation_id="conversation_id",
        )
        """

        Validator(str).validate(conversation_id, "conversation_id")

        resolved_config = self._get_resolved_config(
            self._clear_conversation_group_config, request_options
        )

        serialized_request = (
            Serializer(
                f"{self._resolve_base_url(resolved_config) or ElevenLabsEnvironment.DEFAULT.url}/v1/convai/realtime/conversations/{{conversation_id}}/conversation-group",
                [],
                resolved_config,
            )
            .add_header("xi-api-key", self._global_headers.get("xi-api-key"))
            .add_path("conversation_id", conversation_id)
            .serialize()
            .set_method("DELETE")
        )

        response, status, _ = self.send_request(serialized_request)
        return _typing_cast(Any, response)

    @cast_models
    def create_client_secret(
        self,
        *,
        request: CreateClientSecretRequest = None,
        request_options: Optional[RequestOptions] = None,
    ) -> ClientSecretResponse:
        """
        Create an ephemeral client secret for authenticating browser-based Realtime API sessions.

        Parameters
        ----------
        request : typing.Optional[CreateClientSecretRequest]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ClientSecretResponse
            Successful Response

        Examples
        --------
        from elevenlabs import ElevenLabs
        from elevenlabs.environment import ElevenLabsEnvironment
        from elevenlabs.types import CreateClientSecretRequest

        client = ElevenLabs(
            environment=ElevenLabsEnvironment.PRODUCTION,
        )
        client.agents.realtime.create_client_secret(
            request=CreateClientSecretRequest(
                session={
                    "audio": {
                        "output": {
                            "voice": "default"
                        }
                    }
                }
            ),
        )
        """

        resolved_config = self._get_resolved_config(
            self._create_client_secret_config, request_options
        )

        request_body = request
        Validator(CreateClientSecretRequest).is_optional().is_nullable().validate(
            request_body, "request_body"
        )
        serialized_request = (
            Serializer(
                f"{self._resolve_base_url(resolved_config) or ElevenLabsEnvironment.DEFAULT.url}/v1/convai/realtime/client_secrets",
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
            ClientSecretResponse,
            (
                None
                if response in (b"", "")
                else (
                    ClientSecretResponse.model_validate(response)
                    if should_validate_response(resolved_config)
                    else construct_lenient(ClientSecretResponse, response)
                )
            ),
        )


class RawRealtimeClient:
    """
    Raw-response client for RealtimeClient.

    Each method delegates to the matching :class:`RealtimeClient` method and wraps the result in
    an ``HttpResponse[T]`` so callers can read ``.data`` alongside ``.status_code`` and
    ``.headers``.
    """

    def __init__(self, client: RealtimeClient):
        self._client = client
        self._client_wrapper = client._client_wrapper

    def list_conversation_groups(
        self,
        *,
        page_size: Union[int, None] = SENTINEL,
        search: Union[str, None] = SENTINEL,
        cursor: Union[str, None] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[RealtimeConversationGroupsResponseModel]:
        data = RealtimeClient.list_conversation_groups(
            self._client,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "page_size": page_size,
                        "search": search,
                        "cursor": cursor,
                    }.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)

    def create_conversation_group(
        self,
        *,
        title: str,
        description: Union[str, None] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[RealtimeConversationGroupResponseModel]:
        data = RealtimeClient.create_conversation_group(
            self._client,
            title=title,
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

    def get_conversation_group(
        self,
        conversation_group_id: str,
        *,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[RealtimeConversationGroupResponseModel]:
        data = RealtimeClient.get_conversation_group(
            self._client, conversation_group_id, request_options=request_options
        )
        return HttpResponse(data=data, response=self._client._last_response)

    def update_conversation_group(
        self,
        conversation_group_id: str,
        *,
        title: Union[str, None] = SENTINEL,
        description: Union[str, None] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[RealtimeConversationGroupResponseModel]:
        data = RealtimeClient.update_conversation_group(
            self._client,
            conversation_group_id,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {"title": title, "description": description}.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)

    def delete_conversation_group(
        self,
        conversation_group_id: str,
        *,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[Any]:
        data = RealtimeClient.delete_conversation_group(
            self._client, conversation_group_id, request_options=request_options
        )
        return HttpResponse(data=data, response=self._client._last_response)

    def set_conversation_group(
        self,
        conversation_id: str,
        *,
        conversation_group_id: str,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[Any]:
        data = RealtimeClient.set_conversation_group(
            self._client,
            conversation_id,
            conversation_group_id=conversation_group_id,
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)

    def clear_conversation_group(
        self, conversation_id: str, *, request_options: Optional[RequestOptions] = None
    ) -> HttpResponse[Any]:
        data = RealtimeClient.clear_conversation_group(
            self._client, conversation_id, request_options=request_options
        )
        return HttpResponse(data=data, response=self._client._last_response)

    def create_client_secret(
        self,
        *,
        request: CreateClientSecretRequest = None,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[ClientSecretResponse]:
        data = RealtimeClient.create_client_secret(
            self._client, request=request, request_options=request_options
        )
        return HttpResponse(data=data, response=self._client._last_response)


class AsyncRealtimeClient(RealtimeClient):
    """
    Async wrapper for RealtimeClient. Mirrors the sync client's endpoints (awaitable) and, for a
    resource with sub-resources, its lazy child accessors (returning the async child clients).
    """

    @property
    def with_raw_response(self) -> "AsyncRawRealtimeClient":  # type: ignore[override]
        """
        Returns an async raw-response client whose methods mirror this resource but return
        ``HttpResponse[T]`` (parsed body plus the raw status code and headers).
        """
        return AsyncRawRealtimeClient(self)

    def list_conversation_groups(  # type: ignore[override]
        self,
        *,
        page_size: Union[int, None] = SENTINEL,
        search: Union[str, None] = SENTINEL,
        cursor: Union[str, None] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> Awaitable[RealtimeConversationGroupsResponseModel]:
        """
        List the realtime conversation groups the current user can view.

        Parameters
        ----------
        page_size : typing.Optional[int]
            How many conversation groups to return. Can not exceed 100.

        search : typing.Optional[str]
            If specified, only conversation groups whose title or description contains this string (case-insensitive) are returned.

        cursor : typing.Optional[str]
            Used for fetching next page. Cursor is returned in the response.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        RealtimeConversationGroupsResponseModel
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
            await client.agents.realtime.list_conversation_groups(
                page_size=100,
                search="search",
                cursor="cursor",
            )


        asyncio.run(main())
        """
        return to_async(super().list_conversation_groups)(
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "page_size": page_size,
                        "search": search,
                        "cursor": cursor,
                    }.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )

    def create_conversation_group(  # type: ignore[override]
        self,
        *,
        title: str,
        description: Union[str, None] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> Awaitable[RealtimeConversationGroupResponseModel]:
        """
        Create a realtime conversation group owned by the current user.

        Parameters
        ----------
        title : str
            Name of the conversation group. Names are unique per workspace, ignoring case and extra whitespace, and at most 64 characters.

        description : typing.Optional[str]
            Optional description of the conversation group.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        RealtimeConversationGroupResponseModel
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
            await client.agents.realtime.create_conversation_group(
                title="title",
            )


        asyncio.run(main())
        """
        return to_async(super().create_conversation_group)(
            title=title,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {"description": description}.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )

    def get_conversation_group(  # type: ignore[override]
        self,
        conversation_group_id: str,
        *,
        request_options: Optional[RequestOptions] = None,
    ) -> Awaitable[RealtimeConversationGroupResponseModel]:
        """
        Get a realtime conversation group by id.

        Parameters
        ----------
        conversation_group_id : str
            The id of a realtime conversation group.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        RealtimeConversationGroupResponseModel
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
            await client.agents.realtime.get_conversation_group(
                conversation_group_id="conversation_group_id",
            )


        asyncio.run(main())
        """
        return to_async(super().get_conversation_group)(
            conversation_group_id, request_options=request_options
        )

    def update_conversation_group(  # type: ignore[override]
        self,
        conversation_group_id: str,
        *,
        title: Union[str, None] = SENTINEL,
        description: Union[str, None] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> Awaitable[RealtimeConversationGroupResponseModel]:
        """
        Rename or re-describe a realtime conversation group.

        Parameters
        ----------
        conversation_group_id : str
            The id of a realtime conversation group.

        title : typing.Optional[str]
            Name of the conversation group. Names are unique per workspace, ignoring case and extra whitespace, and at most 64 characters.

        description : typing.Optional[str]
            New description of the conversation group.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        RealtimeConversationGroupResponseModel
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
            await client.agents.realtime.update_conversation_group(
                conversation_group_id="conversation_group_id",
            )


        asyncio.run(main())
        """
        return to_async(super().update_conversation_group)(
            conversation_group_id,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {"title": title, "description": description}.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )

    def delete_conversation_group(  # type: ignore[override]
        self,
        conversation_group_id: str,
        *,
        request_options: Optional[RequestOptions] = None,
    ) -> Awaitable[Any]:
        """
        Delete a realtime conversation group. Every conversation in it becomes ungrouped, so access granted through the group is revoked.

        Parameters
        ----------
        conversation_group_id : str
            The id of a realtime conversation group.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Any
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
            await client.agents.realtime.delete_conversation_group(
                conversation_group_id="conversation_group_id",
            )


        asyncio.run(main())
        """
        return to_async(super().delete_conversation_group)(
            conversation_group_id, request_options=request_options
        )

    def set_conversation_group(  # type: ignore[override]
        self,
        conversation_id: str,
        *,
        conversation_group_id: str,
        request_options: Optional[RequestOptions] = None,
    ) -> Awaitable[Any]:
        """
        Place a realtime conversation in a conversation group, moving it out of its current group if it has one.

        Parameters
        ----------
        conversation_id : str
            The id of a realtime conversation.

        conversation_group_id : str
            The conversation group to place the conversation in. A conversation belongs to at most one group, so this moves it out of any current group.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Any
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
            await client.agents.realtime.set_conversation_group(
                conversation_id="conversation_id",
                conversation_group_id="conversation_group_id",
            )


        asyncio.run(main())
        """
        return to_async(super().set_conversation_group)(
            conversation_id,
            conversation_group_id=conversation_group_id,
            request_options=request_options,
        )

    def clear_conversation_group(  # type: ignore[override]
        self, conversation_id: str, *, request_options: Optional[RequestOptions] = None
    ) -> Awaitable[Any]:
        """
        Remove a realtime conversation from its conversation group.

        Parameters
        ----------
        conversation_id : str
            The id of a realtime conversation.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Any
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
            await client.agents.realtime.clear_conversation_group(
                conversation_id="conversation_id",
            )


        asyncio.run(main())
        """
        return to_async(super().clear_conversation_group)(
            conversation_id, request_options=request_options
        )

    def create_client_secret(  # type: ignore[override]
        self,
        *,
        request: CreateClientSecretRequest = None,
        request_options: Optional[RequestOptions] = None,
    ) -> Awaitable[ClientSecretResponse]:
        """
        Create an ephemeral client secret for authenticating browser-based Realtime API sessions.

        Parameters
        ----------
        request : typing.Optional[CreateClientSecretRequest]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ClientSecretResponse
            Successful Response

        Examples
        --------
        import asyncio

        from elevenlabs import AsyncElevenLabs
        from elevenlabs.environment import ElevenLabsEnvironment
        from elevenlabs.types import CreateClientSecretRequest

        client = AsyncElevenLabs(
            environment=ElevenLabsEnvironment.PRODUCTION,
        )


        async def main() -> None:
            await client.agents.realtime.create_client_secret(
                request=CreateClientSecretRequest(
                    session={
                        "audio": {
                            "output": {
                                "voice": "default"
                            }
                        }
                    }
                ),
            )


        asyncio.run(main())
        """
        return to_async(super().create_client_secret)(
            request=request, request_options=request_options
        )


class AsyncRawRealtimeClient:
    """
    Async raw-response client for AsyncRealtimeClient.
    """

    def __init__(self, client: AsyncRealtimeClient):
        self._client = client
        self._client_wrapper = client._client_wrapper

    async def list_conversation_groups(
        self,
        *,
        page_size: Union[int, None] = SENTINEL,
        search: Union[str, None] = SENTINEL,
        cursor: Union[str, None] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[RealtimeConversationGroupsResponseModel]:
        data = await AsyncRealtimeClient.list_conversation_groups(
            self._client,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "page_size": page_size,
                        "search": search,
                        "cursor": cursor,
                    }.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)

    async def create_conversation_group(
        self,
        *,
        title: str,
        description: Union[str, None] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[RealtimeConversationGroupResponseModel]:
        data = await AsyncRealtimeClient.create_conversation_group(
            self._client,
            title=title,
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

    async def get_conversation_group(
        self,
        conversation_group_id: str,
        *,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[RealtimeConversationGroupResponseModel]:
        data = await AsyncRealtimeClient.get_conversation_group(
            self._client, conversation_group_id, request_options=request_options
        )
        return HttpResponse(data=data, response=self._client._last_response)

    async def update_conversation_group(
        self,
        conversation_group_id: str,
        *,
        title: Union[str, None] = SENTINEL,
        description: Union[str, None] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[RealtimeConversationGroupResponseModel]:
        data = await AsyncRealtimeClient.update_conversation_group(
            self._client,
            conversation_group_id,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {"title": title, "description": description}.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)

    async def delete_conversation_group(
        self,
        conversation_group_id: str,
        *,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[Any]:
        data = await AsyncRealtimeClient.delete_conversation_group(
            self._client, conversation_group_id, request_options=request_options
        )
        return HttpResponse(data=data, response=self._client._last_response)

    async def set_conversation_group(
        self,
        conversation_id: str,
        *,
        conversation_group_id: str,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[Any]:
        data = await AsyncRealtimeClient.set_conversation_group(
            self._client,
            conversation_id,
            conversation_group_id=conversation_group_id,
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)

    async def clear_conversation_group(
        self, conversation_id: str, *, request_options: Optional[RequestOptions] = None
    ) -> HttpResponse[Any]:
        data = await AsyncRealtimeClient.clear_conversation_group(
            self._client, conversation_id, request_options=request_options
        )
        return HttpResponse(data=data, response=self._client._last_response)

    async def create_client_secret(
        self,
        *,
        request: CreateClientSecretRequest = None,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[ClientSecretResponse]:
        data = await AsyncRealtimeClient.create_client_secret(
            self._client, request=request, request_options=request_options
        )
        return HttpResponse(data=data, response=self._client._last_response)
