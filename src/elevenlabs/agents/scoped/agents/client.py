from typing import Any, Optional, cast as _typing_cast, List, Union
from ....services.utils.validator import Validator
from ....services.utils.base_service import BaseService
from ....types.utils.sentinel import SENTINEL
from ....types.utils.cast_models import cast_models
from ....types.utils.base_model import construct_lenient
from ....types.utils.base_model import build_request_model
from ....types import (
    BodyPatchAgentScopedRoute,
    BodyPatchAgentScopedRouteProcedures,
    HttpValidationError,
    PermittedGetAgentResponseModel,
)
from ....net.transport.serializer import Serializer
from ....net.transport.http_response import HttpResponse
from ....net.sdk_config import should_validate_response
from ....net.sdk_config import SdkConfig
from ....net.environment.environment import ElevenLabsEnvironment
from ....core.request_options import RequestOptions
from ....services.async_.utils.to_async import to_async
from typing import Awaitable
from typing import Union
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from .llm_usage.client import (
        LlmUsageClient as _LlmUsageClient,
        AsyncLlmUsageClient as _AsyncLlmUsageClient,
    )
    from .branches.client import (
        BranchesClient as _BranchesClient,
        AsyncBranchesClient as _AsyncBranchesClient,
    )
    from .drafts.client import (
        DraftsClient as _DraftsClient,
        AsyncDraftsClient as _AsyncDraftsClient,
    )


