from typing import Any, Optional, cast as _typing_cast, Union
from .....services.utils.validator import Validator
from .....services.utils.base_service import BaseService
from .....types.utils.sentinel import SENTINEL
from .....types.utils.cast_models import cast_models
from .....types.utils.base_model import construct_lenient
from .....types import HttpValidationError, PermittedMergePreviewResponseModel
from .....net.transport.serializer import Serializer
from .....net.transport.http_response import HttpResponse
from .....net.sdk_config import should_validate_response
from .....net.sdk_config import SdkConfig
from .....net.environment.environment import ElevenLabsEnvironment
from .....core.request_options import RequestOptions
from .....services.async_.utils.to_async import to_async
from typing import Awaitable


class BranchesClient(BaseService):
    """
    Fern-style resource client for BranchesClient.
    Exposes this resource's endpoints and, when the resource has sub-resources, lazy
    accessors to its child clients (`client.<parent>.<child>.method(...)`).
    Inherits authentication, base-url and request handling from BaseService.
    """

    def __init__(self, *args, **kwargs):
        """Initialize the resource client, its child clients and method-level configs."""
        super().__init__(*args, **kwargs)
        self._raw_client = self.with_raw_response
        self._preview_merge_config: SdkConfig = {}
        self._preview_rebase_config: SdkConfig = {}

    def set_preview_merge_config(self, config: SdkConfig):
        """
        Sets method-level configuration for preview_merge.

        :param SdkConfig config: Configuration dictionary to override service-level defaults.
        :return: The service instance for method chaining.
        """
        self._preview_merge_config = config
        return self

    def set_preview_rebase_config(self, config: SdkConfig):
        """
        Sets method-level configuration for preview_rebase.

        :param SdkConfig config: Configuration dictionary to override service-level defaults.
        :return: The service instance for method chaining.
        """
        self._preview_rebase_config = config
        return self

    @property
    def with_raw_response(self) -> "RawBranchesClient":
        """
        Returns a raw-response client whose methods mirror this resource but return
        ``HttpResponse[T]`` (parsed body plus the raw status code and headers) instead of
        the bare deserialized body.
        """
        return RawBranchesClient(self)

    @cast_models
    def preview_merge(
        self,
        agent_id: str,
        source_branch_id: str,
        *,
        target_branch_id: str,
        force: Union[bool, None] = SENTINEL,
        include_procedure_generated_workflow_elements: Union[bool, None] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> PermittedMergePreviewResponseModel:
        """
        Like the merge preview, as its permitted model: what the caller can't view is replaced by withheld markers.

        Parameters
        ----------
        agent_id : str
            The id of an agent. This is returned on agent creation.

        source_branch_id : str
            Unique identifier for the source branch to merge from.

        target_branch_id : str
            The ID of the target branch to merge into.

        force : typing.Optional[bool]
            When true, the preview keeps the source branch's value for every conflict, as a merge with `force` does. Without it, a merge with conflicts needs `conflict_resolutions`.

        include_procedure_generated_workflow_elements : typing.Optional[bool]
            Whether to include the workflow nodes and edges generated from structured procedures. When false, the workflow contains only authored elements.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PermittedMergePreviewResponseModel
            Successful Response

        Examples
        --------
        from elevenlabs import ElevenLabs
        from elevenlabs.environment import ElevenLabsEnvironment

        client = ElevenLabs(
            environment=ElevenLabsEnvironment.PRODUCTION,
        )
        client.agents.scoped.agents.branches.preview_merge(
            agent_id="agent_3701k3ttaq12ewp8b7qv5rfyszkz",
            source_branch_id="agtbrch_8901k4t9z5defmb8vh3e9361y7nj",
            target_branch_id="agtbrch_8901k4t9z5defmb8vh3e9361y7nj",
            force=False,
            include_procedure_generated_workflow_elements=True,
        )
        """

        Validator(str).validate(agent_id, "agent_id")
        Validator(str).validate(source_branch_id, "source_branch_id")
        Validator(str).validate(target_branch_id, "target_branch_id")
        Validator(bool).is_optional().is_nullable().validate(force, "force")
        Validator(bool).is_optional().is_nullable().validate(
            include_procedure_generated_workflow_elements,
            "include_procedure_generated_workflow_elements",
        )

        resolved_config = self._get_resolved_config(
            self._preview_merge_config, request_options
        )

        serialized_request = (
            Serializer(
                f"{self._resolve_base_url(resolved_config) or ElevenLabsEnvironment.DEFAULT.url}/v1/convai/scoped/agents/{{agent_id}}/branches/{{source_branch_id}}/merge-preview",
                [],
                resolved_config,
            )
            .add_header("xi-api-key", self._global_headers.get("xi-api-key"))
            .add_path("agent_id", agent_id)
            .add_path("source_branch_id", source_branch_id)
            .add_query("target_branch_id", target_branch_id)
            .add_query("force", force)
            .add_query(
                "include_procedure_generated_workflow_elements",
                include_procedure_generated_workflow_elements,
            )
            .serialize()
            .set_method("GET")
        )

        response, status, _ = self.send_request(serialized_request)
        return _typing_cast(
            PermittedMergePreviewResponseModel,
            (
                None
                if response in (b"", "")
                else (
                    PermittedMergePreviewResponseModel.model_validate(response)
                    if should_validate_response(resolved_config)
                    else construct_lenient(PermittedMergePreviewResponseModel, response)
                )
            ),
        )

    @cast_models
    def preview_rebase(
        self,
        agent_id: str,
        branch_id: str,
        *,
        source_branch_id: Union[str, None] = SENTINEL,
        include_procedure_generated_workflow_elements: Union[bool, None] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> PermittedMergePreviewResponseModel:
        """
        Like the rebase preview, as its permitted model: what the caller can't view is replaced by withheld markers.

        Parameters
        ----------
        agent_id : str
            The id of an agent. This is returned on agent creation.

        branch_id : str
            Unique identifier for the source branch to merge from.

        source_branch_id : typing.Optional[str]
            The ID of the branch to pull changes from. Defaults to the agent's main branch.

        include_procedure_generated_workflow_elements : typing.Optional[bool]
            Whether to include the workflow nodes and edges generated from structured procedures. When false, the workflow contains only authored elements.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PermittedMergePreviewResponseModel
            Successful Response

        Examples
        --------
        from elevenlabs import ElevenLabs
        from elevenlabs.environment import ElevenLabsEnvironment

        client = ElevenLabs(
            environment=ElevenLabsEnvironment.PRODUCTION,
        )
        client.agents.scoped.agents.branches.preview_rebase(
            agent_id="agent_3701k3ttaq12ewp8b7qv5rfyszkz",
            branch_id="agtbrch_8901k4t9z5defmb8vh3e9361y7nj",
            source_branch_id="source_branch_id",
            include_procedure_generated_workflow_elements=True,
        )
        """

        Validator(str).validate(agent_id, "agent_id")
        Validator(str).validate(branch_id, "branch_id")
        Validator(str).is_optional().is_nullable().validate(
            source_branch_id, "source_branch_id"
        )
        Validator(bool).is_optional().is_nullable().validate(
            include_procedure_generated_workflow_elements,
            "include_procedure_generated_workflow_elements",
        )

        resolved_config = self._get_resolved_config(
            self._preview_rebase_config, request_options
        )

        serialized_request = (
            Serializer(
                f"{self._resolve_base_url(resolved_config) or ElevenLabsEnvironment.DEFAULT.url}/v1/convai/scoped/agents/{{agent_id}}/branches/{{branch_id}}/rebase-preview",
                [],
                resolved_config,
            )
            .add_header("xi-api-key", self._global_headers.get("xi-api-key"))
            .add_path("agent_id", agent_id)
            .add_path("branch_id", branch_id)
            .add_query("source_branch_id", source_branch_id)
            .add_query(
                "include_procedure_generated_workflow_elements",
                include_procedure_generated_workflow_elements,
            )
            .serialize()
            .set_method("GET")
        )

        response, status, _ = self.send_request(serialized_request)
        return _typing_cast(
            PermittedMergePreviewResponseModel,
            (
                None
                if response in (b"", "")
                else (
                    PermittedMergePreviewResponseModel.model_validate(response)
                    if should_validate_response(resolved_config)
                    else construct_lenient(PermittedMergePreviewResponseModel, response)
                )
            ),
        )


class RawBranchesClient:
    """
    Raw-response client for BranchesClient.

    Each method delegates to the matching :class:`BranchesClient` method and wraps the result in
    an ``HttpResponse[T]`` so callers can read ``.data`` alongside ``.status_code`` and
    ``.headers``.
    """

    def __init__(self, client: BranchesClient):
        self._client = client
        self._client_wrapper = client._client_wrapper

    def preview_merge(
        self,
        agent_id: str,
        source_branch_id: str,
        *,
        target_branch_id: str,
        force: Union[bool, None] = SENTINEL,
        include_procedure_generated_workflow_elements: Union[bool, None] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[PermittedMergePreviewResponseModel]:
        data = BranchesClient.preview_merge(
            self._client,
            agent_id,
            source_branch_id,
            target_branch_id=target_branch_id,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "force": force,
                        "include_procedure_generated_workflow_elements": include_procedure_generated_workflow_elements,
                    }.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)

    def preview_rebase(
        self,
        agent_id: str,
        branch_id: str,
        *,
        source_branch_id: Union[str, None] = SENTINEL,
        include_procedure_generated_workflow_elements: Union[bool, None] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[PermittedMergePreviewResponseModel]:
        data = BranchesClient.preview_rebase(
            self._client,
            agent_id,
            branch_id,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "source_branch_id": source_branch_id,
                        "include_procedure_generated_workflow_elements": include_procedure_generated_workflow_elements,
                    }.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)


class AsyncBranchesClient(BranchesClient):
    """
    Async wrapper for BranchesClient. Mirrors the sync client's endpoints (awaitable) and, for a
    resource with sub-resources, its lazy child accessors (returning the async child clients).
    """

    @property
    def with_raw_response(self) -> "AsyncRawBranchesClient":  # type: ignore[override]
        """
        Returns an async raw-response client whose methods mirror this resource but return
        ``HttpResponse[T]`` (parsed body plus the raw status code and headers).
        """
        return AsyncRawBranchesClient(self)

    def preview_merge(  # type: ignore[override]
        self,
        agent_id: str,
        source_branch_id: str,
        *,
        target_branch_id: str,
        force: Union[bool, None] = SENTINEL,
        include_procedure_generated_workflow_elements: Union[bool, None] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> Awaitable[PermittedMergePreviewResponseModel]:
        """
        Like the merge preview, as its permitted model: what the caller can't view is replaced by withheld markers.

        Parameters
        ----------
        agent_id : str
            The id of an agent. This is returned on agent creation.

        source_branch_id : str
            Unique identifier for the source branch to merge from.

        target_branch_id : str
            The ID of the target branch to merge into.

        force : typing.Optional[bool]
            When true, the preview keeps the source branch's value for every conflict, as a merge with `force` does. Without it, a merge with conflicts needs `conflict_resolutions`.

        include_procedure_generated_workflow_elements : typing.Optional[bool]
            Whether to include the workflow nodes and edges generated from structured procedures. When false, the workflow contains only authored elements.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PermittedMergePreviewResponseModel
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
            await client.agents.scoped.agents.branches.preview_merge(
                agent_id="agent_3701k3ttaq12ewp8b7qv5rfyszkz",
                source_branch_id="agtbrch_8901k4t9z5defmb8vh3e9361y7nj",
                target_branch_id="agtbrch_8901k4t9z5defmb8vh3e9361y7nj",
                force=False,
                include_procedure_generated_workflow_elements=True,
            )


        asyncio.run(main())
        """
        return to_async(super().preview_merge)(
            agent_id,
            source_branch_id,
            target_branch_id=target_branch_id,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "force": force,
                        "include_procedure_generated_workflow_elements": include_procedure_generated_workflow_elements,
                    }.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )

    def preview_rebase(  # type: ignore[override]
        self,
        agent_id: str,
        branch_id: str,
        *,
        source_branch_id: Union[str, None] = SENTINEL,
        include_procedure_generated_workflow_elements: Union[bool, None] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> Awaitable[PermittedMergePreviewResponseModel]:
        """
        Like the rebase preview, as its permitted model: what the caller can't view is replaced by withheld markers.

        Parameters
        ----------
        agent_id : str
            The id of an agent. This is returned on agent creation.

        branch_id : str
            Unique identifier for the source branch to merge from.

        source_branch_id : typing.Optional[str]
            The ID of the branch to pull changes from. Defaults to the agent's main branch.

        include_procedure_generated_workflow_elements : typing.Optional[bool]
            Whether to include the workflow nodes and edges generated from structured procedures. When false, the workflow contains only authored elements.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PermittedMergePreviewResponseModel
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
            await client.agents.scoped.agents.branches.preview_rebase(
                agent_id="agent_3701k3ttaq12ewp8b7qv5rfyszkz",
                branch_id="agtbrch_8901k4t9z5defmb8vh3e9361y7nj",
                source_branch_id="source_branch_id",
                include_procedure_generated_workflow_elements=True,
            )


        asyncio.run(main())
        """
        return to_async(super().preview_rebase)(
            agent_id,
            branch_id,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "source_branch_id": source_branch_id,
                        "include_procedure_generated_workflow_elements": include_procedure_generated_workflow_elements,
                    }.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )


class AsyncRawBranchesClient:
    """
    Async raw-response client for AsyncBranchesClient.
    """

    def __init__(self, client: AsyncBranchesClient):
        self._client = client
        self._client_wrapper = client._client_wrapper

    async def preview_merge(
        self,
        agent_id: str,
        source_branch_id: str,
        *,
        target_branch_id: str,
        force: Union[bool, None] = SENTINEL,
        include_procedure_generated_workflow_elements: Union[bool, None] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[PermittedMergePreviewResponseModel]:
        data = await AsyncBranchesClient.preview_merge(
            self._client,
            agent_id,
            source_branch_id,
            target_branch_id=target_branch_id,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "force": force,
                        "include_procedure_generated_workflow_elements": include_procedure_generated_workflow_elements,
                    }.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)

    async def preview_rebase(
        self,
        agent_id: str,
        branch_id: str,
        *,
        source_branch_id: Union[str, None] = SENTINEL,
        include_procedure_generated_workflow_elements: Union[bool, None] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[PermittedMergePreviewResponseModel]:
        data = await AsyncBranchesClient.preview_rebase(
            self._client,
            agent_id,
            branch_id,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "source_branch_id": source_branch_id,
                        "include_procedure_generated_workflow_elements": include_procedure_generated_workflow_elements,
                    }.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)
