from typing import Any, Optional, cast as _typing_cast, List, Union
from ...services.utils.validator import Validator
from ...services.utils.base_service import BaseService
from ...types.utils.sentinel import SENTINEL
from ...types.utils.cast_models import cast_models
from ...types.utils.base_model import construct_lenient
from ...types.utils.base_model import build_request_model
from ...types import (
    AgentBranchResponse,
    AgentWorkflowRequestModel,
    BodyCreateANewBranchV1ConvaiAgentsAgentIdBranchesPost,
    BodyMergeABranchIntoATargetBranchV1ConvaiAgentsAgentIdBranchesSourceBranchIdMergePost,
    BodyRebaseABranchOntoMainV1ConvaiAgentsAgentIdBranchesBranchIdRebasePost,
    BodyRevertABranchToAVersionV1ConvaiAgentsAgentIdBranchesBranchIdRevertPost,
    BodyUpdateAgentBranchV1ConvaiAgentsAgentIdBranchesBranchIdPatch,
    BranchProtectionStatus,
    ConflictResolution,
    CreateAgentBranchResponseModel,
    HttpValidationError,
    ListResponseAgentBranchSummary,
    MergePreviewResponseModel,
)
from ...net.transport.serializer import Serializer
from ...net.transport.http_response import HttpResponse
from ...net.sdk_config import should_validate_response
from ...net.sdk_config import SdkConfig
from ...net.environment.environment import ElevenLabsEnvironment
from ...core.request_options import RequestOptions
from ...services.async_.utils.to_async import to_async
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
        self._list_config: SdkConfig = {}
        self._create_config: SdkConfig = {}
        self._get_config: SdkConfig = {}
        self._update_config: SdkConfig = {}
        self._preview_merge_config: SdkConfig = {}
        self._merge_config: SdkConfig = {}
        self._preview_rebase_config: SdkConfig = {}
        self._rebase_config: SdkConfig = {}
        self._revert_config: SdkConfig = {}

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

    def set_preview_merge_config(self, config: SdkConfig):
        """
        Sets method-level configuration for preview_merge.

        :param SdkConfig config: Configuration dictionary to override service-level defaults.
        :return: The service instance for method chaining.
        """
        self._preview_merge_config = config
        return self

    def set_merge_config(self, config: SdkConfig):
        """
        Sets method-level configuration for merge.

        :param SdkConfig config: Configuration dictionary to override service-level defaults.
        :return: The service instance for method chaining.
        """
        self._merge_config = config
        return self

    def set_preview_rebase_config(self, config: SdkConfig):
        """
        Sets method-level configuration for preview_rebase.

        :param SdkConfig config: Configuration dictionary to override service-level defaults.
        :return: The service instance for method chaining.
        """
        self._preview_rebase_config = config
        return self

    def set_rebase_config(self, config: SdkConfig):
        """
        Sets method-level configuration for rebase.

        :param SdkConfig config: Configuration dictionary to override service-level defaults.
        :return: The service instance for method chaining.
        """
        self._rebase_config = config
        return self

    def set_revert_config(self, config: SdkConfig):
        """
        Sets method-level configuration for revert.

        :param SdkConfig config: Configuration dictionary to override service-level defaults.
        :return: The service instance for method chaining.
        """
        self._revert_config = config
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
    def list(
        self,
        agent_id: str,
        *,
        include_archived: Union[bool, None] = SENTINEL,
        limit: Union[int, None] = SENTINEL,
        page: Union[int, None] = SENTINEL,
        include_commit_status: Union[bool, None] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> ListResponseAgentBranchSummary:
        """
        Returns a list of branches an agent has

        Parameters
        ----------
        agent_id : str
            The id of an agent. This is returned on agent creation.

        include_archived : typing.Optional[bool]
            Whether archived branches should be included

        limit : typing.Optional[int]
            How many results at most should be returned

        page : typing.Optional[int]
            Page number, starting at 1. Each page holds up to `limit` branches, and `meta.total` in the response is the number of branches across all pages.

        include_commit_status : typing.Optional[bool]
            Whether to compute how far each branch has diverged from its base branch: the branch it was created from, or the branch it is kept in sync with while `auto_rebase` is on (commits_ahead/commits_behind). This walks the version DAG of every branch, so it is slow on agents with long histories and is off by default, leaving those fields null.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ListResponseAgentBranchSummary
            Successful Response

        Examples
        --------
        from elevenlabs import ElevenLabs
        from elevenlabs.environment import ElevenLabsEnvironment

        client = ElevenLabs(
            environment=ElevenLabsEnvironment.PRODUCTION,
        )
        client.agents.branches.list(
            agent_id="agent_3701k3ttaq12ewp8b7qv5rfyszkz",
            include_archived=False,
            limit=100,
            page=1,
            include_commit_status=False,
        )
        """

        Validator(str).validate(agent_id, "agent_id")
        Validator(bool).is_optional().is_nullable().validate(
            include_archived, "include_archived"
        )
        Validator(int).is_optional().is_nullable().validate(limit, "limit")
        Validator(int).is_optional().is_nullable().validate(page, "page")
        Validator(bool).is_optional().is_nullable().validate(
            include_commit_status, "include_commit_status"
        )

        resolved_config = self._get_resolved_config(self._list_config, request_options)

        serialized_request = (
            Serializer(
                f"{self._resolve_base_url(resolved_config) or ElevenLabsEnvironment.DEFAULT.url}/v1/convai/agents/{{agent_id}}/branches",
                [],
                resolved_config,
            )
            .add_header("xi-api-key", self._global_headers.get("xi-api-key"))
            .add_path("agent_id", agent_id)
            .add_query("include_archived", include_archived)
            .add_query("limit", limit)
            .add_query("page", page)
            .add_query("include_commit_status", include_commit_status)
            .serialize()
            .set_method("GET")
        )

        response, status, _ = self.send_request(serialized_request)
        return _typing_cast(
            ListResponseAgentBranchSummary,
            (
                None
                if response in (b"", "")
                else (
                    ListResponseAgentBranchSummary.model_validate(response)
                    if should_validate_response(resolved_config)
                    else construct_lenient(ListResponseAgentBranchSummary, response)
                )
            ),
        )

    @cast_models
    def create(
        self,
        agent_id: str,
        *,
        parent_version_id: str,
        name: str,
        description: str,
        conversation_config: Union[dict, None] = SENTINEL,
        platform_settings: Union[dict, None] = SENTINEL,
        workflow: Optional[AgentWorkflowRequestModel] = SENTINEL,
        include_draft: Optional[bool] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> CreateAgentBranchResponseModel:
        """
        Create a new branch from a given version of any branch

        Parameters
        ----------
        agent_id : str
            The id of an agent. This is returned on agent creation.

        parent_version_id : str
            ID of the version to branch from

        name : str
            Name of the branch. It is unique within the agent.

        description : str
            Description for the branch

        conversation_config : typing.Optional[typing.Dict[str, typing.Optional[typing.Any]]]
            Changes to apply to conversation config

        platform_settings : typing.Optional[typing.Dict[str, typing.Optional[typing.Any]]]
            Changes to apply to platform settings

        workflow : typing.Optional[AgentWorkflowRequestModel]
            Updated workflow definition

        include_draft : typing.Optional[bool]
            When true, the new branch uses the caller's draft procedure set instead of the branch tip. Requires parent_version_id to be the branch tip.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CreateAgentBranchResponseModel
            Successful Response

        Examples
        --------
        from elevenlabs import ElevenLabs
        from elevenlabs.environment import ElevenLabsEnvironment

        client = ElevenLabs(
            environment=ElevenLabsEnvironment.PRODUCTION,
        )
        client.agents.branches.create(
            agent_id="agent_3701k3ttaq12ewp8b7qv5rfyszkz",
            parent_version_id="parent_version_id",
            name="name",
            description="description",
        )
        """

        Validator(str).validate(agent_id, "agent_id")

        resolved_config = self._get_resolved_config(
            self._create_config, request_options
        )

        request_body = build_request_model(
            BodyCreateANewBranchV1ConvaiAgentsAgentIdBranchesPost,
            parent_version_id=parent_version_id,
            name=name,
            description=description,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "conversation_config": conversation_config,
                        "platform_settings": platform_settings,
                        "workflow": workflow,
                        "include_draft": include_draft,
                    }.items()
                    if v is not SENTINEL
                }
            ),
        )
        Validator(BodyCreateANewBranchV1ConvaiAgentsAgentIdBranchesPost).validate(
            request_body, "request_body"
        )
        serialized_request = (
            Serializer(
                f"{self._resolve_base_url(resolved_config) or ElevenLabsEnvironment.DEFAULT.url}/v1/convai/agents/{{agent_id}}/branches",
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
            CreateAgentBranchResponseModel,
            (
                None
                if response in (b"", "")
                else (
                    CreateAgentBranchResponseModel.model_validate(response)
                    if should_validate_response(resolved_config)
                    else construct_lenient(CreateAgentBranchResponseModel, response)
                )
            ),
        )

    @cast_models
    def get(
        self,
        agent_id: str,
        branch_id: str,
        *,
        request_options: Optional[RequestOptions] = None,
    ) -> AgentBranchResponse:
        """
        Get information about a single agent branch

        Parameters
        ----------
        agent_id : str
            The id of an agent. This is returned on agent creation.

        branch_id : str
            Unique identifier for the branch.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AgentBranchResponse
            Successful Response

        Examples
        --------
        from elevenlabs import ElevenLabs
        from elevenlabs.environment import ElevenLabsEnvironment

        client = ElevenLabs(
            environment=ElevenLabsEnvironment.PRODUCTION,
        )
        client.agents.branches.get(
            agent_id="agent_3701k3ttaq12ewp8b7qv5rfyszkz",
            branch_id="agtbranch_0901k4aafjxxfxt93gd841r7tv5t",
        )
        """

        Validator(str).validate(agent_id, "agent_id")
        Validator(str).validate(branch_id, "branch_id")

        resolved_config = self._get_resolved_config(self._get_config, request_options)

        serialized_request = (
            Serializer(
                f"{self._resolve_base_url(resolved_config) or ElevenLabsEnvironment.DEFAULT.url}/v1/convai/agents/{{agent_id}}/branches/{{branch_id}}",
                [],
                resolved_config,
            )
            .add_header("xi-api-key", self._global_headers.get("xi-api-key"))
            .add_path("agent_id", agent_id)
            .add_path("branch_id", branch_id)
            .serialize()
            .set_method("GET")
        )

        response, status, _ = self.send_request(serialized_request)
        return _typing_cast(
            AgentBranchResponse,
            (
                None
                if response in (b"", "")
                else (
                    AgentBranchResponse.model_validate(response)
                    if should_validate_response(resolved_config)
                    else construct_lenient(AgentBranchResponse, response)
                )
            ),
        )

    @cast_models
    def update(
        self,
        agent_id: str,
        branch_id: str,
        *,
        name: Union[str, None] = SENTINEL,
        description: Union[str, None] = SENTINEL,
        is_archived: Union[bool, None] = SENTINEL,
        protection_status: Optional[BranchProtectionStatus] = SENTINEL,
        auto_rebase: Union[bool, None] = SENTINEL,
        sync_branch_id: Union[str, None] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> AgentBranchResponse:
        """
        Update agent branch properties such as name, description, archiving status, protection level, auto-rebase, and the branch it is kept in sync with

        Parameters
        ----------
        agent_id : str
            The id of an agent. This is returned on agent creation.

        branch_id : str
            Unique identifier for the branch.

        name : typing.Optional[str]
            New name for the branch. Must be unique within the agent.

        description : typing.Optional[str]
            New description for the branch. Pass an empty string to clear it.

        is_archived : typing.Optional[bool]
            Whether the branch should be archived

        protection_status : typing.Optional[BranchProtectionStatus]
            The protection level for the branch

        auto_rebase : typing.Optional[bool]
            When true, rebase this branch automatically after each new version of the branch it is kept in sync with (`sync_branch_id`, main by default). Cannot be enabled on the main branch, or while this branch is more protected than a non-main branch it is kept in sync with.

        sync_branch_id : typing.Optional[str]
            ID of the branch to keep this branch in sync with: while `auto_rebase` is on, its new versions are pulled in automatically and commit counts compare against it. Pass the main branch's ID to sync with main again. Must be the main branch or the active branch this branch was created from (`parent_branch_id`). At most 10 branches can be kept in sync with one another in a row. Cannot be set on the main branch.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AgentBranchResponse
            Successful Response

        Examples
        --------
        from elevenlabs import ElevenLabs
        from elevenlabs.environment import ElevenLabsEnvironment

        client = ElevenLabs(
            environment=ElevenLabsEnvironment.PRODUCTION,
        )
        client.agents.branches.update(
            agent_id="agent_3701k3ttaq12ewp8b7qv5rfyszkz",
            branch_id="agtbranch_0901k4aafjxxfxt93gd841r7tv5t",
        )
        """

        Validator(str).validate(agent_id, "agent_id")
        Validator(str).validate(branch_id, "branch_id")

        resolved_config = self._get_resolved_config(
            self._update_config, request_options
        )

        request_body = build_request_model(
            BodyUpdateAgentBranchV1ConvaiAgentsAgentIdBranchesBranchIdPatch,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "name": name,
                        "description": description,
                        "is_archived": is_archived,
                        "protection_status": protection_status,
                        "auto_rebase": auto_rebase,
                        "sync_branch_id": sync_branch_id,
                    }.items()
                    if v is not SENTINEL
                }
            ),
        )
        Validator(
            BodyUpdateAgentBranchV1ConvaiAgentsAgentIdBranchesBranchIdPatch
        ).is_optional().validate(request_body, "request_body")
        serialized_request = (
            Serializer(
                f"{self._resolve_base_url(resolved_config) or ElevenLabsEnvironment.DEFAULT.url}/v1/convai/agents/{{agent_id}}/branches/{{branch_id}}",
                [],
                resolved_config,
            )
            .add_header("xi-api-key", self._global_headers.get("xi-api-key"))
            .add_path("agent_id", agent_id)
            .add_path("branch_id", branch_id)
            .serialize()
            .set_method("PATCH")
            .set_body(request_body)
        )

        response, status, _ = self.send_request(serialized_request)
        return _typing_cast(
            AgentBranchResponse,
            (
                None
                if response in (b"", "")
                else (
                    AgentBranchResponse.model_validate(response)
                    if should_validate_response(resolved_config)
                    else construct_lenient(AgentBranchResponse, response)
                )
            ),
        )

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
    ) -> MergePreviewResponseModel:
        """
        Returns the result of merging the source branch into the target branch without performing the merge. When `conflicts` is not empty, the merge itself is rejected unless `conflict_resolutions` settles every conflict or `force` is set; until then the returned configuration shows one side of each conflict only as a placeholder.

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
        MergePreviewResponseModel
            Successful Response

        Examples
        --------
        from elevenlabs import ElevenLabs
        from elevenlabs.environment import ElevenLabsEnvironment

        client = ElevenLabs(
            environment=ElevenLabsEnvironment.PRODUCTION,
        )
        client.agents.branches.preview_merge(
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
                f"{self._resolve_base_url(resolved_config) or ElevenLabsEnvironment.DEFAULT.url}/v1/convai/agents/{{agent_id}}/branches/{{source_branch_id}}/merge-preview",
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
            MergePreviewResponseModel,
            (
                None
                if response in (b"", "")
                else (
                    MergePreviewResponseModel.model_validate(response)
                    if should_validate_response(resolved_config)
                    else construct_lenient(MergePreviewResponseModel, response)
                )
            ),
        )

    @cast_models
    def merge(
        self,
        agent_id: str,
        source_branch_id: str,
        *,
        target_branch_id: str,
        archive_source_branch: Optional[bool] = SENTINEL,
        force: Optional[bool] = SENTINEL,
        conflict_resolutions: Union[List[ConflictResolution], None] = SENTINEL,
        source_tip_id: Union[str, None] = SENTINEL,
        target_tip_id: Union[str, None] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> Any:
        """
        Merge a branch into a target branch. If both branches changed the same field, the merge returns 409 unless `conflict_resolutions` settles every conflict the merge preview reports, or `force` is set.

        Parameters
        ----------
        agent_id : str
            The id of an agent. This is returned on agent creation.

        source_branch_id : str
            Unique identifier for the source branch to merge from.

        target_branch_id : str
            The ID of the target branch to merge into.

        archive_source_branch : typing.Optional[bool]
            Whether to archive the source branch after merging

        force : typing.Optional[bool]
            Keep the source branch's value for every conflict instead of sending `conflict_resolutions`

        conflict_resolutions : typing.Optional[typing.Sequence[ConflictResolution]]
            Side to keep, or custom text where the conflict accepts it, for each conflict the preview reported. A merge or rebase with conflicts is rejected unless there is one for every conflict, sent with both tip ids. On a merge it can't be combined with `force`, which lets the source win every conflict instead.

        source_tip_id : typing.Optional[str]
            Source branch tip version the conflicts were resolved against (`source_tip_version_id` of the preview). The request fails with 409 if the branch moved since.

        target_tip_id : typing.Optional[str]
            Target branch tip version the conflicts were resolved against (`target_tip_version_id` of the preview). The request fails with 409 if the branch moved since.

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
        client.agents.branches.merge(
            agent_id="agent_3701k3ttaq12ewp8b7qv5rfyszkz",
            source_branch_id="agtbrch_8901k4t9z5defmb8vh3e9361y7nj",
            target_branch_id="agtbrch_8901k4t9z5defmb8vh3e9361y7nj",
            conflict_resolutions=[
                {
                    "conflict_id": "conversation_config:agent.first_message",
                    "choice": "source"
                }
            ],
        )
        """

        Validator(str).validate(agent_id, "agent_id")
        Validator(str).validate(source_branch_id, "source_branch_id")
        Validator(str).validate(target_branch_id, "target_branch_id")

        resolved_config = self._get_resolved_config(self._merge_config, request_options)

        request_body = build_request_model(
            BodyMergeABranchIntoATargetBranchV1ConvaiAgentsAgentIdBranchesSourceBranchIdMergePost,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "archive_source_branch": archive_source_branch,
                        "force": force,
                        "conflict_resolutions": conflict_resolutions,
                        "source_tip_id": source_tip_id,
                        "target_tip_id": target_tip_id,
                    }.items()
                    if v is not SENTINEL
                }
            ),
        )
        Validator(
            BodyMergeABranchIntoATargetBranchV1ConvaiAgentsAgentIdBranchesSourceBranchIdMergePost
        ).is_optional().validate(request_body, "request_body")
        serialized_request = (
            Serializer(
                f"{self._resolve_base_url(resolved_config) or ElevenLabsEnvironment.DEFAULT.url}/v1/convai/agents/{{agent_id}}/branches/{{source_branch_id}}/merge",
                [],
                resolved_config,
            )
            .add_header("xi-api-key", self._global_headers.get("xi-api-key"))
            .add_path("agent_id", agent_id)
            .add_path("source_branch_id", source_branch_id)
            .add_query("target_branch_id", target_branch_id)
            .serialize()
            .set_method("POST")
            .set_body(request_body)
        )

        response, status, _ = self.send_request(serialized_request)
        return _typing_cast(Any, response)

    @cast_models
    def preview_rebase(
        self,
        agent_id: str,
        branch_id: str,
        *,
        source_branch_id: Union[str, None] = SENTINEL,
        include_procedure_generated_workflow_elements: Union[bool, None] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> MergePreviewResponseModel:
        """
        Returns the result of pulling changes from a source branch (defaults to main) into the given branch without performing it. When `conflicts` is not empty, the rebase itself is rejected unless `conflict_resolutions` settles every conflict; until then the returned configuration keeps the given branch's side of each conflict.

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
        MergePreviewResponseModel
            Successful Response

        Examples
        --------
        from elevenlabs import ElevenLabs
        from elevenlabs.environment import ElevenLabsEnvironment

        client = ElevenLabs(
            environment=ElevenLabsEnvironment.PRODUCTION,
        )
        client.agents.branches.preview_rebase(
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
                f"{self._resolve_base_url(resolved_config) or ElevenLabsEnvironment.DEFAULT.url}/v1/convai/agents/{{agent_id}}/branches/{{branch_id}}/rebase-preview",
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
            MergePreviewResponseModel,
            (
                None
                if response in (b"", "")
                else (
                    MergePreviewResponseModel.model_validate(response)
                    if should_validate_response(resolved_config)
                    else construct_lenient(MergePreviewResponseModel, response)
                )
            ),
        )

    @cast_models
    def rebase(
        self,
        agent_id: str,
        branch_id: str,
        *,
        conflict_resolutions: Union[List[ConflictResolution], None] = SENTINEL,
        branch_tip_id: Union[str, None] = SENTINEL,
        source_tip_id: Union[str, None] = SENTINEL,
        source_branch_id: Union[str, None] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> Any:
        """
        Pull changes from a source branch (defaults to main) into this branch as a new version. If both branches changed the same field, the rebase returns 409 unless `conflict_resolutions` settles every conflict the rebase preview reports. Callers with only propose access can pull into their own branch from its parent branch (their default source).

        Parameters
        ----------
        agent_id : str
            The id of an agent. This is returned on agent creation.

        branch_id : str
            Unique identifier for the source branch to merge from.

        conflict_resolutions : typing.Optional[typing.Sequence[ConflictResolution]]
            Side to keep, or custom text where the conflict accepts it, for each conflict the preview reported. A merge or rebase with conflicts is rejected unless there is one for every conflict, sent with both tip ids. On a merge it can't be combined with `force`, which lets the source win every conflict instead.

        branch_tip_id : typing.Optional[str]
            Tip version of the branch being rebased (`source_tip_version_id` of the rebase preview) the conflicts were resolved against. The request fails with 409 if it moved since.

        source_tip_id : typing.Optional[str]
            Tip version of the branch the changes are pulled from (`source_branch_id`, the main branch by default; `target_tip_version_id` of the rebase preview) the conflicts were resolved against. The request fails with 409 if it moved since.

        source_branch_id : typing.Optional[str]
            The ID of the branch to pull changes from. Defaults to the agent's main branch.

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
        client.agents.branches.rebase(
            agent_id="agent_3701k3ttaq12ewp8b7qv5rfyszkz",
            branch_id="agtbrch_8901k4t9z5defmb8vh3e9361y7nj",
            source_branch_id="source_branch_id",
            conflict_resolutions=[
                {
                    "conflict_id": "conversation_config:agent.first_message",
                    "choice": "source"
                }
            ],
        )
        """

        Validator(str).validate(agent_id, "agent_id")
        Validator(str).validate(branch_id, "branch_id")
        Validator(str).is_optional().is_nullable().validate(
            source_branch_id, "source_branch_id"
        )

        resolved_config = self._get_resolved_config(
            self._rebase_config, request_options
        )

        request_body = build_request_model(
            BodyRebaseABranchOntoMainV1ConvaiAgentsAgentIdBranchesBranchIdRebasePost,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "conflict_resolutions": conflict_resolutions,
                        "branch_tip_id": branch_tip_id,
                        "source_tip_id": source_tip_id,
                    }.items()
                    if v is not SENTINEL
                }
            ),
        )
        Validator(
            BodyRebaseABranchOntoMainV1ConvaiAgentsAgentIdBranchesBranchIdRebasePost
        ).is_optional().validate(request_body, "request_body")
        serialized_request = (
            Serializer(
                f"{self._resolve_base_url(resolved_config) or ElevenLabsEnvironment.DEFAULT.url}/v1/convai/agents/{{agent_id}}/branches/{{branch_id}}/rebase",
                [],
                resolved_config,
            )
            .add_header("xi-api-key", self._global_headers.get("xi-api-key"))
            .add_path("agent_id", agent_id)
            .add_path("branch_id", branch_id)
            .add_query("source_branch_id", source_branch_id)
            .serialize()
            .set_method("POST")
            .set_body(request_body)
        )

        response, status, _ = self.send_request(serialized_request)
        return _typing_cast(Any, response)

    @cast_models
    def revert(
        self,
        agent_id: str,
        branch_id: str,
        *,
        version_id: str,
        expected_tip_version_id: str,
        request_options: Optional[RequestOptions] = None,
    ) -> Any:
        """
        Commit a new version on the branch with the content of an earlier version of the agent. The request fails with 409 if the branch tip is no longer `expected_tip_version_id`.

        Parameters
        ----------
        agent_id : str
            The id of an agent. This is returned on agent creation.

        branch_id : str
            Unique identifier for the branch.

        version_id : str
            Version of the agent whose content the branch goes back to.

        expected_tip_version_id : str
            Tip version of the branch the caller last saw. If the branch has a different tip when the revert runs, nothing changes and the request fails with 409 `branch_tip_changed`: load the branch again and retry.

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
        client.agents.branches.revert(
            agent_id="agent_3701k3ttaq12ewp8b7qv5rfyszkz",
            branch_id="agtbrch_8901k4t9z5defmb8vh3e9361y7nj",
            version_id="agtvrsn_0901k4aafjxxfxt93gd841r7tv5t",
            expected_tip_version_id="agtvrsn_0901k4aafjxxfxt93gd841r7tv5t",
        )
        """

        Validator(str).validate(agent_id, "agent_id")
        Validator(str).validate(branch_id, "branch_id")

        resolved_config = self._get_resolved_config(
            self._revert_config, request_options
        )

        request_body = build_request_model(
            BodyRevertABranchToAVersionV1ConvaiAgentsAgentIdBranchesBranchIdRevertPost,
            version_id=version_id,
            expected_tip_version_id=expected_tip_version_id,
        )
        Validator(
            BodyRevertABranchToAVersionV1ConvaiAgentsAgentIdBranchesBranchIdRevertPost
        ).validate(request_body, "request_body")
        serialized_request = (
            Serializer(
                f"{self._resolve_base_url(resolved_config) or ElevenLabsEnvironment.DEFAULT.url}/v1/convai/agents/{{agent_id}}/branches/{{branch_id}}/revert",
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
        return _typing_cast(Any, response)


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

    def list(
        self,
        agent_id: str,
        *,
        include_archived: Union[bool, None] = SENTINEL,
        limit: Union[int, None] = SENTINEL,
        page: Union[int, None] = SENTINEL,
        include_commit_status: Union[bool, None] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[ListResponseAgentBranchSummary]:
        data = BranchesClient.list(
            self._client,
            agent_id,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "include_archived": include_archived,
                        "limit": limit,
                        "page": page,
                        "include_commit_status": include_commit_status,
                    }.items()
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
        parent_version_id: str,
        name: str,
        description: str,
        conversation_config: Union[dict, None] = SENTINEL,
        platform_settings: Union[dict, None] = SENTINEL,
        workflow: Optional[AgentWorkflowRequestModel] = SENTINEL,
        include_draft: Optional[bool] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[CreateAgentBranchResponseModel]:
        data = BranchesClient.create(
            self._client,
            agent_id,
            parent_version_id=parent_version_id,
            name=name,
            description=description,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "conversation_config": conversation_config,
                        "platform_settings": platform_settings,
                        "workflow": workflow,
                        "include_draft": include_draft,
                    }.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)

    def get(
        self,
        agent_id: str,
        branch_id: str,
        *,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[AgentBranchResponse]:
        data = BranchesClient.get(
            self._client, agent_id, branch_id, request_options=request_options
        )
        return HttpResponse(data=data, response=self._client._last_response)

    def update(
        self,
        agent_id: str,
        branch_id: str,
        *,
        name: Union[str, None] = SENTINEL,
        description: Union[str, None] = SENTINEL,
        is_archived: Union[bool, None] = SENTINEL,
        protection_status: Optional[BranchProtectionStatus] = SENTINEL,
        auto_rebase: Union[bool, None] = SENTINEL,
        sync_branch_id: Union[str, None] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[AgentBranchResponse]:
        data = BranchesClient.update(
            self._client,
            agent_id,
            branch_id,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "name": name,
                        "description": description,
                        "is_archived": is_archived,
                        "protection_status": protection_status,
                        "auto_rebase": auto_rebase,
                        "sync_branch_id": sync_branch_id,
                    }.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)

    def preview_merge(
        self,
        agent_id: str,
        source_branch_id: str,
        *,
        target_branch_id: str,
        force: Union[bool, None] = SENTINEL,
        include_procedure_generated_workflow_elements: Union[bool, None] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[MergePreviewResponseModel]:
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

    def merge(
        self,
        agent_id: str,
        source_branch_id: str,
        *,
        target_branch_id: str,
        archive_source_branch: Optional[bool] = SENTINEL,
        force: Optional[bool] = SENTINEL,
        conflict_resolutions: Union[List[ConflictResolution], None] = SENTINEL,
        source_tip_id: Union[str, None] = SENTINEL,
        target_tip_id: Union[str, None] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[Any]:
        data = BranchesClient.merge(
            self._client,
            agent_id,
            source_branch_id,
            target_branch_id=target_branch_id,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "archive_source_branch": archive_source_branch,
                        "force": force,
                        "conflict_resolutions": conflict_resolutions,
                        "source_tip_id": source_tip_id,
                        "target_tip_id": target_tip_id,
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
    ) -> HttpResponse[MergePreviewResponseModel]:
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

    def rebase(
        self,
        agent_id: str,
        branch_id: str,
        *,
        conflict_resolutions: Union[List[ConflictResolution], None] = SENTINEL,
        branch_tip_id: Union[str, None] = SENTINEL,
        source_tip_id: Union[str, None] = SENTINEL,
        source_branch_id: Union[str, None] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[Any]:
        data = BranchesClient.rebase(
            self._client,
            agent_id,
            branch_id,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "conflict_resolutions": conflict_resolutions,
                        "branch_tip_id": branch_tip_id,
                        "source_tip_id": source_tip_id,
                        "source_branch_id": source_branch_id,
                    }.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)

    def revert(
        self,
        agent_id: str,
        branch_id: str,
        *,
        version_id: str,
        expected_tip_version_id: str,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[Any]:
        data = BranchesClient.revert(
            self._client,
            agent_id,
            branch_id,
            version_id=version_id,
            expected_tip_version_id=expected_tip_version_id,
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

    def list(  # type: ignore[override]
        self,
        agent_id: str,
        *,
        include_archived: Union[bool, None] = SENTINEL,
        limit: Union[int, None] = SENTINEL,
        page: Union[int, None] = SENTINEL,
        include_commit_status: Union[bool, None] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> Awaitable[ListResponseAgentBranchSummary]:
        """
        Returns a list of branches an agent has

        Parameters
        ----------
        agent_id : str
            The id of an agent. This is returned on agent creation.

        include_archived : typing.Optional[bool]
            Whether archived branches should be included

        limit : typing.Optional[int]
            How many results at most should be returned

        page : typing.Optional[int]
            Page number, starting at 1. Each page holds up to `limit` branches, and `meta.total` in the response is the number of branches across all pages.

        include_commit_status : typing.Optional[bool]
            Whether to compute how far each branch has diverged from its base branch: the branch it was created from, or the branch it is kept in sync with while `auto_rebase` is on (commits_ahead/commits_behind). This walks the version DAG of every branch, so it is slow on agents with long histories and is off by default, leaving those fields null.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ListResponseAgentBranchSummary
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
            await client.agents.branches.list(
                agent_id="agent_3701k3ttaq12ewp8b7qv5rfyszkz",
                include_archived=False,
                limit=100,
                page=1,
                include_commit_status=False,
            )


        asyncio.run(main())
        """
        return to_async(super().list)(
            agent_id,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "include_archived": include_archived,
                        "limit": limit,
                        "page": page,
                        "include_commit_status": include_commit_status,
                    }.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )

    def create(  # type: ignore[override]
        self,
        agent_id: str,
        *,
        parent_version_id: str,
        name: str,
        description: str,
        conversation_config: Union[dict, None] = SENTINEL,
        platform_settings: Union[dict, None] = SENTINEL,
        workflow: Optional[AgentWorkflowRequestModel] = SENTINEL,
        include_draft: Optional[bool] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> Awaitable[CreateAgentBranchResponseModel]:
        """
        Create a new branch from a given version of any branch

        Parameters
        ----------
        agent_id : str
            The id of an agent. This is returned on agent creation.

        parent_version_id : str
            ID of the version to branch from

        name : str
            Name of the branch. It is unique within the agent.

        description : str
            Description for the branch

        conversation_config : typing.Optional[typing.Dict[str, typing.Optional[typing.Any]]]
            Changes to apply to conversation config

        platform_settings : typing.Optional[typing.Dict[str, typing.Optional[typing.Any]]]
            Changes to apply to platform settings

        workflow : typing.Optional[AgentWorkflowRequestModel]
            Updated workflow definition

        include_draft : typing.Optional[bool]
            When true, the new branch uses the caller's draft procedure set instead of the branch tip. Requires parent_version_id to be the branch tip.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CreateAgentBranchResponseModel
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
            await client.agents.branches.create(
                agent_id="agent_3701k3ttaq12ewp8b7qv5rfyszkz",
                parent_version_id="parent_version_id",
                name="name",
                description="description",
            )


        asyncio.run(main())
        """
        return to_async(super().create)(
            agent_id,
            parent_version_id=parent_version_id,
            name=name,
            description=description,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "conversation_config": conversation_config,
                        "platform_settings": platform_settings,
                        "workflow": workflow,
                        "include_draft": include_draft,
                    }.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )

    def get(  # type: ignore[override]
        self,
        agent_id: str,
        branch_id: str,
        *,
        request_options: Optional[RequestOptions] = None,
    ) -> Awaitable[AgentBranchResponse]:
        """
        Get information about a single agent branch

        Parameters
        ----------
        agent_id : str
            The id of an agent. This is returned on agent creation.

        branch_id : str
            Unique identifier for the branch.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AgentBranchResponse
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
            await client.agents.branches.get(
                agent_id="agent_3701k3ttaq12ewp8b7qv5rfyszkz",
                branch_id="agtbranch_0901k4aafjxxfxt93gd841r7tv5t",
            )


        asyncio.run(main())
        """
        return to_async(super().get)(
            agent_id, branch_id, request_options=request_options
        )

    def update(  # type: ignore[override]
        self,
        agent_id: str,
        branch_id: str,
        *,
        name: Union[str, None] = SENTINEL,
        description: Union[str, None] = SENTINEL,
        is_archived: Union[bool, None] = SENTINEL,
        protection_status: Optional[BranchProtectionStatus] = SENTINEL,
        auto_rebase: Union[bool, None] = SENTINEL,
        sync_branch_id: Union[str, None] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> Awaitable[AgentBranchResponse]:
        """
        Update agent branch properties such as name, description, archiving status, protection level, auto-rebase, and the branch it is kept in sync with

        Parameters
        ----------
        agent_id : str
            The id of an agent. This is returned on agent creation.

        branch_id : str
            Unique identifier for the branch.

        name : typing.Optional[str]
            New name for the branch. Must be unique within the agent.

        description : typing.Optional[str]
            New description for the branch. Pass an empty string to clear it.

        is_archived : typing.Optional[bool]
            Whether the branch should be archived

        protection_status : typing.Optional[BranchProtectionStatus]
            The protection level for the branch

        auto_rebase : typing.Optional[bool]
            When true, rebase this branch automatically after each new version of the branch it is kept in sync with (`sync_branch_id`, main by default). Cannot be enabled on the main branch, or while this branch is more protected than a non-main branch it is kept in sync with.

        sync_branch_id : typing.Optional[str]
            ID of the branch to keep this branch in sync with: while `auto_rebase` is on, its new versions are pulled in automatically and commit counts compare against it. Pass the main branch's ID to sync with main again. Must be the main branch or the active branch this branch was created from (`parent_branch_id`). At most 10 branches can be kept in sync with one another in a row. Cannot be set on the main branch.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AgentBranchResponse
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
            await client.agents.branches.update(
                agent_id="agent_3701k3ttaq12ewp8b7qv5rfyszkz",
                branch_id="agtbranch_0901k4aafjxxfxt93gd841r7tv5t",
            )


        asyncio.run(main())
        """
        return to_async(super().update)(
            agent_id,
            branch_id,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "name": name,
                        "description": description,
                        "is_archived": is_archived,
                        "protection_status": protection_status,
                        "auto_rebase": auto_rebase,
                        "sync_branch_id": sync_branch_id,
                    }.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )

    def preview_merge(  # type: ignore[override]
        self,
        agent_id: str,
        source_branch_id: str,
        *,
        target_branch_id: str,
        force: Union[bool, None] = SENTINEL,
        include_procedure_generated_workflow_elements: Union[bool, None] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> Awaitable[MergePreviewResponseModel]:
        """
        Returns the result of merging the source branch into the target branch without performing the merge. When `conflicts` is not empty, the merge itself is rejected unless `conflict_resolutions` settles every conflict or `force` is set; until then the returned configuration shows one side of each conflict only as a placeholder.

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
        MergePreviewResponseModel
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
            await client.agents.branches.preview_merge(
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

    def merge(  # type: ignore[override]
        self,
        agent_id: str,
        source_branch_id: str,
        *,
        target_branch_id: str,
        archive_source_branch: Optional[bool] = SENTINEL,
        force: Optional[bool] = SENTINEL,
        conflict_resolutions: Union[List[ConflictResolution], None] = SENTINEL,
        source_tip_id: Union[str, None] = SENTINEL,
        target_tip_id: Union[str, None] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> Awaitable[Any]:
        """
        Merge a branch into a target branch. If both branches changed the same field, the merge returns 409 unless `conflict_resolutions` settles every conflict the merge preview reports, or `force` is set.

        Parameters
        ----------
        agent_id : str
            The id of an agent. This is returned on agent creation.

        source_branch_id : str
            Unique identifier for the source branch to merge from.

        target_branch_id : str
            The ID of the target branch to merge into.

        archive_source_branch : typing.Optional[bool]
            Whether to archive the source branch after merging

        force : typing.Optional[bool]
            Keep the source branch's value for every conflict instead of sending `conflict_resolutions`

        conflict_resolutions : typing.Optional[typing.Sequence[ConflictResolution]]
            Side to keep, or custom text where the conflict accepts it, for each conflict the preview reported. A merge or rebase with conflicts is rejected unless there is one for every conflict, sent with both tip ids. On a merge it can't be combined with `force`, which lets the source win every conflict instead.

        source_tip_id : typing.Optional[str]
            Source branch tip version the conflicts were resolved against (`source_tip_version_id` of the preview). The request fails with 409 if the branch moved since.

        target_tip_id : typing.Optional[str]
            Target branch tip version the conflicts were resolved against (`target_tip_version_id` of the preview). The request fails with 409 if the branch moved since.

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
            await client.agents.branches.merge(
                agent_id="agent_3701k3ttaq12ewp8b7qv5rfyszkz",
                source_branch_id="agtbrch_8901k4t9z5defmb8vh3e9361y7nj",
                target_branch_id="agtbrch_8901k4t9z5defmb8vh3e9361y7nj",
                conflict_resolutions=[
                    {
                        "conflict_id": "conversation_config:agent.first_message",
                        "choice": "source"
                    }
                ],
            )


        asyncio.run(main())
        """
        return to_async(super().merge)(
            agent_id,
            source_branch_id,
            target_branch_id=target_branch_id,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "archive_source_branch": archive_source_branch,
                        "force": force,
                        "conflict_resolutions": conflict_resolutions,
                        "source_tip_id": source_tip_id,
                        "target_tip_id": target_tip_id,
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
    ) -> Awaitable[MergePreviewResponseModel]:
        """
        Returns the result of pulling changes from a source branch (defaults to main) into the given branch without performing it. When `conflicts` is not empty, the rebase itself is rejected unless `conflict_resolutions` settles every conflict; until then the returned configuration keeps the given branch's side of each conflict.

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
        MergePreviewResponseModel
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
            await client.agents.branches.preview_rebase(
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

    def rebase(  # type: ignore[override]
        self,
        agent_id: str,
        branch_id: str,
        *,
        conflict_resolutions: Union[List[ConflictResolution], None] = SENTINEL,
        branch_tip_id: Union[str, None] = SENTINEL,
        source_tip_id: Union[str, None] = SENTINEL,
        source_branch_id: Union[str, None] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> Awaitable[Any]:
        """
        Pull changes from a source branch (defaults to main) into this branch as a new version. If both branches changed the same field, the rebase returns 409 unless `conflict_resolutions` settles every conflict the rebase preview reports. Callers with only propose access can pull into their own branch from its parent branch (their default source).

        Parameters
        ----------
        agent_id : str
            The id of an agent. This is returned on agent creation.

        branch_id : str
            Unique identifier for the source branch to merge from.

        conflict_resolutions : typing.Optional[typing.Sequence[ConflictResolution]]
            Side to keep, or custom text where the conflict accepts it, for each conflict the preview reported. A merge or rebase with conflicts is rejected unless there is one for every conflict, sent with both tip ids. On a merge it can't be combined with `force`, which lets the source win every conflict instead.

        branch_tip_id : typing.Optional[str]
            Tip version of the branch being rebased (`source_tip_version_id` of the rebase preview) the conflicts were resolved against. The request fails with 409 if it moved since.

        source_tip_id : typing.Optional[str]
            Tip version of the branch the changes are pulled from (`source_branch_id`, the main branch by default; `target_tip_version_id` of the rebase preview) the conflicts were resolved against. The request fails with 409 if it moved since.

        source_branch_id : typing.Optional[str]
            The ID of the branch to pull changes from. Defaults to the agent's main branch.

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
            await client.agents.branches.rebase(
                agent_id="agent_3701k3ttaq12ewp8b7qv5rfyszkz",
                branch_id="agtbrch_8901k4t9z5defmb8vh3e9361y7nj",
                source_branch_id="source_branch_id",
                conflict_resolutions=[
                    {
                        "conflict_id": "conversation_config:agent.first_message",
                        "choice": "source"
                    }
                ],
            )


        asyncio.run(main())
        """
        return to_async(super().rebase)(
            agent_id,
            branch_id,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "conflict_resolutions": conflict_resolutions,
                        "branch_tip_id": branch_tip_id,
                        "source_tip_id": source_tip_id,
                        "source_branch_id": source_branch_id,
                    }.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )

    def revert(  # type: ignore[override]
        self,
        agent_id: str,
        branch_id: str,
        *,
        version_id: str,
        expected_tip_version_id: str,
        request_options: Optional[RequestOptions] = None,
    ) -> Awaitable[Any]:
        """
        Commit a new version on the branch with the content of an earlier version of the agent. The request fails with 409 if the branch tip is no longer `expected_tip_version_id`.

        Parameters
        ----------
        agent_id : str
            The id of an agent. This is returned on agent creation.

        branch_id : str
            Unique identifier for the branch.

        version_id : str
            Version of the agent whose content the branch goes back to.

        expected_tip_version_id : str
            Tip version of the branch the caller last saw. If the branch has a different tip when the revert runs, nothing changes and the request fails with 409 `branch_tip_changed`: load the branch again and retry.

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
            await client.agents.branches.revert(
                agent_id="agent_3701k3ttaq12ewp8b7qv5rfyszkz",
                branch_id="agtbrch_8901k4t9z5defmb8vh3e9361y7nj",
                version_id="agtvrsn_0901k4aafjxxfxt93gd841r7tv5t",
                expected_tip_version_id="agtvrsn_0901k4aafjxxfxt93gd841r7tv5t",
            )


        asyncio.run(main())
        """
        return to_async(super().revert)(
            agent_id,
            branch_id,
            version_id=version_id,
            expected_tip_version_id=expected_tip_version_id,
            request_options=request_options,
        )


class AsyncRawBranchesClient:
    """
    Async raw-response client for AsyncBranchesClient.
    """

    def __init__(self, client: AsyncBranchesClient):
        self._client = client
        self._client_wrapper = client._client_wrapper

    async def list(
        self,
        agent_id: str,
        *,
        include_archived: Union[bool, None] = SENTINEL,
        limit: Union[int, None] = SENTINEL,
        page: Union[int, None] = SENTINEL,
        include_commit_status: Union[bool, None] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[ListResponseAgentBranchSummary]:
        data = await AsyncBranchesClient.list(
            self._client,
            agent_id,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "include_archived": include_archived,
                        "limit": limit,
                        "page": page,
                        "include_commit_status": include_commit_status,
                    }.items()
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
        parent_version_id: str,
        name: str,
        description: str,
        conversation_config: Union[dict, None] = SENTINEL,
        platform_settings: Union[dict, None] = SENTINEL,
        workflow: Optional[AgentWorkflowRequestModel] = SENTINEL,
        include_draft: Optional[bool] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[CreateAgentBranchResponseModel]:
        data = await AsyncBranchesClient.create(
            self._client,
            agent_id,
            parent_version_id=parent_version_id,
            name=name,
            description=description,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "conversation_config": conversation_config,
                        "platform_settings": platform_settings,
                        "workflow": workflow,
                        "include_draft": include_draft,
                    }.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)

    async def get(
        self,
        agent_id: str,
        branch_id: str,
        *,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[AgentBranchResponse]:
        data = await AsyncBranchesClient.get(
            self._client, agent_id, branch_id, request_options=request_options
        )
        return HttpResponse(data=data, response=self._client._last_response)

    async def update(
        self,
        agent_id: str,
        branch_id: str,
        *,
        name: Union[str, None] = SENTINEL,
        description: Union[str, None] = SENTINEL,
        is_archived: Union[bool, None] = SENTINEL,
        protection_status: Optional[BranchProtectionStatus] = SENTINEL,
        auto_rebase: Union[bool, None] = SENTINEL,
        sync_branch_id: Union[str, None] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[AgentBranchResponse]:
        data = await AsyncBranchesClient.update(
            self._client,
            agent_id,
            branch_id,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "name": name,
                        "description": description,
                        "is_archived": is_archived,
                        "protection_status": protection_status,
                        "auto_rebase": auto_rebase,
                        "sync_branch_id": sync_branch_id,
                    }.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)

    async def preview_merge(
        self,
        agent_id: str,
        source_branch_id: str,
        *,
        target_branch_id: str,
        force: Union[bool, None] = SENTINEL,
        include_procedure_generated_workflow_elements: Union[bool, None] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[MergePreviewResponseModel]:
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

    async def merge(
        self,
        agent_id: str,
        source_branch_id: str,
        *,
        target_branch_id: str,
        archive_source_branch: Optional[bool] = SENTINEL,
        force: Optional[bool] = SENTINEL,
        conflict_resolutions: Union[List[ConflictResolution], None] = SENTINEL,
        source_tip_id: Union[str, None] = SENTINEL,
        target_tip_id: Union[str, None] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[Any]:
        data = await AsyncBranchesClient.merge(
            self._client,
            agent_id,
            source_branch_id,
            target_branch_id=target_branch_id,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "archive_source_branch": archive_source_branch,
                        "force": force,
                        "conflict_resolutions": conflict_resolutions,
                        "source_tip_id": source_tip_id,
                        "target_tip_id": target_tip_id,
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
    ) -> HttpResponse[MergePreviewResponseModel]:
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

    async def rebase(
        self,
        agent_id: str,
        branch_id: str,
        *,
        conflict_resolutions: Union[List[ConflictResolution], None] = SENTINEL,
        branch_tip_id: Union[str, None] = SENTINEL,
        source_tip_id: Union[str, None] = SENTINEL,
        source_branch_id: Union[str, None] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[Any]:
        data = await AsyncBranchesClient.rebase(
            self._client,
            agent_id,
            branch_id,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "conflict_resolutions": conflict_resolutions,
                        "branch_tip_id": branch_tip_id,
                        "source_tip_id": source_tip_id,
                        "source_branch_id": source_branch_id,
                    }.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)

    async def revert(
        self,
        agent_id: str,
        branch_id: str,
        *,
        version_id: str,
        expected_tip_version_id: str,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[Any]:
        data = await AsyncBranchesClient.revert(
            self._client,
            agent_id,
            branch_id,
            version_id=version_id,
            expected_tip_version_id=expected_tip_version_id,
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)