class AgentsClient(BaseService):
    """
    Fern-style resource client for AgentsClient.
    Exposes this resource's endpoints and, when the resource has sub-resources, lazy
    accessors to its child clients (`client.<parent>.<child>.method(...)`).
    Inherits authentication, base-url and request handling from BaseService.
    """

    def __init__(self, *args, **kwargs):
        """Initialize the resource client, its child clients and method-level configs."""
        super().__init__(*args, **kwargs)
        self._raw_client = self.with_raw_response
        self._llm_usage: Any = None
        self._branches: Any = None
        self._drafts: Any = None
        self._get_config: SdkConfig = {}
        self._update_config: SdkConfig = {}

    @property
    def llm_usage(self) -> "_LlmUsageClient":
        """Lazily construct and return the llm_usage sub-resource client."""
        if self._llm_usage is None:
            from .llm_usage.client import LlmUsageClient

            _child = LlmUsageClient(base_url=self.base_url)
            _child._default_headers = self._default_headers.copy()
            _child._global_headers = self._global_headers
            _child._timeout = self._timeout
            _child._service_config = self._service_config
            _child._update_request_handler()
            self._llm_usage = _child
        return self._llm_usage

    @property
    def branches(self) -> "_BranchesClient":
        """Lazily construct and return the branches sub-resource client."""
        if self._branches is None:
            from .branches.client import BranchesClient

            _child = BranchesClient(base_url=self.base_url)
            _child._default_headers = self._default_headers.copy()
            _child._global_headers = self._global_headers
            _child._timeout = self._timeout
            _child._service_config = self._service_config
            _child._update_request_handler()
            self._branches = _child
        return self._branches

    @property
    def drafts(self) -> "_DraftsClient":
        """Lazily construct and return the drafts sub-resource client."""
        if self._drafts is None:
            from .drafts.client import DraftsClient

            _child = DraftsClient(base_url=self.base_url)
            _child._default_headers = self._default_headers.copy()
            _child._global_headers = self._global_headers
            _child._timeout = self._timeout
            _child._service_config = self._service_config
            _child._update_request_handler()
            self._drafts = _child
        return self._drafts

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
        if self._llm_usage is not None:
            self._llm_usage.set_base_url(base_url)
        if self._branches is not None:
            self._branches.set_base_url(base_url)
        if self._drafts is not None:
            self._drafts.set_base_url(base_url)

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
        if self._llm_usage is not None:
            self._llm_usage.set_config(config)
        if self._branches is not None:
            self._branches.set_config(config)
        if self._drafts is not None:
            self._drafts.set_config(config)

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
        if self._llm_usage is not None:
            self._llm_usage.set_timeout(timeout)
        if self._branches is not None:
            self._branches.set_timeout(timeout)
        if self._drafts is not None:
            self._drafts.set_timeout(timeout)

        return self

    def set_get_config(self, config: SdkConfig):
        """
        Sets method-level configuration for get.

        :param SdkConfig config: Configuration dictionary to override service-level defaults.
        :return: The service instance for method chaining.
        """
        self._get_config = config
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
    def with_raw_response(self) -> "RawAgentsClient":
        """
        Returns a raw-response client whose methods mirror this resource but return
        ``HttpResponse[T]`` (parsed body plus the raw status code and headers) instead of
        the bare deserialized body.
        """
        return RawAgentsClient(self)

    @cast_models
    def get(
        self,
        agent_id: str,
        *,
        version_id: Union[str, None] = SENTINEL,
        branch_id: Union[str, None] = SENTINEL,
        include_procedure_generated_workflow_elements: Union[bool, None] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> PermittedGetAgentResponseModel:
        """
        Retrieve the permitted parts of an agent config. Fields the caller lacks permission to view are replaced by withheld markers.

        Parameters
        ----------
        agent_id : str
            The id of an agent. This is returned on agent creation.

        version_id : typing.Optional[str]
            The ID of the agent version to use

        branch_id : typing.Optional[str]
            The ID of the branch to use

        include_procedure_generated_workflow_elements : typing.Optional[bool]
            Whether to include the workflow nodes and edges generated from structured procedures. When false, the workflow contains only authored elements.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PermittedGetAgentResponseModel
            Successful Response

        Examples
        --------
        from elevenlabs import ElevenLabs
        from elevenlabs.environment import ElevenLabsEnvironment

        client = ElevenLabs(
            environment=ElevenLabsEnvironment.PRODUCTION,
        )
        client.agents.scoped.agents.get(
            agent_id="agent_3701k3ttaq12ewp8b7qv5rfyszkz",
            version_id="version_id",
            branch_id="branch_id",
            include_procedure_generated_workflow_elements=True,
        )
        """

        Validator(str).validate(agent_id, "agent_id")
        Validator(str).is_optional().is_nullable().validate(version_id, "version_id")
        Validator(str).is_optional().is_nullable().validate(branch_id, "branch_id")
        Validator(bool).is_optional().is_nullable().validate(
            include_procedure_generated_workflow_elements,
            "include_procedure_generated_workflow_elements",
        )

        resolved_config = self._get_resolved_config(self._get_config, request_options)

        serialized_request = (
            Serializer(
                f"{self._resolve_base_url(resolved_config) or ElevenLabsEnvironment.DEFAULT.url}/v1/convai/scoped/agents/{{agent_id}}",
                [],
                resolved_config,
            )
            .add_header("xi-api-key", self._global_headers.get("xi-api-key"))
            .add_path("agent_id", agent_id)
            .add_query("version_id", version_id)
            .add_query("branch_id", branch_id)
            .add_query(
                "include_procedure_generated_workflow_elements",
                include_procedure_generated_workflow_elements,
            )
            .serialize()
            .set_method("GET")
        )

        response, status, _ = self.send_request(serialized_request)
        return _typing_cast(
            PermittedGetAgentResponseModel,
            (
                None
                if response in (b"", "")
                else (
                    PermittedGetAgentResponseModel.model_validate(response)
                    if should_validate_response(resolved_config)
                    else construct_lenient(PermittedGetAgentResponseModel, response)
                )
            ),
        )

    @cast_models
    def update(
        self,
        agent_id: str,
        *,
        conversation_config: Union[dict, None] = SENTINEL,
        platform_settings: Union[dict, None] = SENTINEL,
        workflow: Union[dict, None] = SENTINEL,
        name: Union[str, None] = SENTINEL,
        tags: Union[List[str], None] = SENTINEL,
        version_description: Union[str, None] = SENTINEL,
        procedures: Union[BodyPatchAgentScopedRouteProcedures, None] = SENTINEL,
        branch_id: Union[str, None] = SENTINEL,
        include_procedure_generated_workflow_elements: Union[bool, None] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> PermittedGetAgentResponseModel:
        """
        Patch an agent while retaining values represented by withheld markers

        Parameters
        ----------
        agent_id : str
            The id of an agent. This is returned on agent creation.

        conversation_config : typing.Optional[typing.Dict[str, typing.Optional[typing.Any]]]
            Conversation configuration for an agent

        platform_settings : typing.Optional[typing.Dict[str, typing.Optional[typing.Any]]]
            Platform settings for the agent are all settings that aren't related to the conversation orchestration and content.

        workflow : typing.Optional[typing.Dict[str, typing.Optional[typing.Any]]]
            Workflow for the agent. This is used to define the flow of the conversation and how the agent interacts with tools.

        name : typing.Optional[str]
            A name to make the agent easier to find

        tags : typing.Optional[typing.Sequence[str]]
            Tags to help classify and filter the agent

        version_description : typing.Optional[str]
            Description for this version when publishing changes (only applicable for versioned agents)

        procedures : typing.Optional[BodyPatchAgentScopedRouteProcedures]
            Procedure versions to publish, keyed by procedure_id. When provided, this map replaces the procedures from the current draft or branch tip. When omitted or null, unpublished procedure edits are used if present; otherwise, the branch tip's procedures are retained. Pass an empty object to remove all procedures. A withheld marker keeps the branch tip's procedures and ignores unpublished procedure edits.

        branch_id : typing.Optional[str]
            The ID of the branch to use

        include_procedure_generated_workflow_elements : typing.Optional[bool]
            Whether to include the workflow nodes and edges generated from structured procedures. When false, the workflow contains only authored elements.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PermittedGetAgentResponseModel
            Successful Response

        Examples
        --------
        from elevenlabs import ElevenLabs
        from elevenlabs.environment import ElevenLabsEnvironment

        client = ElevenLabs(
            environment=ElevenLabsEnvironment.PRODUCTION,
        )
        client.agents.scoped.agents.update(
            agent_id="agent_3701k3ttaq12ewp8b7qv5rfyszkz",
            branch_id="branch_id",
            include_procedure_generated_workflow_elements=True,
        )
        """

        Validator(str).validate(agent_id, "agent_id")
        Validator(str).is_optional().is_nullable().validate(branch_id, "branch_id")
        Validator(bool).is_optional().is_nullable().validate(
            include_procedure_generated_workflow_elements,
            "include_procedure_generated_workflow_elements",
        )

        resolved_config = self._get_resolved_config(
            self._update_config, request_options
        )

        request_body = build_request_model(
            BodyPatchAgentScopedRoute,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "conversation_config": conversation_config,
                        "platform_settings": platform_settings,
                        "workflow": workflow,
                        "name": name,
                        "tags": tags,
                        "version_description": version_description,
                        "procedures": procedures,
                    }.items()
                    if v is not SENTINEL
                }
            ),
        )
        Validator(BodyPatchAgentScopedRoute).is_optional().validate(
            request_body, "request_body"
        )
        serialized_request = (
            Serializer(
                f"{self._resolve_base_url(resolved_config) or ElevenLabsEnvironment.DEFAULT.url}/v1/convai/scoped/agents/{{agent_id}}",
                [],
                resolved_config,
            )
            .add_header("xi-api-key", self._global_headers.get("xi-api-key"))
            .add_path("agent_id", agent_id)
            .add_query("branch_id", branch_id)
            .add_query(
                "include_procedure_generated_workflow_elements",
                include_procedure_generated_workflow_elements,
            )
            .serialize()
            .set_method("PATCH")
            .set_body(request_body)
        )

        response, status, _ = self.send_request(serialized_request)
        return _typing_cast(
            PermittedGetAgentResponseModel,
            (
                None
                if response in (b"", "")
                else (
                    PermittedGetAgentResponseModel.model_validate(response)
                    if should_validate_response(resolved_config)
                    else construct_lenient(PermittedGetAgentResponseModel, response)
                )
            ),
        )


