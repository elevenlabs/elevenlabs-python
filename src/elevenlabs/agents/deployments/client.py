from typing import Any, Optional, cast as _typing_cast, Union
from ...services.utils.validator import Validator
from ...services.utils.base_service import BaseService
from ...types.utils.sentinel import SENTINEL
from ...types.utils.cast_models import cast_models
from ...types.utils.base_model import construct_lenient
from ...types.utils.base_model import build_request_model
from ...types import (
    AgentDeploymentRequest,
    AgentDeploymentResponse,
    BodyCreateOrUpdateDeploymentsV1ConvaiAgentsAgentIdDeploymentsPost,
    HttpValidationError,
    ListResponseAgentDeploymentHistoryItem,
)
from ...net.transport.serializer import Serializer
from ...net.transport.http_response import HttpResponse
from ...net.sdk_config import should_validate_response
from ...net.sdk_config import SdkConfig
from ...net.environment.environment import ElevenLabsEnvironment
from ...core.request_options import RequestOptions
from ...services.async_.utils.to_async import to_async
from typing import Awaitable


class DeploymentsClient(BaseService):
    """
    Fern-style resource client for DeploymentsClient.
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

    @property
    def with_raw_response(self) -> "RawDeploymentsClient":
        """
        Returns a raw-response client whose methods mirror this resource but return
        ``HttpResponse[T]`` (parsed body plus the raw status code and headers) instead of
        the bare deserialized body.
        """
        return RawDeploymentsClient(self)

    @cast_models
    def list(
        self,
        agent_id: str,
        *,
        page: Union[int, None] = SENTINEL,
        page_size: Union[int, None] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> ListResponseAgentDeploymentHistoryItem:
        """
        List the traffic split history of an agent, newest first

        Parameters
        ----------
        agent_id : str
            The id of an agent. This is returned on agent creation.

        page : typing.Optional[int]
            Page number, starting at 1

        page_size : typing.Optional[int]
            How many results at most should be returned

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ListResponseAgentDeploymentHistoryItem
            Successful Response

        Examples
        --------
        from elevenlabs import ElevenLabs
        from elevenlabs.environment import ElevenLabsEnvironment

        client = ElevenLabs(
            environment=ElevenLabsEnvironment.PRODUCTION,
        )
        client.agents.deployments.list(
            agent_id="agent_3701k3ttaq12ewp8b7qv5rfyszkz",
            page=1,
            page_size=30,
        )
        """

        Validator(str).validate(agent_id, "agent_id")
        Validator(int).is_optional().is_nullable().validate(page, "page")
        Validator(int).is_optional().is_nullable().validate(page_size, "page_size")

        resolved_config = self._get_resolved_config(self._list_config, request_options)

        serialized_request = (
            Serializer(
                f"{self._resolve_base_url(resolved_config) or ElevenLabsEnvironment.DEFAULT.url}/v1/convai/agents/{{agent_id}}/deployments",
                [],
                resolved_config,
            )
            .add_header("xi-api-key", self._global_headers.get("xi-api-key"))
            .add_path("agent_id", agent_id)
            .add_query("page", page)
            .add_query("page_size", page_size)
            .serialize()
            .set_method("GET")
        )

        response, status, _ = self.send_request(serialized_request)
        return _typing_cast(
            ListResponseAgentDeploymentHistoryItem,
            (
                None
                if response in (b"", "")
                else (
                    ListResponseAgentDeploymentHistoryItem.model_validate(response)
                    if should_validate_response(resolved_config)
                    else construct_lenient(
                        ListResponseAgentDeploymentHistoryItem, response
                    )
                )
            ),
        )

    @cast_models
    def create(
        self,
        agent_id: str,
        *,
        deployment_request: AgentDeploymentRequest,
        request_options: Optional[RequestOptions] = None,
    ) -> AgentDeploymentResponse:
        """
        Create a new deployment for an agent

        Parameters
        ----------
        agent_id : str
            The id of an agent. This is returned on agent creation.

        deployment_request : AgentDeploymentRequest

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AgentDeploymentResponse
            Successful Response

        Examples
        --------
        from elevenlabs import ElevenLabs
        from elevenlabs.environment import ElevenLabsEnvironment

        client = ElevenLabs(
            environment=ElevenLabsEnvironment.PRODUCTION,
        )
        client.agents.deployments.create(
            agent_id="agent_3701k3ttaq12ewp8b7qv5rfyszkz",
            deployment_request={
                "requests": [
                    {
                        "branch_id": "agtbrch_8901k4t9z5defmb8vh3e9361y7nj",
                        "deployment_strategy": {
                            "traffic_percentage": 0.5
                        }
                    }
                ]
            },
        )
        """

        Validator(str).validate(agent_id, "agent_id")

        resolved_config = self._get_resolved_config(
            self._create_config, request_options
        )

        request_body = build_request_model(
            BodyCreateOrUpdateDeploymentsV1ConvaiAgentsAgentIdDeploymentsPost,
            deployment_request=deployment_request,
        )
        Validator(
            BodyCreateOrUpdateDeploymentsV1ConvaiAgentsAgentIdDeploymentsPost
        ).validate(request_body, "request_body")
        serialized_request = (
            Serializer(
                f"{self._resolve_base_url(resolved_config) or ElevenLabsEnvironment.DEFAULT.url}/v1/convai/agents/{{agent_id}}/deployments",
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
            AgentDeploymentResponse,
            (
                None
                if response in (b"", "")
                else (
                    AgentDeploymentResponse.model_validate(response)
                    if should_validate_response(resolved_config)
                    else construct_lenient(AgentDeploymentResponse, response)
                )
            ),
        )


class RawDeploymentsClient:
    """
    Raw-response client for DeploymentsClient.

    Each method delegates to the matching :class:`DeploymentsClient` method and wraps the result in
    an ``HttpResponse[T]`` so callers can read ``.data`` alongside ``.status_code`` and
    ``.headers``.
    """

    def __init__(self, client: DeploymentsClient):
        self._client = client
        self._client_wrapper = client._client_wrapper

    def list(
        self,
        agent_id: str,
        *,
        page: Union[int, None] = SENTINEL,
        page_size: Union[int, None] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[ListResponseAgentDeploymentHistoryItem]:
        data = DeploymentsClient.list(
            self._client,
            agent_id,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {"page": page, "page_size": page_size}.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)

    def create(
        self,
        agent_id: str,
        *,
        deployment_request: AgentDeploymentRequest,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[AgentDeploymentResponse]:
        data = DeploymentsClient.create(
            self._client,
            agent_id,
            deployment_request=deployment_request,
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)


class AsyncDeploymentsClient(DeploymentsClient):
    """
    Async wrapper for DeploymentsClient. Mirrors the sync client's endpoints (awaitable) and, for a
    resource with sub-resources, its lazy child accessors (returning the async child clients).
    """

    @property
    def with_raw_response(self) -> "AsyncRawDeploymentsClient":  # type: ignore[override]
        """
        Returns an async raw-response client whose methods mirror this resource but return
        ``HttpResponse[T]`` (parsed body plus the raw status code and headers).
        """
        return AsyncRawDeploymentsClient(self)

    def list(  # type: ignore[override]
        self,
        agent_id: str,
        *,
        page: Union[int, None] = SENTINEL,
        page_size: Union[int, None] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> Awaitable[ListResponseAgentDeploymentHistoryItem]:
        """
        List the traffic split history of an agent, newest first

        Parameters
        ----------
        agent_id : str
            The id of an agent. This is returned on agent creation.

        page : typing.Optional[int]
            Page number, starting at 1

        page_size : typing.Optional[int]
            How many results at most should be returned

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ListResponseAgentDeploymentHistoryItem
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
            await client.agents.deployments.list(
                agent_id="agent_3701k3ttaq12ewp8b7qv5rfyszkz",
                page=1,
                page_size=30,
            )


        asyncio.run(main())
        """
        return to_async(super().list)(
            agent_id,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {"page": page, "page_size": page_size}.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )

    def create(  # type: ignore[override]
        self,
        agent_id: str,
        *,
        deployment_request: AgentDeploymentRequest,
        request_options: Optional[RequestOptions] = None,
    ) -> Awaitable[AgentDeploymentResponse]:
        """
        Create a new deployment for an agent

        Parameters
        ----------
        agent_id : str
            The id of an agent. This is returned on agent creation.

        deployment_request : AgentDeploymentRequest

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AgentDeploymentResponse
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
            await client.agents.deployments.create(
                agent_id="agent_3701k3ttaq12ewp8b7qv5rfyszkz",
                deployment_request={
                    "requests": [
                        {
                            "branch_id": "agtbrch_8901k4t9z5defmb8vh3e9361y7nj",
                            "deployment_strategy": {
                                "traffic_percentage": 0.5
                            }
                        }
                    ]
                },
            )


        asyncio.run(main())
        """
        return to_async(super().create)(
            agent_id,
            deployment_request=deployment_request,
            request_options=request_options,
        )


class AsyncRawDeploymentsClient:
    """
    Async raw-response client for AsyncDeploymentsClient.
    """

    def __init__(self, client: AsyncDeploymentsClient):
        self._client = client
        self._client_wrapper = client._client_wrapper

    async def list(
        self,
        agent_id: str,
        *,
        page: Union[int, None] = SENTINEL,
        page_size: Union[int, None] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[ListResponseAgentDeploymentHistoryItem]:
        data = await AsyncDeploymentsClient.list(
            self._client,
            agent_id,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {"page": page, "page_size": page_size}.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)

    async def create(
        self,
        agent_id: str,
        *,
        deployment_request: AgentDeploymentRequest,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[AgentDeploymentResponse]:
        data = await AsyncDeploymentsClient.create(
            self._client,
            agent_id,
            deployment_request=deployment_request,
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)
