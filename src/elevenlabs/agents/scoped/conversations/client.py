from typing import Any, Optional, cast as _typing_cast, Union
from ....services.utils.validator import Validator
from ....services.utils.base_service import BaseService
from ....types.utils.sentinel import SENTINEL
from ....types.utils.cast_models import cast_models
from ....types.utils.base_model import construct_lenient
from ....types import (
    Format2,
    HttpValidationError,
    PermittedGetConversationResponseModel,
)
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
        self._resolve_config: SdkConfig = {}
        self._get_config: SdkConfig = {}

    def set_resolve_config(self, config: SdkConfig):
        """
        Sets method-level configuration for resolve.

        :param SdkConfig config: Configuration dictionary to override service-level defaults.
        :return: The service instance for method chaining.
        """
        self._resolve_config = config
        return self

    def set_get_config(self, config: SdkConfig):
        """
        Sets method-level configuration for get.

        :param SdkConfig config: Configuration dictionary to override service-level defaults.
        :return: The service instance for method chaining.
        """
        self._get_config = config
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
    def resolve(
        self,
        *,
        agent_id: str,
        reference: str,
        request_options: Optional[RequestOptions] = None,
    ) -> PermittedGetConversationResponseModel:
        """
        Resolve a conversation URL (a Slack message URL or a Zendesk ticket URL) to the conversation details, withholding fields the caller lacks permission to view.

        Parameters
        ----------
        agent_id : str
            Agent id (agent_…) or speech engine external id (seng_), resolved to the same underlying resource.

        reference : str
            A Slack message URL or a Zendesk ticket URL.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PermittedGetConversationResponseModel
            Successful Response

        Examples
        --------
        from elevenlabs import ElevenLabs
        from elevenlabs.environment import ElevenLabsEnvironment

        client = ElevenLabs(
            environment=ElevenLabsEnvironment.PRODUCTION,
        )
        client.agents.scoped.conversations.resolve(
            agent_id="agent_3701k3ttaq12ewp8b7qv5rfyszkz",
            reference="reference",
        )
        """

        Validator(str).validate(agent_id, "agent_id")
        Validator(str).validate(reference, "reference")

        resolved_config = self._get_resolved_config(
            self._resolve_config, request_options
        )

        serialized_request = (
            Serializer(
                f"{self._resolve_base_url(resolved_config) or ElevenLabsEnvironment.DEFAULT.url}/v1/convai/scoped/conversations/resolve",
                [],
                resolved_config,
            )
            .add_header("xi-api-key", self._global_headers.get("xi-api-key"))
            .add_query("agent_id", agent_id)
            .add_query("reference", reference)
            .serialize()
            .set_method("GET")
        )

        response, status, _ = self.send_request(serialized_request)
        return _typing_cast(
            PermittedGetConversationResponseModel,
            (
                None
                if response in (b"", "")
                else (
                    PermittedGetConversationResponseModel.model_validate(response)
                    if should_validate_response(resolved_config)
                    else construct_lenient(
                        PermittedGetConversationResponseModel, response
                    )
                )
            ),
        )

    @cast_models
    def get(
        self,
        conversation_id: str,
        *,
        format: Union[Format2, None] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> PermittedGetConversationResponseModel:
        """
        Get the details of a particular conversation, withholding fields the caller lacks permission to view.

        Parameters
        ----------
        conversation_id : str
            The id of the conversation you're taking the action on.

        format : typing.Optional[Format2]
            Response format.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PermittedGetConversationResponseModel
            Successful Response

        Examples
        --------
        from elevenlabs import ElevenLabs
        from elevenlabs.environment import ElevenLabsEnvironment
        from elevenlabs.types import Format2

        client = ElevenLabs(
            environment=ElevenLabsEnvironment.PRODUCTION,
        )
        client.agents.scoped.conversations.get(
            conversation_id="21m00Tcm4TlvDq8ikWAM",
            format="json",
        )
        """

        Validator(str).validate(conversation_id, "conversation_id")
        Validator(Format2).is_optional().is_nullable().validate(format, "format")

        resolved_config = self._get_resolved_config(self._get_config, request_options)

        serialized_request = (
            Serializer(
                f"{self._resolve_base_url(resolved_config) or ElevenLabsEnvironment.DEFAULT.url}/v1/convai/scoped/conversations/{{conversation_id}}",
                [],
                resolved_config,
            )
            .add_header("xi-api-key", self._global_headers.get("xi-api-key"))
            .add_path("conversation_id", conversation_id)
            .add_query("format", format)
            .serialize()
            .set_method("GET")
        )

        response, status, _ = self.send_request(serialized_request)
        return _typing_cast(
            PermittedGetConversationResponseModel,
            (
                None
                if response in (b"", "")
                else (
                    PermittedGetConversationResponseModel.model_validate(response)
                    if should_validate_response(resolved_config)
                    else construct_lenient(
                        PermittedGetConversationResponseModel, response
                    )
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

    def resolve(
        self,
        *,
        agent_id: str,
        reference: str,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[PermittedGetConversationResponseModel]:
        data = ConversationsClient.resolve(
            self._client,
            agent_id=agent_id,
            reference=reference,
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)

    def get(
        self,
        conversation_id: str,
        *,
        format: Union[Format2, None] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[PermittedGetConversationResponseModel]:
        data = ConversationsClient.get(
            self._client,
            conversation_id,
            **dict[str, Any](
                {k: v for k, v in {"format": format}.items() if v is not SENTINEL}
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

    def resolve(  # type: ignore[override]
        self,
        *,
        agent_id: str,
        reference: str,
        request_options: Optional[RequestOptions] = None,
    ) -> Awaitable[PermittedGetConversationResponseModel]:
        """
        Resolve a conversation URL (a Slack message URL or a Zendesk ticket URL) to the conversation details, withholding fields the caller lacks permission to view.

        Parameters
        ----------
        agent_id : str
            Agent id (agent_…) or speech engine external id (seng_), resolved to the same underlying resource.

        reference : str
            A Slack message URL or a Zendesk ticket URL.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PermittedGetConversationResponseModel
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
            await client.agents.scoped.conversations.resolve(
                agent_id="agent_3701k3ttaq12ewp8b7qv5rfyszkz",
                reference="reference",
            )


        asyncio.run(main())
        """
        return to_async(super().resolve)(
            agent_id=agent_id, reference=reference, request_options=request_options
        )

    def get(  # type: ignore[override]
        self,
        conversation_id: str,
        *,
        format: Union[Format2, None] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> Awaitable[PermittedGetConversationResponseModel]:
        """
        Get the details of a particular conversation, withholding fields the caller lacks permission to view.

        Parameters
        ----------
        conversation_id : str
            The id of the conversation you're taking the action on.

        format : typing.Optional[Format2]
            Response format.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PermittedGetConversationResponseModel
            Successful Response

        Examples
        --------
        import asyncio

        from elevenlabs import AsyncElevenLabs
        from elevenlabs.environment import ElevenLabsEnvironment
        from elevenlabs.types import Format2

        client = AsyncElevenLabs(
            environment=ElevenLabsEnvironment.PRODUCTION,
        )


        async def main() -> None:
            await client.agents.scoped.conversations.get(
                conversation_id="21m00Tcm4TlvDq8ikWAM",
                format="json",
            )


        asyncio.run(main())
        """
        return to_async(super().get)(
            conversation_id,
            **dict[str, Any](
                {k: v for k, v in {"format": format}.items() if v is not SENTINEL}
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

    async def resolve(
        self,
        *,
        agent_id: str,
        reference: str,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[PermittedGetConversationResponseModel]:
        data = await AsyncConversationsClient.resolve(
            self._client,
            agent_id=agent_id,
            reference=reference,
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)

    async def get(
        self,
        conversation_id: str,
        *,
        format: Union[Format2, None] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[PermittedGetConversationResponseModel]:
        data = await AsyncConversationsClient.get(
            self._client,
            conversation_id,
            **dict[str, Any](
                {k: v for k, v in {"format": format}.items() if v is not SENTINEL}
            ),
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)
