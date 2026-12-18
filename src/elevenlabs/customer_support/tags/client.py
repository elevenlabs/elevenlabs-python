from typing import Any, Optional, cast as _typing_cast, List, Union
from ...services.utils.validator import Validator
from ...services.utils.base_service import BaseService
from ...types.utils.sentinel import SENTINEL
from ...types.utils.cast_models import cast_models
from ...types.utils.base_model import construct_lenient
from ...types.utils.base_model import build_request_model
from ...types import (
    CreateTicketTagRequest,
    HttpValidationError,
    PaginatedResultTicketTagResponse,
    TicketTagResponse,
    UpdateTicketTagRequest,
)
from ...net.transport.serializer import Serializer
from ...net.transport.http_response import HttpResponse
from ...net.sdk_config import should_validate_response
from ...net.sdk_config import SdkConfig
from ...net.environment.environment import ElevenLabsEnvironment
from ...core.request_options import RequestOptions
from ...services.async_.utils.to_async import to_async
from typing import Awaitable


class TagsClient(BaseService):
    """
    Fern-style resource client for TagsClient.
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

    @property
    def with_raw_response(self) -> "RawTagsClient":
        """
        Returns a raw-response client whose methods mirror this resource but return
        ``HttpResponse[T]`` (parsed body plus the raw status code and headers) instead of
        the bare deserialized body.
        """
        return RawTagsClient(self)

    @cast_models
    def list(
        self,
        *,
        ids: Union[List[str], None] = SENTINEL,
        include_archived: Union[bool, None] = SENTINEL,
        page_size: Union[int, None] = SENTINEL,
        cursor: Union[str, None] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> PaginatedResultTicketTagResponse:
        """
        List active ticket tags for the workspace, newest first. Requires support read permission.

        Parameters
        ----------
        ids : typing.Optional[typing.Sequence[str]]
            Only return ticket tags with these IDs.

        include_archived : typing.Optional[bool]
            Whether to include archived ticket tags.

        page_size : typing.Optional[int]
            Number of ticket tags to return.

        cursor : typing.Optional[str]
            Used for fetching next page. Cursor is returned in the response.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PaginatedResultTicketTagResponse
            Successful Response

        Examples
        --------
        from elevenlabs import ElevenLabs
        from elevenlabs.environment import ElevenLabsEnvironment

        client = ElevenLabs(
            environment=ElevenLabsEnvironment.PRODUCTION,
        )
        client.customer_support.tags.list(
            ids=[
                "ids"
            ],
            include_archived=False,
            page_size=100,
            cursor="cursor",
        )
        """

        Validator(str).is_array().is_optional().is_nullable().validate(ids, "ids")
        Validator(bool).is_optional().is_nullable().validate(
            include_archived, "include_archived"
        )
        Validator(int).is_optional().is_nullable().validate(page_size, "page_size")
        Validator(str).is_optional().is_nullable().validate(cursor, "cursor")

        resolved_config = self._get_resolved_config(self._list_config, request_options)

        serialized_request = (
            Serializer(
                f"{self._resolve_base_url(resolved_config) or ElevenLabsEnvironment.DEFAULT.url}/v1/support/tags",
                [],
                resolved_config,
            )
            .add_header("xi-api-key", self._global_headers.get("xi-api-key"))
            .add_query("ids", ids)
            .add_query("include_archived", include_archived)
            .add_query("page_size", page_size)
            .add_query("cursor", cursor)
            .serialize()
            .set_method("GET")
        )

        response, status, _ = self.send_request(serialized_request)
        return _typing_cast(
            PaginatedResultTicketTagResponse,
            (
                None
                if response in (b"", "")
                else (
                    PaginatedResultTicketTagResponse.model_validate(response)
                    if should_validate_response(resolved_config)
                    else construct_lenient(PaginatedResultTicketTagResponse, response)
                )
            ),
        )

    @cast_models
    def create(
        self, *, name: str, request_options: Optional[RequestOptions] = None
    ) -> TicketTagResponse:
        """
        Create a ticket tag for the workspace. Requires support write permission.

        Parameters
        ----------
        name : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        TicketTagResponse
            Successful Response

        Examples
        --------
        from elevenlabs import ElevenLabs
        from elevenlabs.environment import ElevenLabsEnvironment

        client = ElevenLabs(
            environment=ElevenLabsEnvironment.PRODUCTION,
        )
        client.customer_support.tags.create(
            name="name",
        )
        """

        resolved_config = self._get_resolved_config(
            self._create_config, request_options
        )

        request_body = build_request_model(CreateTicketTagRequest, name=name)
        Validator(CreateTicketTagRequest).validate(request_body, "request_body")
        serialized_request = (
            Serializer(
                f"{self._resolve_base_url(resolved_config) or ElevenLabsEnvironment.DEFAULT.url}/v1/support/tags",
                [],
                resolved_config,
            )
            .add_header("xi-api-key", self._global_headers.get("xi-api-key"))
            .serialize()
            .set_method("POST")
            .set_body(request_body)
        )

        response, status, content = self.send_request(serialized_request)
        return _typing_cast(
            TicketTagResponse,
            (
                None
                if response in (b"", "")
                else (
                    TicketTagResponse.model_validate(response)
                    if should_validate_response(resolved_config)
                    else construct_lenient(TicketTagResponse, response)
                )
            ),
        )

    @cast_models
    def update(
        self,
        tag_id: str,
        *,
        name: Union[str, None] = SENTINEL,
        archived: Union[bool, None] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> TicketTagResponse:
        """
        Update a ticket tag. Requires support write permission.

        Parameters
        ----------
        tag_id : str

        name : typing.Optional[str]

        archived : typing.Optional[bool]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        TicketTagResponse
            Successful Response

        Examples
        --------
        from elevenlabs import ElevenLabs
        from elevenlabs.environment import ElevenLabsEnvironment

        client = ElevenLabs(
            environment=ElevenLabsEnvironment.PRODUCTION,
        )
        client.customer_support.tags.update(
            tag_id="tag_id",
        )
        """

        Validator(str).validate(tag_id, "tag_id")

        resolved_config = self._get_resolved_config(
            self._update_config, request_options
        )

        request_body = build_request_model(
            UpdateTicketTagRequest,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {"name": name, "archived": archived}.items()
                    if v is not SENTINEL
                }
            ),
        )
        Validator(UpdateTicketTagRequest).validate(request_body, "request_body")
        serialized_request = (
            Serializer(
                f"{self._resolve_base_url(resolved_config) or ElevenLabsEnvironment.DEFAULT.url}/v1/support/tags/{{tag_id}}",
                [],
                resolved_config,
            )
            .add_header("xi-api-key", self._global_headers.get("xi-api-key"))
            .add_path("tag_id", tag_id)
            .serialize()
            .set_method("PATCH")
            .set_body(request_body)
        )

        response, status, content = self.send_request(serialized_request)
        return _typing_cast(
            TicketTagResponse,
            (
                None
                if response in (b"", "")
                else (
                    TicketTagResponse.model_validate(response)
                    if should_validate_response(resolved_config)
                    else construct_lenient(TicketTagResponse, response)
                )
            ),
        )


class RawTagsClient:
    """
    Raw-response client for TagsClient.

    Each method delegates to the matching :class:`TagsClient` method and wraps the result in
    an ``HttpResponse[T]`` so callers can read ``.data`` alongside ``.status_code`` and
    ``.headers``.
    """

    def __init__(self, client: TagsClient):
        self._client = client
        self._client_wrapper = client._client_wrapper

    def list(
        self,
        *,
        ids: Union[List[str], None] = SENTINEL,
        include_archived: Union[bool, None] = SENTINEL,
        page_size: Union[int, None] = SENTINEL,
        cursor: Union[str, None] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[PaginatedResultTicketTagResponse]:
        data = TagsClient.list(
            self._client,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "ids": ids,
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
        self, *, name: str, request_options: Optional[RequestOptions] = None
    ) -> HttpResponse[TicketTagResponse]:
        data = TagsClient.create(
            self._client, name=name, request_options=request_options
        )
        return HttpResponse(data=data, response=self._client._last_response)

    def update(
        self,
        tag_id: str,
        *,
        name: Union[str, None] = SENTINEL,
        archived: Union[bool, None] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[TicketTagResponse]:
        data = TagsClient.update(
            self._client,
            tag_id,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {"name": name, "archived": archived}.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)


class AsyncTagsClient(TagsClient):
    """
    Async wrapper for TagsClient. Mirrors the sync client's endpoints (awaitable) and, for a
    resource with sub-resources, its lazy child accessors (returning the async child clients).
    """

    @property
    def with_raw_response(self) -> "AsyncRawTagsClient":  # type: ignore[override]
        """
        Returns an async raw-response client whose methods mirror this resource but return
        ``HttpResponse[T]`` (parsed body plus the raw status code and headers).
        """
        return AsyncRawTagsClient(self)

    def list(  # type: ignore[override]
        self,
        *,
        ids: Union[List[str], None] = SENTINEL,
        include_archived: Union[bool, None] = SENTINEL,
        page_size: Union[int, None] = SENTINEL,
        cursor: Union[str, None] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> Awaitable[PaginatedResultTicketTagResponse]:
        """
        List active ticket tags for the workspace, newest first. Requires support read permission.

        Parameters
        ----------
        ids : typing.Optional[typing.Sequence[str]]
            Only return ticket tags with these IDs.

        include_archived : typing.Optional[bool]
            Whether to include archived ticket tags.

        page_size : typing.Optional[int]
            Number of ticket tags to return.

        cursor : typing.Optional[str]
            Used for fetching next page. Cursor is returned in the response.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PaginatedResultTicketTagResponse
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
            await client.customer_support.tags.list(
                ids=[
                    "ids"
                ],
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
                        "ids": ids,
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
        self, *, name: str, request_options: Optional[RequestOptions] = None
    ) -> Awaitable[TicketTagResponse]:
        """
        Create a ticket tag for the workspace. Requires support write permission.

        Parameters
        ----------
        name : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        TicketTagResponse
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
            await client.customer_support.tags.create(
                name="name",
            )


        asyncio.run(main())
        """
        return to_async(super().create)(name=name, request_options=request_options)

    def update(  # type: ignore[override]
        self,
        tag_id: str,
        *,
        name: Union[str, None] = SENTINEL,
        archived: Union[bool, None] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> Awaitable[TicketTagResponse]:
        """
        Update a ticket tag. Requires support write permission.

        Parameters
        ----------
        tag_id : str

        name : typing.Optional[str]

        archived : typing.Optional[bool]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        TicketTagResponse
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
            await client.customer_support.tags.update(
                tag_id="tag_id",
            )


        asyncio.run(main())
        """
        return to_async(super().update)(
            tag_id,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {"name": name, "archived": archived}.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )


class AsyncRawTagsClient:
    """
    Async raw-response client for AsyncTagsClient.
    """

    def __init__(self, client: AsyncTagsClient):
        self._client = client
        self._client_wrapper = client._client_wrapper

    async def list(
        self,
        *,
        ids: Union[List[str], None] = SENTINEL,
        include_archived: Union[bool, None] = SENTINEL,
        page_size: Union[int, None] = SENTINEL,
        cursor: Union[str, None] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[PaginatedResultTicketTagResponse]:
        data = await AsyncTagsClient.list(
            self._client,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "ids": ids,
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
        self, *, name: str, request_options: Optional[RequestOptions] = None
    ) -> HttpResponse[TicketTagResponse]:
        data = await AsyncTagsClient.create(
            self._client, name=name, request_options=request_options
        )
        return HttpResponse(data=data, response=self._client._last_response)

    async def update(
        self,
        tag_id: str,
        *,
        name: Union[str, None] = SENTINEL,
        archived: Union[bool, None] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[TicketTagResponse]:
        data = await AsyncTagsClient.update(
            self._client,
            tag_id,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {"name": name, "archived": archived}.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)
