from typing import Any, Optional, cast as _typing_cast, Union
from ....services.utils.validator import Validator
from ....services.utils.base_service import BaseService
from ....types.utils.sentinel import SENTINEL
from ....types.utils.cast_models import cast_models
from ....types.utils.base_model import construct_lenient
from ....types import HttpValidationError, ReceptionConversationsPage
from ....net.transport.serializer import Serializer
from ....net.transport.http_response import HttpResponse
from ....net.sdk_config import should_validate_response
from ....net.sdk_config import SdkConfig
from ....net.environment.environment import ElevenLabsEnvironment
from ....core.request_options import RequestOptions
from ....services.async_.utils.to_async import to_async
from typing import Awaitable


class ConversationsClient(BaseService):
    """
    Fern-style resource client for ConversationsClient.
    Exposes this resource's endpoints and, when the resource has sub-resources, lazy
    accessors to its child clients (`client.<parent>.<child>.method(...)`).
    Inherits authentication, base-url and request handling from BaseService.
    """

    def __init__(self, *args, **kwargs):
        """Initialize the resource client, its child clients and method-level configs."""
        super().__init__(*args, **kwargs)
        self._raw_client = self.with_raw_response
        self._list_config: SdkConfig = {}

    def set_list_config(self, config: SdkConfig):
        """
        Sets method-level configuration for list.

        :param SdkConfig config: Configuration dictionary to override service-level defaults.
        :return: The service instance for method chaining.
        """
        self._list_config = config
        return self

    @property
    def with_raw_response(self) -> "RawConversationsClient":
        """
        Returns a raw-response client whose methods mirror this resource but return
        ``HttpResponse[T]`` (parsed body plus the raw status code and headers) instead of
        the bare deserialized body.
        """
        return RawConversationsClient(self)

    @cast_models
    def list(
        self,
        agent_id: str,
        *,
        xi_workspace_id: str,
        cursor: Union[str, None] = SENTINEL,
        page_size: Union[int, None] = SENTINEL,
        call_start_after_unix: Union[int, None] = SENTINEL,
        call_start_before_unix: Union[int, None] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> ReceptionConversationsPage:
        """
        Page through one receptionist's conversations, newest first.

        Parameters
        ----------
        agent_id : str
            ID of the receptionist. List them with `GET /v1/reception/customer-facing-agents`.

        xi_workspace_id : str
            The customer workspace a reseller's API key acts on.

        cursor : typing.Optional[str]
            Pagination cursor from previous response

        page_size : typing.Optional[int]
            Number of conversations per page

        call_start_after_unix : typing.Optional[int]
            Only conversations that started after this Unix time

        call_start_before_unix : typing.Optional[int]
            Only conversations that started before this Unix time

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ReceptionConversationsPage
            Successful Response

        Examples
        --------
        from elevenlabs import ElevenLabs
        from elevenlabs.environment import ElevenLabsEnvironment

        client = ElevenLabs(
            environment=ElevenLabsEnvironment.PRODUCTION,
        )
        client.reception.receptionists.conversations.list(
            agent_id="agent_4801jx8k3m5n7p9q2r4s6t8v0w2y",
            xi_workspace_id="xi-workspace-id",
            cursor="cursor",
            page_size=30,
            call_start_after_unix=6,
            call_start_before_unix=3,
        )
        """

        Validator(str).validate(agent_id, "agent_id")
        Validator(str).validate(xi_workspace_id, "xi_workspace_id")
        Validator(str).is_optional().is_nullable().validate(cursor, "cursor")
        Validator(int).is_optional().is_nullable().validate(page_size, "page_size")
        Validator(int).is_optional().is_nullable().validate(
            call_start_after_unix, "call_start_after_unix"
        )
        Validator(int).is_optional().is_nullable().validate(
            call_start_before_unix, "call_start_before_unix"
        )

        resolved_config = self._get_resolved_config(self._list_config, request_options)

        serialized_request = (
            Serializer(
                f"{self._resolve_base_url(resolved_config) or ElevenLabsEnvironment.DEFAULT.url}/v1/reception/customer-facing-agents/{{agent_id}}/conversations",
                [],
                resolved_config,
            )
            .add_header("xi-api-key", self._global_headers.get("xi-api-key"))
            .add_header("xi-workspace-id", xi_workspace_id)
            .add_path("agent_id", agent_id)
            .add_query("cursor", cursor)
            .add_query("page_size", page_size)
            .add_query("call_start_after_unix", call_start_after_unix)
            .add_query("call_start_before_unix", call_start_before_unix)
            .serialize()
            .set_method("GET")
        )

        response, status, _ = self.send_request(serialized_request)
        return _typing_cast(
            ReceptionConversationsPage,
            (
                None
                if response in (b"", "")
                else (
                    ReceptionConversationsPage.model_validate(response)
                    if should_validate_response(resolved_config)
                    else construct_lenient(ReceptionConversationsPage, response)
                )
            ),
        )


class RawConversationsClient:
    """
    Raw-response client for ConversationsClient.

    Each method delegates to the matching :class:`ConversationsClient` method and wraps the result in
    an ``HttpResponse[T]`` so callers can read ``.data`` alongside ``.status_code`` and
    ``.headers``.
    """

    def __init__(self, client: ConversationsClient):
        self._client = client
        self._client_wrapper = client._client_wrapper

    def list(
        self,
        agent_id: str,
        *,
        xi_workspace_id: str,
        cursor: Union[str, None] = SENTINEL,
        page_size: Union[int, None] = SENTINEL,
        call_start_after_unix: Union[int, None] = SENTINEL,
        call_start_before_unix: Union[int, None] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[ReceptionConversationsPage]:
        data = ConversationsClient.list(
            self._client,
            agent_id,
            xi_workspace_id=xi_workspace_id,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "cursor": cursor,
                        "page_size": page_size,
                        "call_start_after_unix": call_start_after_unix,
                        "call_start_before_unix": call_start_before_unix,
                    }.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)


class AsyncConversationsClient(ConversationsClient):
    """
    Async wrapper for ConversationsClient. Mirrors the sync client's endpoints (awaitable) and, for a
    resource with sub-resources, its lazy child accessors (returning the async child clients).
    """

    @property
    def with_raw_response(self) -> "AsyncRawConversationsClient":  # type: ignore[override]
        """
        Returns an async raw-response client whose methods mirror this resource but return
        ``HttpResponse[T]`` (parsed body plus the raw status code and headers).
        """
        return AsyncRawConversationsClient(self)

    def list(  # type: ignore[override]
        self,
        agent_id: str,
        *,
        xi_workspace_id: str,
        cursor: Union[str, None] = SENTINEL,
        page_size: Union[int, None] = SENTINEL,
        call_start_after_unix: Union[int, None] = SENTINEL,
        call_start_before_unix: Union[int, None] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> Awaitable[ReceptionConversationsPage]:
        """
        Page through one receptionist's conversations, newest first.

        Parameters
        ----------
        agent_id : str
            ID of the receptionist. List them with `GET /v1/reception/customer-facing-agents`.

        xi_workspace_id : str
            The customer workspace a reseller's API key acts on.

        cursor : typing.Optional[str]
            Pagination cursor from previous response

        page_size : typing.Optional[int]
            Number of conversations per page

        call_start_after_unix : typing.Optional[int]
            Only conversations that started after this Unix time

        call_start_before_unix : typing.Optional[int]
            Only conversations that started before this Unix time

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ReceptionConversationsPage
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
            await client.reception.receptionists.conversations.list(
                agent_id="agent_4801jx8k3m5n7p9q2r4s6t8v0w2y",
                xi_workspace_id="xi-workspace-id",
                cursor="cursor",
                page_size=30,
                call_start_after_unix=6,
                call_start_before_unix=3,
            )


        asyncio.run(main())
        """
        return to_async(super().list)(
            agent_id,
            xi_workspace_id=xi_workspace_id,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "cursor": cursor,
                        "page_size": page_size,
                        "call_start_after_unix": call_start_after_unix,
                        "call_start_before_unix": call_start_before_unix,
                    }.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )


class AsyncRawConversationsClient:
    """
    Async raw-response client for AsyncConversationsClient.
    """

    def __init__(self, client: AsyncConversationsClient):
        self._client = client
        self._client_wrapper = client._client_wrapper

    async def list(
        self,
        agent_id: str,
        *,
        xi_workspace_id: str,
        cursor: Union[str, None] = SENTINEL,
        page_size: Union[int, None] = SENTINEL,
        call_start_after_unix: Union[int, None] = SENTINEL,
        call_start_before_unix: Union[int, None] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[ReceptionConversationsPage]:
        data = await AsyncConversationsClient.list(
            self._client,
            agent_id,
            xi_workspace_id=xi_workspace_id,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "cursor": cursor,
                        "page_size": page_size,
                        "call_start_after_unix": call_start_after_unix,
                        "call_start_before_unix": call_start_before_unix,
                    }.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)