class RawAgentsClient:
    """
    Raw-response client for AgentsClient.

    Each method delegates to the matching :class:`AgentsClient` method and wraps the result in
    an ``HttpResponse[T]`` so callers can read ``.data`` alongside ``.status_code`` and
    ``.headers``.
    """

    def __init__(self, client: AgentsClient):
        self._client = client
        self._client_wrapper = client._client_wrapper

    def get(
        self,
        agent_id: str,
        *,
        version_id: Union[str, None] = SENTINEL,
        branch_id: Union[str, None] = SENTINEL,
        include_procedure_generated_workflow_elements: Union[bool, None] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[PermittedGetAgentResponseModel]:
        data = AgentsClient.get(
            self._client,
            agent_id,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "version_id": version_id,
                        "branch_id": branch_id,
                        "include_procedure_generated_workflow_elements": include_procedure_generated_workflow_elements,
                    }.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)

    def update(
        self,
        agent_id: str,
        *,
        conversation_config: Union[dict, None] = SENTINEL,
        platform_settings: Union[dict, None] = SENTINEL,
        workflow: Union[dict, None] = SENTINEL,
        name: Union[str, None] = SENTINEL,
        tags: Union[List[str], None] = SENTINEL,
        version_description: Union[str, None] = SENTINEL,
        procedures: Union[BodyPatchAgentScopedRouteProcedures, None] = SENTINEL,
        branch_id: Union[str, None] = SENTINEL,
        include_procedure_generated_workflow_elements: Union[bool, None] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[PermittedGetAgentResponseModel]:
        data = AgentsClient.update(
            self._client,
            agent_id,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "conversation_config": conversation_config,
                        "platform_settings": platform_settings,
                        "workflow": workflow,
                        "name": name,
                        "tags": tags,
                        "version_description": version_description,
                        "procedures": procedures,
                        "branch_id": branch_id,
                        "include_procedure_generated_workflow_elements": include_procedure_generated_workflow_elements,
                    }.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)


