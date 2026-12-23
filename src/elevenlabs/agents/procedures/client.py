from typing import Any, Optional, cast as _typing_cast, Union
from ...services.utils.validator import Validator
from ...services.utils.base_service import BaseService
from ...types.utils.sentinel import SENTINEL
from ...types.utils.cast_models import cast_models
from ...types.utils.base_model import construct_lenient
from ...types.utils.base_model import build_request_model
from ...types import (
    CompileProceduresResponseModel,
    CompileProceduresValidationErrorResponseModel,
    CreateProcedureRequestModel,
    CreateProcedureResponseModel,
    HttpValidationError,
    ListProceduresResponseModel,
    ProcedureAtVersionResponseModel,
    ProcedureDraftResponseModel,
    ProcedureVisibilityInput,
    UpdateProcedureVisibilityRequestModel,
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
    from .drafts.client import (
        DraftsClient as _DraftsClient,
        AsyncDraftsClient as _AsyncDraftsClient,
    )


class ProceduresClient(BaseService):
    """
    Fern-style resource client for ProceduresClient.
    Exposes this resource's endpoints and, when the resource has sub-resources, lazy
    accessors to its child clients (`client.<parent>.<child>.method(...)`).
    Inherits authentication, base-url and request handling from BaseService.
    """

    def __init__(self, *args, **kwargs):
        """Initialize the resource client, its child clients and method-level configs."""
        super().__init__(*args, **kwargs)
        self._raw_client = self.with_raw_response
        self._drafts: Any = None
        self._list_config: SdkConfig = {}
        self._create_config: SdkConfig = {}
        self._compile_config: SdkConfig = {}
        self._get_config: SdkConfig = {}
        self._remove_config: SdkConfig = {}
        self._update_visibility_config: SdkConfig = {}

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
        if self._drafts is not None:
            self._drafts.set_timeout(timeout)

        return self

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

    def set_compile_config(self, config: SdkConfig):
        """
        Sets method-level configuration for compile.

        :param SdkConfig config: Configuration dictionary to override service-level defaults.
        :return: The service instance for method chaining.
        """
        self._compile_config = config
        return self

    def set_get_config(self, config: SdkConfig):
        """
        Sets method-level configuration for get.

        :param SdkConfig config: Configuration dictionary to override service-level defaults.
        :return: The service instance for method chaining.
        """
        self._get_config = config
        return self

    def set_remove_config(self, config: SdkConfig):
        """
        Sets method-level configuration for remove.

        :param SdkConfig config: Configuration dictionary to override service-level defaults.
        :return: The service instance for method chaining.
        """
        self._remove_config = config
        return self

    def set_update_visibility_config(self, config: SdkConfig):
        """
        Sets method-level configuration for update_visibility.

        :param SdkConfig config: Configuration dictionary to override service-level defaults.
        :return: The service instance for method chaining.
        """
        self._update_visibility_config = config
        return self

    @property
    def with_raw_response(self) -> "RawProceduresClient":
        """
        Returns a raw-response client whose methods mirror this resource but return
        ``HttpResponse[T]`` (parsed body plus the raw status code and headers) instead of
        the bare deserialized body.
        """
        return RawProceduresClient(self)

    @cast_models
    def list(
        self,
        agent_id: str,
        branch_id: str,
        *,
        agent_version_id: Union[str, None] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> ListProceduresResponseModel:
        """
        List the procedures attached to this agent branch. By default, unpublished drafts take precedence over the latest committed version. Pass agent_version_id to list a published snapshot instead. has_draft is true when a procedure has unpublished draft changes on this branch. Procedure content is not included; use Get Procedure to read a procedure's body.

        Parameters
        ----------
        agent_id : str
            Agent ID to get the procedure draft from

        branch_id : str
            Branch ID to get the procedure draft from

        agent_version_id : typing.Optional[str]
            The agent version ID to retrieve the procedure for.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ListProceduresResponseModel
            Successful Response

        Examples
        --------
        from elevenlabs import ElevenLabs
        from elevenlabs.environment import ElevenLabsEnvironment

        client = ElevenLabs(
            environment=ElevenLabsEnvironment.PRODUCTION,
        )
        client.agents.procedures.list(
            agent_id="agent_3701k3ttaq12ewp8b7qv5rfyszkz",
            branch_id="agtbranch_0901k4aafjxxfxt93gd841r7tv5t",
            agent_version_id="agent_version_id",
        )
        """

        Validator(str).validate(agent_id, "agent_id")
        Validator(str).validate(branch_id, "branch_id")
        Validator(str).is_optional().is_nullable().validate(
            agent_version_id, "agent_version_id"
        )

        resolved_config = self._get_resolved_config(self._list_config, request_options)

        serialized_request = (
            Serializer(
                f"{self._resolve_base_url(resolved_config) or ElevenLabsEnvironment.DEFAULT.url}/v1/convai/agents/{{agent_id}}/branches/{{branch_id}}/procedures",
                [],
                resolved_config,
            )
            .add_header("xi-api-key", self._global_headers.get("xi-api-key"))
            .add_path("agent_id", agent_id)
            .add_path("branch_id", branch_id)
            .add_query("agent_version_id", agent_version_id)
            .serialize()
            .set_method("GET")
        )

        response, status, _ = self.send_request(serialized_request)
        return _typing_cast(
            ListProceduresResponseModel,
            (
                None
                if response in (b"", "")
                else (
                    ListProceduresResponseModel.model_validate(response)
                    if should_validate_response(resolved_config)
                    else construct_lenient(ListProceduresResponseModel, response)
                )
            ),
        )

    @cast_models
    def create(
        self,
        agent_id: str,
        branch_id: str,
        *,
        request: Optional[CreateProcedureRequestModel] = None,
        request_options: Optional[RequestOptions] = None,
    ) -> CreateProcedureResponseModel:
        """
        Create a new procedure for the agent on a branch.

        Parameters
        ----------
        agent_id : str
            Agent ID to get the procedure draft from

        branch_id : str
            Branch ID to get the procedure draft from

        request : typing.Optional[CreateProcedureRequestModel]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CreateProcedureResponseModel
            Successful Response

        Examples
        --------
        from elevenlabs import ElevenLabs
        from elevenlabs.environment import ElevenLabsEnvironment
        from elevenlabs.types import CreateProcedureRequestModel

        client = ElevenLabs(
            environment=ElevenLabsEnvironment.PRODUCTION,
        )
        client.agents.procedures.create(
            agent_id="agent_3701k3ttaq12ewp8b7qv5rfyszkz",
            branch_id="agtbranch_0901k4aafjxxfxt93gd841r7tv5t",
            request=CreateProcedureRequestModel(

            ),
        )
        """

        Validator(str).validate(agent_id, "agent_id")
        Validator(str).validate(branch_id, "branch_id")

        resolved_config = self._get_resolved_config(
            self._create_config, request_options
        )

        request_body = request
        Validator(CreateProcedureRequestModel).is_optional().is_nullable().validate(
            request_body, "request_body"
        )
        serialized_request = (
            Serializer(
                f"{self._resolve_base_url(resolved_config) or ElevenLabsEnvironment.DEFAULT.url}/v1/convai/agents/{{agent_id}}/branches/{{branch_id}}/procedures",
                [],
                resolved_config,
            )
            .add_header("xi-api-key", self._global_headers.get("xi-api-key"))
            .add_path("agent_id", agent_id)
            .add_path("branch_id", branch_id)
            .serialize()
            .set_method("POST")
            .set_body(request_body)
        )

        response, status, _ = self.send_request(serialized_request)
        return _typing_cast(
            CreateProcedureResponseModel,
            (
                None
                if response in (b"", "")
                else (
                    CreateProcedureResponseModel.model_validate(response)
                    if should_validate_response(resolved_config)
                    else construct_lenient(CreateProcedureResponseModel, response)
                )
            ),
        )

    @cast_models
    def compile(
        self,
        agent_id: str,
        branch_id: str,
        *,
        request_options: Optional[RequestOptions] = None,
    ) -> CompileProceduresResponseModel:
        """
        Legacy. Do not use. Saving an agent draft (`POST /v1/convai/agents/{agent_id}/drafts`) and publishing an agent (`PATCH /v1/convai/agents/{agent_id}`) compile structured procedures into workflow nodes and edges, save the compiled workflow with the draft or version, and return validation errors, so a separate compile call is no longer needed. This endpoint remains available for the time being so existing callers do not break, as a dry-run that compiles the current procedure drafts into a workflow without persisting anything. It will eventually be deprecated.

        Parameters
        ----------
        agent_id : str
            Agent ID to get the procedure draft from

        branch_id : str
            Branch ID to get the procedure draft from

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CompileProceduresResponseModel
            Successful Response

        Examples
        --------
        from elevenlabs import ElevenLabs
        from elevenlabs.environment import ElevenLabsEnvironment

        client = ElevenLabs(
            environment=ElevenLabsEnvironment.PRODUCTION,
        )
        client.agents.procedures.compile(
            agent_id="agent_3701k3ttaq12ewp8b7qv5rfyszkz",
            branch_id="agtbranch_0901k4aafjxxfxt93gd841r7tv5t",
        )
        """

        Validator(str).validate(agent_id, "agent_id")
        Validator(str).validate(branch_id, "branch_id")

        resolved_config = self._get_resolved_config(
            self._compile_config, request_options
        )

        serialized_request = (
            Serializer(
                f"{self._resolve_base_url(resolved_config) or ElevenLabsEnvironment.DEFAULT.url}/v1/convai/agents/{{agent_id}}/branches/{{branch_id}}/procedures/compile",
                [],
                resolved_config,
            )
            .add_header("xi-api-key", self._global_headers.get("xi-api-key"))
            .add_path("agent_id", agent_id)
            .add_path("branch_id", branch_id)
            .serialize()
            .set_method("POST")
        )

        response, status, _ = self.send_request(serialized_request)
        return _typing_cast(
            CompileProceduresResponseModel,
            (
                None
                if response in (b"", "")
                else (
                    CompileProceduresResponseModel.model_validate(response)
                    if should_validate_response(resolved_config)
                    else construct_lenient(CompileProceduresResponseModel, response)
                )
            ),
        )

    @cast_models
    def get(
        self,
        agent_id: str,
        branch_id: str,
        procedure_id: str,
        *,
        version_id: Union[str, None] = SENTINEL,
        agent_version_id: Union[str, None] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> ProcedureAtVersionResponseModel:
        """
        Retrieve a procedure at a specific version or the current branch HEAD.

        Parameters
        ----------
        agent_id : str
            Agent ID to get the procedure draft from

        branch_id : str
            Branch ID to get the procedure draft from

        procedure_id : str
            The procedure ID

        version_id : typing.Optional[str]
            The version ID to retrieve. If omitted, returns the version at branch HEAD.

        agent_version_id : typing.Optional[str]
            The agent version ID to retrieve the procedure for.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ProcedureAtVersionResponseModel
            Successful Response

        Examples
        --------
        from elevenlabs import ElevenLabs
        from elevenlabs.environment import ElevenLabsEnvironment

        client = ElevenLabs(
            environment=ElevenLabsEnvironment.PRODUCTION,
        )
        client.agents.procedures.get(
            agent_id="agent_3701k3ttaq12ewp8b7qv5rfyszkz",
            branch_id="agtbranch_0901k4aafjxxfxt93gd841r7tv5t",
            procedure_id="agtprc_6qbpwdq8n01bxhk44bgjy6f10ck3",
            version_id="version_id",
            agent_version_id="agent_version_id",
        )
        """

        Validator(str).validate(agent_id, "agent_id")
        Validator(str).validate(branch_id, "branch_id")
        Validator(str).validate(procedure_id, "procedure_id")
        Validator(str).is_optional().is_nullable().validate(version_id, "version_id")
        Validator(str).is_optional().is_nullable().validate(
            agent_version_id, "agent_version_id"
        )

        resolved_config = self._get_resolved_config(self._get_config, request_options)

        serialized_request = (
            Serializer(
                f"{self._resolve_base_url(resolved_config) or ElevenLabsEnvironment.DEFAULT.url}/v1/convai/agents/{{agent_id}}/branches/{{branch_id}}/procedures/{{procedure_id}}",
                [],
                resolved_config,
            )
            .add_header("xi-api-key", self._global_headers.get("xi-api-key"))
            .add_path("agent_id", agent_id)
            .add_path("branch_id", branch_id)
            .add_path("procedure_id", procedure_id)
            .add_query("version_id", version_id)
            .add_query("agent_version_id", agent_version_id)
            .serialize()
            .set_method("GET")
        )

        response, status, _ = self.send_request(serialized_request)
        return _typing_cast(
            ProcedureAtVersionResponseModel,
            (
                None
                if response in (b"", "")
                else (
                    ProcedureAtVersionResponseModel.model_validate(response)
                    if should_validate_response(resolved_config)
                    else construct_lenient(ProcedureAtVersionResponseModel, response)
                )
            ),
        )

    @cast_models
    def remove(
        self,
        agent_id: str,
        branch_id: str,
        procedure_id: str,
        *,
        request_options: Optional[RequestOptions] = None,
    ) -> Any:
        """
        Remove a procedure from the agent's draft working set. Removing a folder cascades to its entire subtree. Rejected if a procedure that stays on the branch still references a removed one.

        Parameters
        ----------
        agent_id : str
            Agent ID to get the procedure draft from

        branch_id : str
            Branch ID to get the procedure draft from

        procedure_id : str
            The procedure ID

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
        client.agents.procedures.remove(
            agent_id="agent_3701k3ttaq12ewp8b7qv5rfyszkz",
            branch_id="agtbranch_0901k4aafjxxfxt93gd841r7tv5t",
            procedure_id="agtprc_6qbpwdq8n01bxhk44bgjy6f10ck3",
        )
        """

        Validator(str).validate(agent_id, "agent_id")
        Validator(str).validate(branch_id, "branch_id")
        Validator(str).validate(procedure_id, "procedure_id")

        resolved_config = self._get_resolved_config(
            self._remove_config, request_options
        )

        serialized_request = (
            Serializer(
                f"{self._resolve_base_url(resolved_config) or ElevenLabsEnvironment.DEFAULT.url}/v1/convai/agents/{{agent_id}}/branches/{{branch_id}}/procedures/{{procedure_id}}",
                [],
                resolved_config,
            )
            .add_header("xi-api-key", self._global_headers.get("xi-api-key"))
            .add_path("agent_id", agent_id)
            .add_path("branch_id", branch_id)
            .add_path("procedure_id", procedure_id)
            .serialize()
            .set_method("DELETE")
        )

        response, status, _ = self.send_request(serialized_request)
        return _typing_cast(Any, response)

    @cast_models
    def update_visibility(
        self,
        agent_id: str,
        branch_id: str,
        procedure_id: str,
        *,
        visibility: ProcedureVisibilityInput,
        request_options: Optional[RequestOptions] = None,
    ) -> ProcedureDraftResponseModel:
        """
        Update or clear the visibility of a procedure draft. This is the condition that controls if a procedure is visible to the agent in its procedure menu.

        Parameters
        ----------
        agent_id : str
            Agent ID to get the procedure draft from

        branch_id : str
            Branch ID to get the procedure draft from

        procedure_id : str
            The procedure ID

        visibility : ProcedureVisibilityInput
            The condition that controls if the procedure is visible to the agent in its procedure menu. Null clears it, so the procedure is always visible.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ProcedureDraftResponseModel
            Successful Response

        Examples
        --------
        from elevenlabs import ElevenLabs
        from elevenlabs.environment import ElevenLabsEnvironment

        client = ElevenLabs(
            environment=ElevenLabsEnvironment.PRODUCTION,
        )
        client.agents.procedures.update_visibility(
            agent_id="agent_3701k3ttaq12ewp8b7qv5rfyszkz",
            branch_id="agtbranch_0901k4aafjxxfxt93gd841r7tv5t",
            procedure_id="agtprc_6qbpwdq8n01bxhk44bgjy6f10ck3",
            visibility={
                "expression": {
                    "value": "value"
                }
            },
        )
        """

        Validator(str).validate(agent_id, "agent_id")
        Validator(str).validate(branch_id, "branch_id")
        Validator(str).validate(procedure_id, "procedure_id")

        resolved_config = self._get_resolved_config(
            self._update_visibility_config, request_options
        )

        request_body = build_request_model(
            UpdateProcedureVisibilityRequestModel, visibility=visibility
        )
        Validator(UpdateProcedureVisibilityRequestModel).validate(
            request_body, "request_body"
        )
        serialized_request = (
            Serializer(
                f"{self._resolve_base_url(resolved_config) or ElevenLabsEnvironment.DEFAULT.url}/v1/convai/agents/{{agent_id}}/branches/{{branch_id}}/procedures/{{procedure_id}}/visibility",
                [],
                resolved_config,
            )
            .add_header("xi-api-key", self._global_headers.get("xi-api-key"))
            .add_path("agent_id", agent_id)
            .add_path("branch_id", branch_id)
            .add_path("procedure_id", procedure_id)
            .serialize()
            .set_method("PATCH")
            .set_body(request_body)
        )

        response, status, _ = self.send_request(serialized_request)
        return _typing_cast(
            ProcedureDraftResponseModel,
            (
                None
                if response in (b"", "")
                else (
                    ProcedureDraftResponseModel.model_validate(response)
                    if should_validate_response(resolved_config)
                    else construct_lenient(ProcedureDraftResponseModel, response)
                )
            ),
        )


class RawProceduresClient:
    """
    Raw-response client for ProceduresClient.

    Each method delegates to the matching :class:`ProceduresClient` method and wraps the result in
    an ``HttpResponse[T]`` so callers can read ``.data`` alongside ``.status_code`` and
    ``.headers``.
    """

    def __init__(self, client: ProceduresClient):
        self._client = client
        self._client_wrapper = client._client_wrapper

    def list(
        self,
        agent_id: str,
        branch_id: str,
        *,
        agent_version_id: Union[str, None] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[ListProceduresResponseModel]:
        data = ProceduresClient.list(
            self._client,
            agent_id,
            branch_id,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {"agent_version_id": agent_version_id}.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)

    def create(
        self,
        agent_id: str,
        branch_id: str,
        *,
        request: Optional[CreateProcedureRequestModel] = None,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[CreateProcedureResponseModel]:
        data = ProceduresClient.create(
            self._client,
            agent_id,
            branch_id,
            request=request,
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)

    def compile(
        self,
        agent_id: str,
        branch_id: str,
        *,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[CompileProceduresResponseModel]:
        data = ProceduresClient.compile(
            self._client, agent_id, branch_id, request_options=request_options
        )
        return HttpResponse(data=data, response=self._client._last_response)

    def get(
        self,
        agent_id: str,
        branch_id: str,
        procedure_id: str,
        *,
        version_id: Union[str, None] = SENTINEL,
        agent_version_id: Union[str, None] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[ProcedureAtVersionResponseModel]:
        data = ProceduresClient.get(
            self._client,
            agent_id,
            branch_id,
            procedure_id,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "version_id": version_id,
                        "agent_version_id": agent_version_id,
                    }.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)

    def remove(
        self,
        agent_id: str,
        branch_id: str,
        procedure_id: str,
        *,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[Any]:
        data = ProceduresClient.remove(
            self._client,
            agent_id,
            branch_id,
            procedure_id,
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)

    def update_visibility(
        self,
        agent_id: str,
        branch_id: str,
        procedure_id: str,
        *,
        visibility: ProcedureVisibilityInput,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[ProcedureDraftResponseModel]:
        data = ProceduresClient.update_visibility(
            self._client,
            agent_id,
            branch_id,
            procedure_id,
            visibility=visibility,
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)


class AsyncProceduresClient(ProceduresClient):
    """
    Async wrapper for ProceduresClient. Mirrors the sync client's endpoints (awaitable) and, for a
    resource with sub-resources, its lazy child accessors (returning the async child clients).
    """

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
    def with_raw_response(self) -> "AsyncRawProceduresClient":  # type: ignore[override]
        """
        Returns an async raw-response client whose methods mirror this resource but return
        ``HttpResponse[T]`` (parsed body plus the raw status code and headers).
        """
        return AsyncRawProceduresClient(self)

    def list(  # type: ignore[override]
        self,
        agent_id: str,
        branch_id: str,
        *,
        agent_version_id: Union[str, None] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> Awaitable[ListProceduresResponseModel]:
        """
        List the procedures attached to this agent branch. By default, unpublished drafts take precedence over the latest committed version. Pass agent_version_id to list a published snapshot instead. has_draft is true when a procedure has unpublished draft changes on this branch. Procedure content is not included; use Get Procedure to read a procedure's body.

        Parameters
        ----------
        agent_id : str
            Agent ID to get the procedure draft from

        branch_id : str
            Branch ID to get the procedure draft from

        agent_version_id : typing.Optional[str]
            The agent version ID to retrieve the procedure for.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ListProceduresResponseModel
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
            await client.agents.procedures.list(
                agent_id="agent_3701k3ttaq12ewp8b7qv5rfyszkz",
                branch_id="agtbranch_0901k4aafjxxfxt93gd841r7tv5t",
                agent_version_id="agent_version_id",
            )


        asyncio.run(main())
        """
        return to_async(super().list)(
            agent_id,
            branch_id,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {"agent_version_id": agent_version_id}.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )

    def create(  # type: ignore[override]
        self,
        agent_id: str,
        branch_id: str,
        *,
        request: Optional[CreateProcedureRequestModel] = None,
        request_options: Optional[RequestOptions] = None,
    ) -> Awaitable[CreateProcedureResponseModel]:
        """
        Create a new procedure for the agent on a branch.

        Parameters
        ----------
        agent_id : str
            Agent ID to get the procedure draft from

        branch_id : str
            Branch ID to get the procedure draft from

        request : typing.Optional[CreateProcedureRequestModel]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CreateProcedureResponseModel
            Successful Response

        Examples
        --------
        import asyncio

        from elevenlabs import AsyncElevenLabs
        from elevenlabs.environment import ElevenLabsEnvironment
        from elevenlabs.types import CreateProcedureRequestModel

        client = AsyncElevenLabs(
            environment=ElevenLabsEnvironment.PRODUCTION,
        )


        async def main() -> None:
            await client.agents.procedures.create(
                agent_id="agent_3701k3ttaq12ewp8b7qv5rfyszkz",
                branch_id="agtbranch_0901k4aafjxxfxt93gd841r7tv5t",
                request=CreateProcedureRequestModel(

                ),
            )


        asyncio.run(main())
        """
        return to_async(super().create)(
            agent_id, branch_id, request=request, request_options=request_options
        )

    def compile(  # type: ignore[override]
        self,
        agent_id: str,
        branch_id: str,
        *,
        request_options: Optional[RequestOptions] = None,
    ) -> Awaitable[CompileProceduresResponseModel]:
        """
        Legacy. Do not use. Saving an agent draft (`POST /v1/convai/agents/{agent_id}/drafts`) and publishing an agent (`PATCH /v1/convai/agents/{agent_id}`) compile structured procedures into workflow nodes and edges, save the compiled workflow with the draft or version, and return validation errors, so a separate compile call is no longer needed. This endpoint remains available for the time being so existing callers do not break, as a dry-run that compiles the current procedure drafts into a workflow without persisting anything. It will eventually be deprecated.

        Parameters
        ----------
        agent_id : str
            Agent ID to get the procedure draft from

        branch_id : str
            Branch ID to get the procedure draft from

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CompileProceduresResponseModel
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
            await client.agents.procedures.compile(
                agent_id="agent_3701k3ttaq12ewp8b7qv5rfyszkz",
                branch_id="agtbranch_0901k4aafjxxfxt93gd841r7tv5t",
            )


        asyncio.run(main())
        """
        return to_async(super().compile)(
            agent_id, branch_id, request_options=request_options
        )

    def get(  # type: ignore[override]
        self,
        agent_id: str,
        branch_id: str,
        procedure_id: str,
        *,
        version_id: Union[str, None] = SENTINEL,
        agent_version_id: Union[str, None] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> Awaitable[ProcedureAtVersionResponseModel]:
        """
        Retrieve a procedure at a specific version or the current branch HEAD.

        Parameters
        ----------
        agent_id : str
            Agent ID to get the procedure draft from

        branch_id : str
            Branch ID to get the procedure draft from

        procedure_id : str
            The procedure ID

        version_id : typing.Optional[str]
            The version ID to retrieve. If omitted, returns the version at branch HEAD.

        agent_version_id : typing.Optional[str]
            The agent version ID to retrieve the procedure for.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ProcedureAtVersionResponseModel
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
            await client.agents.procedures.get(
                agent_id="agent_3701k3ttaq12ewp8b7qv5rfyszkz",
                branch_id="agtbranch_0901k4aafjxxfxt93gd841r7tv5t",
                procedure_id="agtprc_6qbpwdq8n01bxhk44bgjy6f10ck3",
                version_id="version_id",
                agent_version_id="agent_version_id",
            )


        asyncio.run(main())
        """
        return to_async(super().get)(
            agent_id,
            branch_id,
            procedure_id,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "version_id": version_id,
                        "agent_version_id": agent_version_id,
                    }.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )

    def remove(  # type: ignore[override]
        self,
        agent_id: str,
        branch_id: str,
        procedure_id: str,
        *,
        request_options: Optional[RequestOptions] = None,
    ) -> Awaitable[Any]:
        """
        Remove a procedure from the agent's draft working set. Removing a folder cascades to its entire subtree. Rejected if a procedure that stays on the branch still references a removed one.

        Parameters
        ----------
        agent_id : str
            Agent ID to get the procedure draft from

        branch_id : str
            Branch ID to get the procedure draft from

        procedure_id : str
            The procedure ID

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
            await client.agents.procedures.remove(
                agent_id="agent_3701k3ttaq12ewp8b7qv5rfyszkz",
                branch_id="agtbranch_0901k4aafjxxfxt93gd841r7tv5t",
                procedure_id="agtprc_6qbpwdq8n01bxhk44bgjy6f10ck3",
            )


        asyncio.run(main())
        """
        return to_async(super().remove)(
            agent_id, branch_id, procedure_id, request_options=request_options
        )

    def update_visibility(  # type: ignore[override]
        self,
        agent_id: str,
        branch_id: str,
        procedure_id: str,
        *,
        visibility: ProcedureVisibilityInput,
        request_options: Optional[RequestOptions] = None,
    ) -> Awaitable[ProcedureDraftResponseModel]:
        """
        Update or clear the visibility of a procedure draft. This is the condition that controls if a procedure is visible to the agent in its procedure menu.

        Parameters
        ----------
        agent_id : str
            Agent ID to get the procedure draft from

        branch_id : str
            Branch ID to get the procedure draft from

        procedure_id : str
            The procedure ID

        visibility : ProcedureVisibilityInput
            The condition that controls if the procedure is visible to the agent in its procedure menu. Null clears it, so the procedure is always visible.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ProcedureDraftResponseModel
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
            await client.agents.procedures.update_visibility(
                agent_id="agent_3701k3ttaq12ewp8b7qv5rfyszkz",
                branch_id="agtbranch_0901k4aafjxxfxt93gd841r7tv5t",
                procedure_id="agtprc_6qbpwdq8n01bxhk44bgjy6f10ck3",
                visibility={
                    "expression": {
                        "value": "value"
                    }
                },
            )


        asyncio.run(main())
        """
        return to_async(super().update_visibility)(
            agent_id,
            branch_id,
            procedure_id,
            visibility=visibility,
            request_options=request_options,
        )


class AsyncRawProceduresClient:
    """
    Async raw-response client for AsyncProceduresClient.
    """

    def __init__(self, client: AsyncProceduresClient):
        self._client = client
        self._client_wrapper = client._client_wrapper

    async def list(
        self,
        agent_id: str,
        branch_id: str,
        *,
        agent_version_id: Union[str, None] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[ListProceduresResponseModel]:
        data = await AsyncProceduresClient.list(
            self._client,
            agent_id,
            branch_id,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {"agent_version_id": agent_version_id}.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)

    async def create(
        self,
        agent_id: str,
        branch_id: str,
        *,
        request: Optional[CreateProcedureRequestModel] = None,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[CreateProcedureResponseModel]:
        data = await AsyncProceduresClient.create(
            self._client,
            agent_id,
            branch_id,
            request=request,
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)

    async def compile(
        self,
        agent_id: str,
        branch_id: str,
        *,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[CompileProceduresResponseModel]:
        data = await AsyncProceduresClient.compile(
            self._client, agent_id, branch_id, request_options=request_options
        )
        return HttpResponse(data=data, response=self._client._last_response)

    async def get(
        self,
        agent_id: str,
        branch_id: str,
        procedure_id: str,
        *,
        version_id: Union[str, None] = SENTINEL,
        agent_version_id: Union[str, None] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[ProcedureAtVersionResponseModel]:
        data = await AsyncProceduresClient.get(
            self._client,
            agent_id,
            branch_id,
            procedure_id,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "version_id": version_id,
                        "agent_version_id": agent_version_id,
                    }.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)

    async def remove(
        self,
        agent_id: str,
        branch_id: str,
        procedure_id: str,
        *,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[Any]:
        data = await AsyncProceduresClient.remove(
            self._client,
            agent_id,
            branch_id,
            procedure_id,
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)

    async def update_visibility(
        self,
        agent_id: str,
        branch_id: str,
        procedure_id: str,
        *,
        visibility: ProcedureVisibilityInput,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[ProcedureDraftResponseModel]:
        data = await AsyncProceduresClient.update_visibility(
            self._client,
            agent_id,
            branch_id,
            procedure_id,
            visibility=visibility,
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)
