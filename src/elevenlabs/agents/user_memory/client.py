from typing import Any, Optional, cast as _typing_cast, Union
from ...services.utils.validator import Validator
from ...services.utils.base_service import BaseService
from ...types.utils.sentinel import SENTINEL
from ...types.utils.cast_models import cast_models
from ...types.utils.base_model import construct_lenient
from ...types.utils.base_model import build_request_model
from ...types import (
    EraseUserMemoryRequestModel,
    EraseUserMemoryResponseModel,
    ExportUserMemoryRequestModel,
    ExportUserMemoryResponseModel,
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
from typing import Union
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from .facts.client import (
        FactsClient as _FactsClient,
        AsyncFactsClient as _AsyncFactsClient,
    )
    from .entities.client import (
        EntitiesClient as _EntitiesClient,
        AsyncEntitiesClient as _AsyncEntitiesClient,
    )


class UserMemoryClient(BaseService):
    """
    Fern-style resource client for UserMemoryClient.
    Exposes this resource's endpoints and, when the resource has sub-resources, lazy
    accessors to its child clients (`client.<parent>.<child>.method(...)`).
    Inherits authentication, base-url and request handling from BaseService.
    """

    def __init__(self, *args, **kwargs):
        """Initialize the resource client, its child clients and method-level configs."""
        super().__init__(*args, **kwargs)
        self._raw_client = self.with_raw_response
        self._facts: Any = None
        self._entities: Any = None
        self._erase_config: SdkConfig = {}
        self._export_config: SdkConfig = {}

    @property
    def facts(self) -> "_FactsClient":
        """Lazily construct and return the facts sub-resource client."""
        if self._facts is None:
            from .facts.client import FactsClient

            _child = FactsClient(base_url=self.base_url)
            _child._default_headers = self._default_headers.copy()
            _child._global_headers = self._global_headers
            _child._timeout = self._timeout
            _child._service_config = self._service_config
            _child._update_request_handler()
            self._facts = _child
        return self._facts

    @property
    def entities(self) -> "_EntitiesClient":
        """Lazily construct and return the entities sub-resource client."""
        if self._entities is None:
            from .entities.client import EntitiesClient

            _child = EntitiesClient(base_url=self.base_url)
            _child._default_headers = self._default_headers.copy()
            _child._global_headers = self._global_headers
            _child._timeout = self._timeout
            _child._service_config = self._service_config
            _child._update_request_handler()
            self._entities = _child
        return self._entities

    def set_base_url(self, base_url: Union[ElevenLabsEnvironment, str]):
        """
        Sets the base URL for this resource client and every sub-resource client already built.

        A child is constructed with a COPY of this client's base URL and then cached, so the
        inherited setter -- which only rebinds the receiver -- left an already-materialised child
        routing to the old host. Switching environment after one call had built a child kept
        sending that child's requests to the previous server, silently and with no error.

        :param base_url: The base URL to be set, as a string or an ElevenLabsEnvironment enum member.
        :return: The resource client.
        """
        super().set_base_url(base_url)
        if self._facts is not None:
            self._facts.set_base_url(base_url)
        if self._entities is not None:
            self._entities.set_base_url(base_url)

        return self

    def set_config(self, config: SdkConfig):
        """
        Sets service-level configuration for this resource client and every sub-resource client
        already built.

        A child is constructed holding a reference to this client's config and is then cached,
        and both this setter and `set_retry` REBIND `_service_config` rather than mutating it --
        so an already-materialised child kept the config it was born with. The parent wins:
        last writer overwrites, the same rule `set_base_url` and `set_timeout` follow, which keeps
        a client and its children in exact agreement. Narrower scopes are untouched, because
        method-level config (`set_<method>_config`) and per-call `request_options` live in their
        own attributes and are never overwritten by this.

        :param SdkConfig config: Configuration dictionary to override SDK-level defaults.
        :return: The resource client.
        """
        super().set_config(config)
        if self._facts is not None:
            self._facts.set_config(config)
        if self._entities is not None:
            self._entities.set_config(config)

        return self

    def set_timeout(self, timeout: float):
        """
        Sets the timeout for this resource client and every sub-resource client already built.

        A child is constructed with a COPY of this client's timeout and its request handler is
        built from it, so the inherited setter -- which only rebinds the receiver and rebuilds the
        receiver's handler -- left an already-materialised child on the old timeout.

        :param float timeout: The timeout (in seconds) to be set.
        :return: The resource client.
        """
        super().set_timeout(timeout)
        if self._facts is not None:
            self._facts.set_timeout(timeout)
        if self._entities is not None:
            self._entities.set_timeout(timeout)

        return self

    def set_erase_config(self, config: SdkConfig):
        """
        Sets method-level configuration for erase.

        :param SdkConfig config: Configuration dictionary to override service-level defaults.
        :return: The service instance for method chaining.
        """
        self._erase_config = config
        return self

    def set_export_config(self, config: SdkConfig):
        """
        Sets method-level configuration for export.

        :param SdkConfig config: Configuration dictionary to override service-level defaults.
        :return: The service instance for method chaining.
        """
        self._export_config = config
        return self

    @property
    def with_raw_response(self) -> "RawUserMemoryClient":
        """
        Returns a raw-response client whose methods mirror this resource but return
        ``HttpResponse[T]`` (parsed body plus the raw status code and headers) instead of
        the bare deserialized body.
        """
        return RawUserMemoryClient(self)

    @cast_models
    def erase(
        self,
        agent_id: str,
        *,
        user_id: str,
        opt_out: Union[bool, None] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> EraseUserMemoryResponseModel:
        """
        Erase what this agent remembers about an end user: it stops drawing on their earlier conversations, and what it learned from them is deleted. With `opt_out`, it also stops remembering them in future ones. Other agents' memories of the user are kept. The conversations themselves are not deleted; use the Delete Conversation endpoint for that.

        Parameters
        ----------
        agent_id : str
            The id of an agent.

        user_id : str
            ID of the end user whose memory the agent is to erase. Find it from the `user_id` your conversation initiation data sent with Find Agents User By Identity.

        opt_out : typing.Optional[bool]
            True turns the agent's memory off for this user in future conversations, false turns it back on. Left out, the user's current setting is kept.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        EraseUserMemoryResponseModel
            Successful Response

        Examples
        --------
        from elevenlabs import ElevenLabs
        from elevenlabs.environment import ElevenLabsEnvironment

        client = ElevenLabs(
            environment=ElevenLabsEnvironment.PRODUCTION,
        )
        client.agents.user_memory.erase(
            agent_id="agent_3701k3ttaq12ewp8b7qv5rfyszkz",
            user_id="ausr_01k6m3w9xq4f2c8t7n5b0r1d2e",
            opt_out=True,
        )
        """

        Validator(str).validate(agent_id, "agent_id")

        resolved_config = self._get_resolved_config(self._erase_config, request_options)

        request_body = build_request_model(
            EraseUserMemoryRequestModel,
            user_id=user_id,
            **dict[str, Any](
                {k: v for k, v in {"opt_out": opt_out}.items() if v is not SENTINEL}
            ),
        )
        Validator(EraseUserMemoryRequestModel).validate(request_body, "request_body")
        serialized_request = (
            Serializer(
                f"{self._resolve_base_url(resolved_config) or ElevenLabsEnvironment.DEFAULT.url}/v1/convai/agents/{{agent_id}}/user-memory/erase",
                [],
                resolved_config,
            )
            .add_header("xi-api-key", self._global_headers.get("xi-api-key"))
            .add_path("agent_id", agent_id)
            .serialize()
            .set_method("POST")
            .set_body(request_body)
        )

        response, status, _ = self.send_request(serialized_request)
        return _typing_cast(
            EraseUserMemoryResponseModel,
            (
                None
                if response in (b"", "")
                else (
                    EraseUserMemoryResponseModel.model_validate(response)
                    if should_validate_response(resolved_config)
                    else construct_lenient(EraseUserMemoryResponseModel, response)
                )
            ),
        )

    @cast_models
    def export(
        self,
        agent_id: str,
        *,
        user_id: str,
        request_options: Optional[RequestOptions] = None,
    ) -> ExportUserMemoryResponseModel:
        """
        Get a copy of everything this agent remembers about an end user, to answer their request to access or take their data; each agent remembers its users separately. Conversations are not included; use the Get Conversation Details endpoint for those. Someone who reached you under identities that were never linked is a separate user for each.

        Parameters
        ----------
        agent_id : str
            The id of an agent.

        user_id : str
            ID of the end user whose memory the agent is to export. Find it from the `user_id` your conversation initiation data sent with Find Agents User By Identity.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ExportUserMemoryResponseModel
            Successful Response

        Examples
        --------
        from elevenlabs import ElevenLabs
        from elevenlabs.environment import ElevenLabsEnvironment

        client = ElevenLabs(
            environment=ElevenLabsEnvironment.PRODUCTION,
        )
        client.agents.user_memory.export(
            agent_id="agent_3701k3ttaq12ewp8b7qv5rfyszkz",
            user_id="ausr_01k6m3w9xq4f2c8t7n5b0r1d2e",
        )
        """

        Validator(str).validate(agent_id, "agent_id")

        resolved_config = self._get_resolved_config(
            self._export_config, request_options
        )

        request_body = build_request_model(
            ExportUserMemoryRequestModel, user_id=user_id
        )
        Validator(ExportUserMemoryRequestModel).validate(request_body, "request_body")
        serialized_request = (
            Serializer(
                f"{self._resolve_base_url(resolved_config) or ElevenLabsEnvironment.DEFAULT.url}/v1/convai/agents/{{agent_id}}/user-memory/export",
                [],
                resolved_config,
            )
            .add_header("xi-api-key", self._global_headers.get("xi-api-key"))
            .add_path("agent_id", agent_id)
            .serialize()
            .set_method("POST")
            .set_body(request_body)
        )

        response, status, _ = self.send_request(serialized_request)
        return _typing_cast(
            ExportUserMemoryResponseModel,
            (
                None
                if response in (b"", "")
                else (
                    ExportUserMemoryResponseModel.model_validate(response)
                    if should_validate_response(resolved_config)
                    else construct_lenient(ExportUserMemoryResponseModel, response)
                )
            ),
        )


class RawUserMemoryClient:
    """
    Raw-response client for UserMemoryClient.

    Each method delegates to the matching :class:`UserMemoryClient` method and wraps the result in
    an ``HttpResponse[T]`` so callers can read ``.data`` alongside ``.status_code`` and
    ``.headers``.
    """

    def __init__(self, client: UserMemoryClient):
        self._client = client
        self._client_wrapper = client._client_wrapper

    def erase(
        self,
        agent_id: str,
        *,
        user_id: str,
        opt_out: Union[bool, None] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[EraseUserMemoryResponseModel]:
        data = UserMemoryClient.erase(
            self._client,
            agent_id,
            user_id=user_id,
            **dict[str, Any](
                {k: v for k, v in {"opt_out": opt_out}.items() if v is not SENTINEL}
            ),
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)

    def export(
        self,
        agent_id: str,
        *,
        user_id: str,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[ExportUserMemoryResponseModel]:
        data = UserMemoryClient.export(
            self._client, agent_id, user_id=user_id, request_options=request_options
        )
        return HttpResponse(data=data, response=self._client._last_response)


class AsyncUserMemoryClient(UserMemoryClient):
    """
    Async wrapper for UserMemoryClient. Mirrors the sync client's endpoints (awaitable) and, for a
    resource with sub-resources, its lazy child accessors (returning the async child clients).
    """

    @property
    def facts(self) -> "_AsyncFactsClient":
        """Lazily construct and return the async facts sub-resource client."""
        if self._facts is None:
            from .facts.client import AsyncFactsClient

            _child = AsyncFactsClient(base_url=self.base_url)
            _child._default_headers = self._default_headers.copy()
            _child._global_headers = self._global_headers
            _child._timeout = self._timeout
            _child._service_config = self._service_config
            _child._update_request_handler()
            self._facts = _child
        return self._facts

    @property
    def entities(self) -> "_AsyncEntitiesClient":
        """Lazily construct and return the async entities sub-resource client."""
        if self._entities is None:
            from .entities.client import AsyncEntitiesClient

            _child = AsyncEntitiesClient(base_url=self.base_url)
            _child._default_headers = self._default_headers.copy()
            _child._global_headers = self._global_headers
            _child._timeout = self._timeout
            _child._service_config = self._service_config
            _child._update_request_handler()
            self._entities = _child
        return self._entities

    @property
    def with_raw_response(self) -> "AsyncRawUserMemoryClient":  # type: ignore[override]
        """
        Returns an async raw-response client whose methods mirror this resource but return
        ``HttpResponse[T]`` (parsed body plus the raw status code and headers).
        """
        return AsyncRawUserMemoryClient(self)

    def erase(  # type: ignore[override]
        self,
        agent_id: str,
        *,
        user_id: str,
        opt_out: Union[bool, None] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> Awaitable[EraseUserMemoryResponseModel]:
        """
        Erase what this agent remembers about an end user: it stops drawing on their earlier conversations, and what it learned from them is deleted. With `opt_out`, it also stops remembering them in future ones. Other agents' memories of the user are kept. The conversations themselves are not deleted; use the Delete Conversation endpoint for that.

        Parameters
        ----------
        agent_id : str
            The id of an agent.

        user_id : str
            ID of the end user whose memory the agent is to erase. Find it from the `user_id` your conversation initiation data sent with Find Agents User By Identity.

        opt_out : typing.Optional[bool]
            True turns the agent's memory off for this user in future conversations, false turns it back on. Left out, the user's current setting is kept.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        EraseUserMemoryResponseModel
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
            await client.agents.user_memory.erase(
                agent_id="agent_3701k3ttaq12ewp8b7qv5rfyszkz",
                user_id="ausr_01k6m3w9xq4f2c8t7n5b0r1d2e",
                opt_out=True,
            )


        asyncio.run(main())
        """
        return to_async(super().erase)(
            agent_id,
            user_id=user_id,
            **dict[str, Any](
                {k: v for k, v in {"opt_out": opt_out}.items() if v is not SENTINEL}
            ),
            request_options=request_options,
        )

    def export(  # type: ignore[override]
        self,
        agent_id: str,
        *,
        user_id: str,
        request_options: Optional[RequestOptions] = None,
    ) -> Awaitable[ExportUserMemoryResponseModel]:
        """
        Get a copy of everything this agent remembers about an end user, to answer their request to access or take their data; each agent remembers its users separately. Conversations are not included; use the Get Conversation Details endpoint for those. Someone who reached you under identities that were never linked is a separate user for each.

        Parameters
        ----------
        agent_id : str
            The id of an agent.

        user_id : str
            ID of the end user whose memory the agent is to export. Find it from the `user_id` your conversation initiation data sent with Find Agents User By Identity.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ExportUserMemoryResponseModel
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
            await client.agents.user_memory.export(
                agent_id="agent_3701k3ttaq12ewp8b7qv5rfyszkz",
                user_id="ausr_01k6m3w9xq4f2c8t7n5b0r1d2e",
            )


        asyncio.run(main())
        """
        return to_async(super().export)(
            agent_id, user_id=user_id, request_options=request_options
        )


class AsyncRawUserMemoryClient:
    """
    Async raw-response client for AsyncUserMemoryClient.
    """

    def __init__(self, client: AsyncUserMemoryClient):
        self._client = client
        self._client_wrapper = client._client_wrapper

    async def erase(
        self,
        agent_id: str,
        *,
        user_id: str,
        opt_out: Union[bool, None] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[EraseUserMemoryResponseModel]:
        data = await AsyncUserMemoryClient.erase(
            self._client,
            agent_id,
            user_id=user_id,
            **dict[str, Any](
                {k: v for k, v in {"opt_out": opt_out}.items() if v is not SENTINEL}
            ),
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)

    async def export(
        self,
        agent_id: str,
        *,
        user_id: str,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[ExportUserMemoryResponseModel]:
        data = await AsyncUserMemoryClient.export(
            self._client, agent_id, user_id=user_id, request_options=request_options
        )
        return HttpResponse(data=data, response=self._client._last_response)