class AsyncAgentsClient(AgentsClient):
    """
    Async wrapper for AgentsClient. Mirrors the sync client's endpoints (awaitable) and, for a
    resource with sub-resources, its lazy child accessors (returning the async child clients).
    """

    @property
    def llm_usage(self) -> "_AsyncLlmUsageClient":
        """Lazily construct and return the async llm_usage sub-resource client."""
        if self._llm_usage is None:
            from .llm_usage.client import AsyncLlmUsageClient

            _child = AsyncLlmUsageClient(base_url=self.base_url)
            _child._default_headers = self._default_headers.copy()
            _child._global_headers = self._global_headers
            _child._timeout = self._timeout
            _child._service_config = self._service_config
            _child._update_request_handler()
            self._llm_usage = _child
        return self._llm_usage

    @property
    def branches(self) -> "_AsyncBranchesClient":
        """Lazily construct and return the async branches sub-resource client."""
        if self._branches is None:
            from .branches.client import AsyncBranchesClient

            _child = AsyncBranchesClient(base_url=self.base_url)
            _child._default_headers = self._default_headers.copy()
            _child._global_headers = self._global_headers
            _child._timeout = self._timeout
            _child._service_config = self._service_config
            _child._update_request_handler()
            self._branches = _child
        return self._branches

    @property
    def drafts(self) -> "_AsyncDraftsClient":
        """Lazily construct and return the async drafts sub-resource client."""
        if self._drafts is None:
            from .drafts.client import AsyncDraftsClient

            _child = AsyncDraftsClient(base_url=self.base_url)
            _child._default_headers = self._default_headers.copy()
            _child._global_headers = self._global_headers
            _child._timeout = self._timeout
            _child._service_config = self._service_config
            _child._update_request_handler()
            self._drafts = _child
        return self._drafts

    @property
    def with_raw_response(self) -> "AsyncRawAgentsClient":  # type: ignore[override]
        """
        Returns an async raw-response client whose methods mirror this resource but return
        ``HttpResponse[T]`` (parsed body plus the raw status code and headers).
        """
        return AsyncRawAgentsClient(self)

    def get(  # type: ignore[override]
        self,
        agent_id: str,
        *,
        version_id: Union[str, None] = SENTINEL,
        branch_id: Union[str, None] = SENTINEL,
        include_procedure_generated_workflow_elements: Union[bool, None] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> Awaitable[PermittedGetAgentResponseModel]:
        """
        Retrieve the permitted parts of an agent config. Fields the caller lacks permission to view are replaced by withheld markers.

        Parameters
        ----------
        agent_id : str
            The id of an agent. This is returned on agent creation.

        version_id : typing.Optional[str]
            The ID of the agent version to use

        branch_id : typing.Optional[str]
            The ID of the branch to use

        include_procedure_generated_workflow_elements : typing.Optional[bool]
            Whether to include the workflow nodes and edges generated from structured procedures. When false, the workflow contains only authored elements.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PermittedGetAgentResponseModel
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
            await client.agents.scoped.agents.get(
                agent_id="agent_3701k3ttaq12ewp8b7qv5rfyszkz",
                version_id="version_id",
                branch_id="branch_id",
                include_procedure_generated_workflow_elements=True,
            )


        asyncio.run(main())
        """
        return to_async(super().get)(
            agent_id,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "version_id": version_id,
                        "branch_id": branch_id,
                        "include_procedure_generated_workflow_elements": include_procedure_generated_workflow_elements,
                    }.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )

    def update(  # type: ignore[override]
        self,
        agent_id: str,
        *,
        conversation_config: Union[dict, None] = SENTINEL,
        platform_settings: Union[dict, None] = SENTINEL,
        workflow: Union[dict, None] = SENTINEL,
        name: Union[str, None] = SENTINEL,
        tags: Union[List[str], None] = SENTINEL,
        version_description: Union[str, None] = SENTINEL,
        procedures: Union[BodyPatchAgentScopedRouteProcedures, None] = SENTINEL,
        branch_id: Union[str, None] = SENTINEL,
        include_procedure_generated_workflow_elements: Union[bool, None] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> Awaitable[PermittedGetAgentResponseModel]:
        """
        Patch an agent while retaining values represented by withheld markers

        Parameters
        ----------
        agent_id : str
            The id of an agent. This is returned on agent creation.

        conversation_config : typing.Optional[typing.Dict[str, typing.Optional[typing.Any]]]
            Conversation configuration for an agent

        platform_settings : typing.Optional[typing.Dict[str, typing.Optional[typing.Any]]]
            Platform settings for the agent are all settings that aren't related to the conversation orchestration and content.

        workflow : typing.Optional[typing.Dict[str, typing.Optional[typing.Any]]]
            Workflow for the agent. This is used to define the flow of the conversation and how the agent interacts with tools.

        name : typing.Optional[str]
            A name to make the agent easier to find

        tags : typing.Optional[typing.Sequence[str]]
            Tags to help classify and filter the agent

        version_description : typing.Optional[str]
            Description for this version when publishing changes (only applicable for versioned agents)

        procedures : typing.Optional[BodyPatchAgentScopedRouteProcedures]
            Procedure versions to publish, keyed by procedure_id. When provided, this map replaces the procedures from the current draft or branch tip. When omitted or null, unpublished procedure edits are used if present; otherwise, the branch tip's procedures are retained. Pass an empty object to remove all procedures. A withheld marker keeps the branch tip's procedures and ignores unpublished procedure edits.

        branch_id : typing.Optional[str]
            The ID of the branch to use

        include_procedure_generated_workflow_elements : typing.Optional[bool]
            Whether to include the workflow nodes and edges generated from structured procedures. When false, the workflow contains only authored elements.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PermittedGetAgentResponseModel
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
            await client.agents.scoped.agents.update(
                agent_id="agent_3701k3ttaq12ewp8b7qv5rfyszkz",
                branch_id="branch_id",
                include_procedure_generated_workflow_elements=True,
            )


        asyncio.run(main())
        """
        return to_async(super().update)(
            agent_id,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "conversation_config": conversation_config,
                        "platform_settings": platform_settings,
                        "workflow": workflow,
                        "name": name,
                        "tags": tags,
                        "version_description": version_description,
                        "procedures": procedures,
                        "branch_id": branch_id,
                        "include_procedure_generated_workflow_elements": include_procedure_generated_workflow_elements,
                    }.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )


