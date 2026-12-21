from typing import Any, Optional, cast as _typing_cast, Generator, Union
from ...services.utils.validator import Validator
from ...services.utils.base_service import BaseService
from ...types.utils.sentinel import SENTINEL
from ...types.utils.cast_models import cast_models
from ...types.utils.base_model import construct_lenient
from ...types import (
    HttpValidationError,
    ReceptionConversationDetail,
    ReceptionConversationsPage,
)
from ...net.transport.serializer import Serializer
from ...net.transport.http_response import HttpResponse
from ...net.sdk_config import should_validate_response
from ...net.sdk_config import SdkConfig
from ...net.environment.environment import ElevenLabsEnvironment
from ...core.request_options import RequestOptions
from ...services.async_.utils.to_async import to_async
from typing import Awaitable, AsyncGenerator
import asyncio
import threading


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
        self._get_config: SdkConfig = {}
        self._get_recording_config: SdkConfig = {}

    def set_list_config(self, config: SdkConfig):
        """
        Sets method-level configuration for list.

        :param SdkConfig config: Configuration dictionary to override service-level defaults.
        :return: The service instance for method chaining.
        """
        self._list_config = config
        return self

    def set_get_config(self, config: SdkConfig):
        """
        Sets method-level configuration for get.

        :param SdkConfig config: Configuration dictionary to override service-level defaults.
        :return: The service instance for method chaining.
        """
        self._get_config = config
        return self

    def set_get_recording_config(self, config: SdkConfig):
        """
        Sets method-level configuration for get_recording.

        :param SdkConfig config: Configuration dictionary to override service-level defaults.
        :return: The service instance for method chaining.
        """
        self._get_recording_config = config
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
        *,
        xi_workspace_id: str,
        agent_id: Union[str, None] = SENTINEL,
        cursor: Union[str, None] = SENTINEL,
        page_size: Union[int, None] = SENTINEL,
        call_start_after_unix: Union[int, None] = SENTINEL,
        call_start_before_unix: Union[int, None] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> ReceptionConversationsPage:
        """
        Page through the workspace's receptionist conversations, newest first.

        Parameters
        ----------
        xi_workspace_id : str
            The customer workspace a reseller's API key acts on.

        agent_id : typing.Optional[str]
            Only this receptionist's conversations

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
        client.reception.conversations.list(
            xi_workspace_id="xi-workspace-id",
            agent_id="agent_id",
            cursor="cursor",
            page_size=30,
            call_start_after_unix=2,
            call_start_before_unix=10,
        )
        """

        Validator(str).validate(xi_workspace_id, "xi_workspace_id")
        Validator(str).is_optional().is_nullable().validate(agent_id, "agent_id")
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
                f"{self._resolve_base_url(resolved_config) or ElevenLabsEnvironment.DEFAULT.url}/v1/reception/conversations",
                [],
                resolved_config,
            )
            .add_header("xi-api-key", self._global_headers.get("xi-api-key"))
            .add_header("xi-workspace-id", xi_workspace_id)
            .add_query("agent_id", agent_id)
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

    @cast_models
    def get(
        self,
        conversation_id: str,
        *,
        xi_workspace_id: str,
        request_options: Optional[RequestOptions] = None,
    ) -> ReceptionConversationDetail:
        """
        Read one conversation with its transcript, and the messages and knowledge gaps it left.

        Parameters
        ----------
        conversation_id : str
            ID of the conversation.

        xi_workspace_id : str
            The customer workspace a reseller's API key acts on.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ReceptionConversationDetail
            Successful Response

        Examples
        --------
        from elevenlabs import ElevenLabs
        from elevenlabs.environment import ElevenLabsEnvironment

        client = ElevenLabs(
            environment=ElevenLabsEnvironment.PRODUCTION,
        )
        client.reception.conversations.get(
            conversation_id="conversation_id",
            xi_workspace_id="xi-workspace-id",
        )
        """

        Validator(str).validate(conversation_id, "conversation_id")
        Validator(str).validate(xi_workspace_id, "xi_workspace_id")

        resolved_config = self._get_resolved_config(self._get_config, request_options)

        serialized_request = (
            Serializer(
                f"{self._resolve_base_url(resolved_config) or ElevenLabsEnvironment.DEFAULT.url}/v1/reception/conversations/{{conversation_id}}",
                [],
                resolved_config,
            )
            .add_header("xi-api-key", self._global_headers.get("xi-api-key"))
            .add_header("xi-workspace-id", xi_workspace_id)
            .add_path("conversation_id", conversation_id)
            .serialize()
            .set_method("GET")
        )

        response, status, _ = self.send_request(serialized_request)
        return _typing_cast(
            ReceptionConversationDetail,
            (
                None
                if response in (b"", "")
                else (
                    ReceptionConversationDetail.model_validate(response)
                    if should_validate_response(resolved_config)
                    else construct_lenient(ReceptionConversationDetail, response)
                )
            ),
        )

    @cast_models
    def get_recording(
        self,
        conversation_id: str,
        *,
        xi_workspace_id: str,
        request_options: Optional[RequestOptions] = None,
    ) -> Generator[bytes, None, None]:
        """
        Stream the conversation's recording.

        Parameters
        ----------
        conversation_id : str
            ID of the conversation.

        xi_workspace_id : str
            The customer workspace a reseller's API key acts on.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Iterator[bytes]
            Successful Response

        Examples
        --------
        from elevenlabs import ElevenLabs
        from elevenlabs.environment import ElevenLabsEnvironment

        client = ElevenLabs(
            environment=ElevenLabsEnvironment.PRODUCTION,
        )
        response = client.reception.conversations.get_recording(
            conversation_id="conversation_id",
            xi_workspace_id="xi-workspace-id",
        )
        for chunk in response:
            print(chunk)
        """

        Validator(str).validate(conversation_id, "conversation_id")
        Validator(str).validate(xi_workspace_id, "xi_workspace_id")

        resolved_config = self._get_resolved_config(
            self._get_recording_config, request_options
        )

        serialized_request = (
            Serializer(
                f"{self._resolve_base_url(resolved_config) or ElevenLabsEnvironment.DEFAULT.url}/v1/reception/conversations/{{conversation_id}}/recording",
                [],
                resolved_config,
            )
            .add_header("xi-api-key", self._global_headers.get("xi-api-key"))
            .add_header("xi-workspace-id", xi_workspace_id)
            .add_path("conversation_id", conversation_id)
            .serialize()
            .set_method("GET")
            .set_binary_download()
        )

        for response, _, _ in self.stream_request(serialized_request):
            yield response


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
        *,
        xi_workspace_id: str,
        agent_id: Union[str, None] = SENTINEL,
        cursor: Union[str, None] = SENTINEL,
        page_size: Union[int, None] = SENTINEL,
        call_start_after_unix: Union[int, None] = SENTINEL,
        call_start_before_unix: Union[int, None] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[ReceptionConversationsPage]:
        data = ConversationsClient.list(
            self._client,
            xi_workspace_id=xi_workspace_id,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "agent_id": agent_id,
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

    def get(
        self,
        conversation_id: str,
        *,
        xi_workspace_id: str,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[ReceptionConversationDetail]:
        data = ConversationsClient.get(
            self._client,
            conversation_id,
            xi_workspace_id=xi_workspace_id,
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)

    def get_recording(
        self,
        conversation_id: str,
        *,
        xi_workspace_id: str,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[Generator[bytes, None, None]]:
        _call_client = self._client._for_one_call()
        data = ConversationsClient.get_recording(
            _call_client,
            conversation_id,
            xi_workspace_id=xi_workspace_id,
            request_options=request_options,
        )
        return HttpResponse(
            data=data, response_source=lambda: _call_client._last_response
        )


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
        *,
        xi_workspace_id: str,
        agent_id: Union[str, None] = SENTINEL,
        cursor: Union[str, None] = SENTINEL,
        page_size: Union[int, None] = SENTINEL,
        call_start_after_unix: Union[int, None] = SENTINEL,
        call_start_before_unix: Union[int, None] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> Awaitable[ReceptionConversationsPage]:
        """
        Page through the workspace's receptionist conversations, newest first.

        Parameters
        ----------
        xi_workspace_id : str
            The customer workspace a reseller's API key acts on.

        agent_id : typing.Optional[str]
            Only this receptionist's conversations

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
            await client.reception.conversations.list(
                xi_workspace_id="xi-workspace-id",
                agent_id="agent_id",
                cursor="cursor",
                page_size=30,
                call_start_after_unix=2,
                call_start_before_unix=10,
            )


        asyncio.run(main())
        """
        return to_async(super().list)(
            xi_workspace_id=xi_workspace_id,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "agent_id": agent_id,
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

    def get(  # type: ignore[override]
        self,
        conversation_id: str,
        *,
        xi_workspace_id: str,
        request_options: Optional[RequestOptions] = None,
    ) -> Awaitable[ReceptionConversationDetail]:
        """
        Read one conversation with its transcript, and the messages and knowledge gaps it left.

        Parameters
        ----------
        conversation_id : str
            ID of the conversation.

        xi_workspace_id : str
            The customer workspace a reseller's API key acts on.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ReceptionConversationDetail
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
            await client.reception.conversations.get(
                conversation_id="conversation_id",
                xi_workspace_id="xi-workspace-id",
            )


        asyncio.run(main())
        """
        return to_async(super().get)(
            conversation_id,
            xi_workspace_id=xi_workspace_id,
            request_options=request_options,
        )

    def get_recording(  # type: ignore[override]
        self,
        conversation_id: str,
        *,
        xi_workspace_id: str,
        request_options: Optional[RequestOptions] = None,
    ) -> AsyncGenerator[bytes, None]:
        """
        Stream the conversation's recording.

        Parameters
        ----------
        conversation_id : str
            ID of the conversation.

        xi_workspace_id : str
            The customer workspace a reseller's API key acts on.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.AsyncIterator[bytes]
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
            async for chunk in client.reception.conversations.get_recording(
                conversation_id="conversation_id",
                xi_workspace_id="xi-workspace-id",
            ):
                print(chunk)


        asyncio.run(main())
        """
        sync_generator = super().get_recording(
            conversation_id,
            xi_workspace_id=xi_workspace_id,
            request_options=request_options,
        )

        async def async_generator():
            exhausted = object()
            closing = threading.Event()

            def pull():
                try:
                    return next(sync_generator, exhausted)
                finally:
                    if closing.is_set():
                        sync_generator.close()

            try:
                while True:
                    item = await asyncio.to_thread(pull)
                    if item is exhausted:
                        return
                    yield item
            finally:
                closing.set()
                try:
                    sync_generator.close()
                except ValueError as error:
                    if "already executing" not in str(error):
                        raise

        return async_generator()


class AsyncRawConversationsClient:
    """
    Async raw-response client for AsyncConversationsClient.
    """

    def __init__(self, client: AsyncConversationsClient):
        self._client = client
        self._client_wrapper = client._client_wrapper

    async def list(
        self,
        *,
        xi_workspace_id: str,
        agent_id: Union[str, None] = SENTINEL,
        cursor: Union[str, None] = SENTINEL,
        page_size: Union[int, None] = SENTINEL,
        call_start_after_unix: Union[int, None] = SENTINEL,
        call_start_before_unix: Union[int, None] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[ReceptionConversationsPage]:
        data = await AsyncConversationsClient.list(
            self._client,
            xi_workspace_id=xi_workspace_id,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "agent_id": agent_id,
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

    async def get(
        self,
        conversation_id: str,
        *,
        xi_workspace_id: str,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[ReceptionConversationDetail]:
        data = await AsyncConversationsClient.get(
            self._client,
            conversation_id,
            xi_workspace_id=xi_workspace_id,
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)

    def get_recording(
        self,
        conversation_id: str,
        *,
        xi_workspace_id: str,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[AsyncGenerator[bytes, None]]:
        _call_client = self._client._for_one_call()
        data = AsyncConversationsClient.get_recording(
            _call_client,
            conversation_id,
            xi_workspace_id=xi_workspace_id,
            request_options=request_options,
        )
        return HttpResponse(
            data=data, response_source=lambda: _call_client._last_response
        )
