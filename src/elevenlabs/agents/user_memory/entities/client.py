from typing import Any, Optional, cast as _typing_cast, Union
from ....services.utils.validator import Validator
from ....services.utils.base_service import BaseService
from ....types.utils.cast_models import cast_models
from ....types import HttpValidationError
from ....net.transport.serializer import Serializer
from ....net.transport.http_response import HttpResponse
from ....net.sdk_config import SdkConfig
from ....net.environment.environment import ElevenLabsEnvironment
from ....core.request_options import RequestOptions
from ....services.async_.utils.to_async import to_async
from typing import Awaitable


class EntitiesClient(BaseService):
    """
    Fern-style resource client for EntitiesClient.
    Exposes this resource's endpoints and, when the resource has sub-resources, lazy
    accessors to its child clients (`client.<parent>.<child>.method(...)`).
    Inherits authentication, base-url and request handling from BaseService.
    """

    def __init__(self, *args, **kwargs):
        """Initialize the resource client, its child clients and method-level configs."""
        super().__init__(*args, **kwargs)
        self._raw_client = self.with_raw_response
        self._delete_config: SdkConfig = {}

    def set_delete_config(self, config: SdkConfig):
        """
        Sets method-level configuration for delete.

        :param SdkConfig config: Configuration dictionary to override service-level defaults.
        :return: The service instance for method chaining.
        """
        self._delete_config = config
        return self

    @property
    def with_raw_response(self) -> "RawEntitiesClient":
        """
        Returns a raw-response client whose methods mirror this resource but return
        ``HttpResponse[T]`` (parsed body plus the raw status code and headers) instead of
        the bare deserialized body.
        """
        return RawEntitiesClient(self)

    @cast_models
    def delete(
        self,
        agent_id: str,
        entity_id: str,
        *,
        request_options: Optional[RequestOptions] = None,
    ) -> None:
        """
        Delete a person, place or thing this agent remembers from an end user's conversations, together with everything it remembers about it. The agent may learn about it again from later conversations. It still reads the user's recent conversations verbatim, so it can come across it there until those conversations are erased with Erase User Memory or deleted with Delete Conversation.

        Parameters
        ----------
        agent_id : str
            The id of an agent.

        entity_id : str
            ID of the entity, as listed by Export User Memory.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None
            Successful Response

        Examples
        --------
        from elevenlabs import ElevenLabs
        from elevenlabs.environment import ElevenLabsEnvironment

        client = ElevenLabs(
            environment=ElevenLabsEnvironment.PRODUCTION,
        )
        client.agents.user_memory.entities.delete(
            agent_id="agent_3701k3ttaq12ewp8b7qv5rfyszkz",
            entity_id="umen_01k6m3w9xq4f2c8t7n5b0r1d2e",
        )
        """

        Validator(str).validate(agent_id, "agent_id")
        Validator(str).validate(entity_id, "entity_id")

        resolved_config = self._get_resolved_config(
            self._delete_config, request_options
        )

        serialized_request = (
            Serializer(
                f"{self._resolve_base_url(resolved_config) or ElevenLabsEnvironment.DEFAULT.url}/v1/convai/agents/{{agent_id}}/user-memory/entities/{{entity_id}}",
                [],
                resolved_config,
            )
            .add_header("xi-api-key", self._global_headers.get("xi-api-key"))
            .add_path("agent_id", agent_id)
            .add_path("entity_id", entity_id)
            .serialize()
            .set_method("DELETE")
        )

        response, status, content = self.send_request(serialized_request)


class RawEntitiesClient:
    """
    Raw-response client for EntitiesClient.

    Each method delegates to the matching :class:`EntitiesClient` method and wraps the result in
    an ``HttpResponse[T]`` so callers can read ``.data`` alongside ``.status_code`` and
    ``.headers``.
    """

    def __init__(self, client: EntitiesClient):
        self._client = client
        self._client_wrapper = client._client_wrapper

    def delete(
        self,
        agent_id: str,
        entity_id: str,
        *,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[None]:
        EntitiesClient.delete(
            self._client, agent_id, entity_id, request_options=request_options
        )
        return HttpResponse(data=None, response=self._client._last_response)


class AsyncEntitiesClient(EntitiesClient):
    """
    Async wrapper for EntitiesClient. Mirrors the sync client's endpoints (awaitable) and, for a
    resource with sub-resources, its lazy child accessors (returning the async child clients).
    """

    @property
    def with_raw_response(self) -> "AsyncRawEntitiesClient":  # type: ignore[override]
        """
        Returns an async raw-response client whose methods mirror this resource but return
        ``HttpResponse[T]`` (parsed body plus the raw status code and headers).
        """
        return AsyncRawEntitiesClient(self)

    def delete(  # type: ignore[override]
        self,
        agent_id: str,
        entity_id: str,
        *,
        request_options: Optional[RequestOptions] = None,
    ) -> Awaitable[None]:
        """
        Delete a person, place or thing this agent remembers from an end user's conversations, together with everything it remembers about it. The agent may learn about it again from later conversations. It still reads the user's recent conversations verbatim, so it can come across it there until those conversations are erased with Erase User Memory or deleted with Delete Conversation.

        Parameters
        ----------
        agent_id : str
            The id of an agent.

        entity_id : str
            ID of the entity, as listed by Export User Memory.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None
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
            await client.agents.user_memory.entities.delete(
                agent_id="agent_3701k3ttaq12ewp8b7qv5rfyszkz",
                entity_id="umen_01k6m3w9xq4f2c8t7n5b0r1d2e",
            )


        asyncio.run(main())
        """
        return to_async(super().delete)(
            agent_id, entity_id, request_options=request_options
        )


class AsyncRawEntitiesClient:
    """
    Async raw-response client for AsyncEntitiesClient.
    """

    def __init__(self, client: AsyncEntitiesClient):
        self._client = client
        self._client_wrapper = client._client_wrapper

    async def delete(
        self,
        agent_id: str,
        entity_id: str,
        *,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[None]:
        await AsyncEntitiesClient.delete(
            self._client, agent_id, entity_id, request_options=request_options
        )
        return HttpResponse(data=None, response=self._client._last_response)