class AsyncRawAgentsClient:
    """
    Async raw-response client for AsyncAgentsClient.
    """

    def __init__(self, client: AsyncAgentsClient):
        self._client = client
        self._client_wrapper = client._client_wrapper

    async def get(
        self,
        agent_id: str,
        *,
        version_id: Union[str, None] = SENTINEL,
        branch_id: Union[str, None] = SENTINEL,
        include_procedure_generated_workflow_elements: Union[bool, None] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[PermittedGetAgentResponseModel]:
        data = await AsyncAgentsClient.get(
            self._client,
            agent_id,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "version_id": version_id,
                        "branch_id": branch_id,
                        "include_procedure_generated_workflow_elements": include_procedure_generated_workflow_elements,
                    }.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)

    async def update(
        self,
        agent_id: str,
        *,
        conversation_config: Union[dict, None] = SENTINEL,
        platform_settings: Union[dict, None] = SENTINEL,
        workflow: Union[dict, None] = SENTINEL,
        name: Union[str, None] = SENTINEL,
        tags: Union[List[str], None] = SENTINEL,
        version_description: Union[str, None] = SENTINEL,
        procedures: Union[BodyPatchAgentScopedRouteProcedures, None] = SENTINEL,
        branch_id: Union[str, None] = SENTINEL,
        include_procedure_generated_workflow_elements: Union[bool, None] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[PermittedGetAgentResponseModel]:
        data = await AsyncAgentsClient.update(
            self._client,
            agent_id,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "conversation_config": conversation_config,
                        "platform_settings": platform_settings,
                        "workflow": workflow,
                        "name": name,
                        "tags": tags,
                        "version_description": version_description,
                        "procedures": procedures,
                        "branch_id": branch_id,
                        "include_procedure_generated_workflow_elements": include_procedure_generated_workflow_elements,
                    }.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)
