from typing import Any, Optional, cast as _typing_cast, List, Union
from ...services.utils.validator import Validator
from ...services.utils.base_service import BaseService
from ...types.utils.sentinel import SENTINEL
from ...types.utils.cast_models import cast_models
from ...types.utils.base_model import construct_lenient
from ...types import (
    AddIssueCommentRequestModel,
    AddTurnCommentRequestModel,
    AgentIssuePriority,
    AgentIssueResponseModel,
    AgentIssueSortBy,
    AgentIssueSource,
    AgentIssueStatus,
    AssignableUserResponseModel,
    CreateAgentIssueRequestModel,
    CreateManualIssueRequestModel,
    GetAgentIssuesPageResponseModel,
    HttpValidationError,
    MergeAgentIssuesRequestModel,
    PatchAgentIssueRequestModel,
)
from ...net.transport.serializer import Serializer
from ...net.transport.http_response import HttpResponse
from ...net.sdk_config import should_validate_response
from ...net.sdk_config import SdkConfig
from ...net.environment.environment import ElevenLabsEnvironment
from ...core.request_options import RequestOptions
from ...services.async_.utils.to_async import to_async
from typing import Awaitable


class TriageTicketsClient(BaseService):
    """
    Fern-style resource client for TriageTicketsClient.
    Exposes this resource's endpoints and, when the resource has sub-resources, lazy
    accessors to its child clients (`client.<parent>.<child>.method(...)`).
    Inherits authentication, base-url and request handling from BaseService.
    """

    def __init__(self, *args, **kwargs):
        """Initialize the resource client, its child clients and method-level configs."""
        super().__init__(*args, **kwargs)
        self._raw_client = self.with_raw_response
        self._list_config: SdkConfig = {}
        self._create_manual_config: SdkConfig = {}
        self._list_for_workspace_config: SdkConfig = {}
        self._create_config: SdkConfig = {}
        self._list_assignable_users_config: SdkConfig = {}
        self._get_config: SdkConfig = {}
        self._update_config: SdkConfig = {}
        self._delete_config: SdkConfig = {}
        self._add_comment_config: SdkConfig = {}
        self._merge_config: SdkConfig = {}
        self._add_turn_comment_config: SdkConfig = {}

    def set_list_config(self, config: SdkConfig):
        """
        Sets method-level configuration for list.

        :param SdkConfig config: Configuration dictionary to override service-level defaults.
        :return: The service instance for method chaining.
        """
        self._list_config = config
        return self

    def set_create_manual_config(self, config: SdkConfig):
        """
        Sets method-level configuration for create_manual.

        :param SdkConfig config: Configuration dictionary to override service-level defaults.
        :return: The service instance for method chaining.
        """
        self._create_manual_config = config
        return self

    def set_list_for_workspace_config(self, config: SdkConfig):
        """
        Sets method-level configuration for list_for_workspace.

        :param SdkConfig config: Configuration dictionary to override service-level defaults.
        :return: The service instance for method chaining.
        """
        self._list_for_workspace_config = config
        return self

    def set_create_config(self, config: SdkConfig):
        """
        Sets method-level configuration for create.

        :param SdkConfig config: Configuration dictionary to override service-level defaults.
        :return: The service instance for method chaining.
        """
        self._create_config = config
        return self

    def set_list_assignable_users_config(self, config: SdkConfig):
        """
        Sets method-level configuration for list_assignable_users.

        :param SdkConfig config: Configuration dictionary to override service-level defaults.
        :return: The service instance for method chaining.
        """
        self._list_assignable_users_config = config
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

    def set_delete_config(self, config: SdkConfig):
        """
        Sets method-level configuration for delete.

        :param SdkConfig config: Configuration dictionary to override service-level defaults.
        :return: The service instance for method chaining.
        """
        self._delete_config = config
        return self

    def set_add_comment_config(self, config: SdkConfig):
        """
        Sets method-level configuration for add_comment.

        :param SdkConfig config: Configuration dictionary to override service-level defaults.
        :return: The service instance for method chaining.
        """
        self._add_comment_config = config
        return self

    def set_merge_config(self, config: SdkConfig):
        """
        Sets method-level configuration for merge.

        :param SdkConfig config: Configuration dictionary to override service-level defaults.
        :return: The service instance for method chaining.
        """
        self._merge_config = config
        return self

    def set_add_turn_comment_config(self, config: SdkConfig):
        """
        Sets method-level configuration for add_turn_comment.

        :param SdkConfig config: Configuration dictionary to override service-level defaults.
        :return: The service instance for method chaining.
        """
        self._add_turn_comment_config = config
        return self

    @property
    def with_raw_response(self) -> "RawTriageTicketsClient":
        """
        Returns a raw-response client whose methods mirror this resource but return
        ``HttpResponse[T]`` (parsed body plus the raw status code and headers) instead of
        the bare deserialized body.
        """
        return RawTriageTicketsClient(self)

    @cast_models
    def list(
        self,
        agent_id: str,
        *,
        page_size: Union[int, None] = SENTINEL,
        conversation_id: Union[str, None] = SENTINEL,
        status: Union[AgentIssueStatus, None] = SENTINEL,
        sources: Union[List[AgentIssueSource], None] = SENTINEL,
        priorities: Union[List[AgentIssuePriority], None] = SENTINEL,
        sort_by: Union[AgentIssueSortBy, None] = SENTINEL,
        owner_user_id: Union[str, None] = SENTINEL,
        assignee_user_id: Union[str, None] = SENTINEL,
        label: Union[str, None] = SENTINEL,
        merged_into_issue_id: Union[str, None] = SENTINEL,
        merged_into_ticket_id: Union[str, None] = SENTINEL,
        search: Union[str, None] = SENTINEL,
        cursor: Union[str, None] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> GetAgentIssuesPageResponseModel:
        """
        List an agent's issues, ordered by most recently created first unless sorted by priority. These are issues about the agent's own performance on a conversation (to work on with Architect), not issues an agent opens for end users.

        Parameters
        ----------
        agent_id : str

        page_size : typing.Optional[int]
            How many agent issues to return. Can not exceed 100.

        conversation_id : typing.Optional[str]
            Filter agent issues by conversation id.

        status : typing.Optional[AgentIssueStatus]
            Filter agent issues by status.

        sources : typing.Optional[typing.Sequence[AgentIssueSource]]
            Filter agent issues by how they were raised (qa, agent, manual). Repeat the parameter to filter by multiple sources.

        priorities : typing.Optional[typing.Sequence[AgentIssuePriority]]
            Filter agent issues by priority. Repeat the parameter to filter by multiple priorities.

        sort_by : typing.Optional[AgentIssueSortBy]
            Order by most recently created, by priority (most urgent first, then most recently created), by most recently reported (the newest report merged into the agent issue, else its creation), or by report count (most reports merged into the agent issue first, then most recently created).

        owner_user_id : typing.Optional[str]
            Filter agent issues by creator. Use 'agent' for agent-raised issues.

        assignee_user_id : typing.Optional[str]
            Filter agent issues by assignee. Use 'unassigned' for issues with no assignee.

        label : typing.Optional[str]
            Filter agent issues by an exact label.

        merged_into_issue_id : typing.Optional[str]
            Filter agent issues merged into this issue.

        merged_into_ticket_id : typing.Optional[str]
            Deprecated: use `merged_into_issue_id`.

        search : typing.Optional[str]
            Case-insensitive free-text search across the agent issue's title, description, comments, and turn comments.

        cursor : typing.Optional[str]
            Used for fetching next page. Cursor is returned in the response.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetAgentIssuesPageResponseModel
            Successful Response

        Examples
        --------
        from elevenlabs import ElevenLabs
        from elevenlabs.environment import ElevenLabsEnvironment
        from elevenlabs.types import AgentIssueStatus, AgentIssueSortBy

        client = ElevenLabs(
            environment=ElevenLabsEnvironment.PRODUCTION,
        )
        client.agents.triage_tickets.list(
            agent_id="agent_id",
            page_size=100,
            conversation_id="conversation_id",
            status="open",
            sources=[
                "qa"
            ],
            priorities=[
                "low"
            ],
            sort_by="created_at",
            owner_user_id="owner_user_id",
            assignee_user_id="assignee_user_id",
            label="label",
            merged_into_issue_id="merged_into_issue_id",
            merged_into_ticket_id="merged_into_ticket_id",
            search="search",
            cursor="cursor",
        )
        """

        Validator(str).validate(agent_id, "agent_id")
        Validator(int).is_optional().is_nullable().validate(page_size, "page_size")
        Validator(str).is_optional().is_nullable().validate(
            conversation_id, "conversation_id"
        )
        Validator(AgentIssueStatus).is_optional().is_nullable().validate(
            status, "status"
        )
        Validator(AgentIssueSource).is_array().is_optional().is_nullable().validate(
            sources, "sources"
        )
        Validator(AgentIssuePriority).is_array().is_optional().is_nullable().validate(
            priorities, "priorities"
        )
        Validator(AgentIssueSortBy).is_optional().is_nullable().validate(
            sort_by, "sort_by"
        )
        Validator(str).is_optional().is_nullable().validate(
            owner_user_id, "owner_user_id"
        )
        Validator(str).is_optional().is_nullable().validate(
            assignee_user_id, "assignee_user_id"
        )
        Validator(str).is_optional().is_nullable().validate(label, "label")
        Validator(str).is_optional().is_nullable().validate(
            merged_into_issue_id, "merged_into_issue_id"
        )
        Validator(str).is_optional().is_nullable().validate(
            merged_into_ticket_id, "merged_into_ticket_id"
        )
        Validator(str).is_optional().is_nullable().validate(search, "search")
        Validator(str).is_optional().is_nullable().validate(cursor, "cursor")

        resolved_config = self._get_resolved_config(self._list_config, request_options)

        serialized_request = (
            Serializer(
                f"{self._resolve_base_url(resolved_config) or ElevenLabsEnvironment.DEFAULT.url}/v1/convai/agents/{{agent_id}}/triage-tickets",
                [],
                resolved_config,
            )
            .add_header("xi-api-key", self._global_headers.get("xi-api-key"))
            .add_path("agent_id", agent_id)
            .add_query("page_size", page_size)
            .add_query("conversation_id", conversation_id)
            .add_query("status", status)
            .add_query("sources", sources)
            .add_query("priorities", priorities)
            .add_query("sort_by", sort_by)
            .add_query("owner_user_id", owner_user_id)
            .add_query("assignee_user_id", assignee_user_id)
            .add_query("label", label)
            .add_query("merged_into_issue_id", merged_into_issue_id)
            .add_query("merged_into_ticket_id", merged_into_ticket_id)
            .add_query("search", search)
            .add_query("cursor", cursor)
            .serialize()
            .set_method("GET")
        )

        response, _response_status, _ = self.send_request(serialized_request)
        return _typing_cast(
            GetAgentIssuesPageResponseModel,
            (
                None
                if response in (b"", "")
                else (
                    GetAgentIssuesPageResponseModel.model_validate(response)
                    if should_validate_response(resolved_config)
                    else construct_lenient(GetAgentIssuesPageResponseModel, response)
                )
            ),
        )

    @cast_models
    def create_manual(
        self,
        agent_id: str,
        *,
        request: CreateManualIssueRequestModel,
        request_options: Optional[RequestOptions] = None,
    ) -> AgentIssueResponseModel:
        """
        Manually raise a follow-up issue against an agent, not tied to any conversation (for example a task like 'add the KB about X'). Without a title, one is derived from the comment. Requires viewer access to the agent.

        Parameters
        ----------
        agent_id : str

        request : CreateManualIssueRequestModel

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AgentIssueResponseModel
            Successful Response

        Examples
        --------
        from elevenlabs import ElevenLabs
        from elevenlabs.environment import ElevenLabsEnvironment
        from elevenlabs.types import CreateManualIssueRequestModel

        client = ElevenLabs(
            environment=ElevenLabsEnvironment.PRODUCTION,
        )
        client.agents.triage_tickets.create_manual(
            agent_id="agent_id",
            request=CreateManualIssueRequestModel(
                qa_comment="qa_comment"
            ),
        )
        """

        Validator(str).validate(agent_id, "agent_id")

        resolved_config = self._get_resolved_config(
            self._create_manual_config, request_options
        )

        request_body = request
        Validator(CreateManualIssueRequestModel).validate(request_body, "request_body")
        serialized_request = (
            Serializer(
                f"{self._resolve_base_url(resolved_config) or ElevenLabsEnvironment.DEFAULT.url}/v1/convai/agents/{{agent_id}}/triage-tickets",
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
            AgentIssueResponseModel,
            (
                None
                if response in (b"", "")
                else (
                    AgentIssueResponseModel.model_validate(response)
                    if should_validate_response(resolved_config)
                    else construct_lenient(AgentIssueResponseModel, response)
                )
            ),
        )

    @cast_models
    def list_for_workspace(
        self,
        *,
        page_size: Union[int, None] = SENTINEL,
        agent_id: Union[str, None] = SENTINEL,
        conversation_id: Union[str, None] = SENTINEL,
        status: Union[AgentIssueStatus, None] = SENTINEL,
        sources: Union[List[AgentIssueSource], None] = SENTINEL,
        priorities: Union[List[AgentIssuePriority], None] = SENTINEL,
        sort_by: Union[AgentIssueSortBy, None] = SENTINEL,
        owner_user_id: Union[str, None] = SENTINEL,
        assignee_user_id: Union[str, None] = SENTINEL,
        label: Union[str, None] = SENTINEL,
        merged_into_issue_id: Union[str, None] = SENTINEL,
        merged_into_ticket_id: Union[str, None] = SENTINEL,
        search: Union[str, None] = SENTINEL,
        cursor: Union[str, None] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> GetAgentIssuesPageResponseModel:
        """
        List agent issues across every agent in the workspace, ordered by most recently created first. Use this to build a workspace-wide view (for example, issues assigned to the caller). Supports the same filters, sorting and search as the per-agent endpoint. Issues for agents the caller cannot access are omitted.

        Parameters
        ----------
        page_size : typing.Optional[int]
            How many agent issues to return. Can not exceed 100.

        agent_id : typing.Optional[str]
            Only issues for this agent.

        conversation_id : typing.Optional[str]
            Filter agent issues by conversation id.

        status : typing.Optional[AgentIssueStatus]
            Filter agent issues by status.

        sources : typing.Optional[typing.Sequence[AgentIssueSource]]
            Filter agent issues by how they were raised (qa, agent, manual). Repeat the parameter to filter by multiple sources.

        priorities : typing.Optional[typing.Sequence[AgentIssuePriority]]
            Filter agent issues by priority. Repeat the parameter to filter by multiple priorities.

        sort_by : typing.Optional[AgentIssueSortBy]
            Order by most recently created, by priority (most urgent first, then most recently created), by most recently reported (the newest report merged into the agent issue, else its creation), or by report count (most reports merged into the agent issue first, then most recently created).

        owner_user_id : typing.Optional[str]
            Filter agent issues by creator. Use 'agent' for agent-raised issues.

        assignee_user_id : typing.Optional[str]
            Filter agent issues by assignee. Use 'unassigned' for issues with no assignee.

        label : typing.Optional[str]
            Filter agent issues by an exact label.

        merged_into_issue_id : typing.Optional[str]
            Filter agent issues merged into this issue.

        merged_into_ticket_id : typing.Optional[str]
            Deprecated: use `merged_into_issue_id`.

        search : typing.Optional[str]
            Case-insensitive free-text search across the agent issue's title, description, comments, and turn comments.

        cursor : typing.Optional[str]
            Used for fetching next page. Cursor is returned in the response.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetAgentIssuesPageResponseModel
            Successful Response

        Examples
        --------
        from elevenlabs import ElevenLabs
        from elevenlabs.environment import ElevenLabsEnvironment
        from elevenlabs.types import AgentIssueStatus, AgentIssueSortBy

        client = ElevenLabs(
            environment=ElevenLabsEnvironment.PRODUCTION,
        )
        client.agents.triage_tickets.list_for_workspace(
            page_size=100,
            agent_id="agent_id",
            conversation_id="conversation_id",
            status="open",
            sources=[
                "qa"
            ],
            priorities=[
                "low"
            ],
            sort_by="created_at",
            owner_user_id="owner_user_id",
            assignee_user_id="assignee_user_id",
            label="label",
            merged_into_issue_id="merged_into_issue_id",
            merged_into_ticket_id="merged_into_ticket_id",
            search="search",
            cursor="cursor",
        )
        """

        Validator(int).is_optional().is_nullable().validate(page_size, "page_size")
        Validator(str).is_optional().is_nullable().validate(agent_id, "agent_id")
        Validator(str).is_optional().is_nullable().validate(
            conversation_id, "conversation_id"
        )
        Validator(AgentIssueStatus).is_optional().is_nullable().validate(
            status, "status"
        )
        Validator(AgentIssueSource).is_array().is_optional().is_nullable().validate(
            sources, "sources"
        )
        Validator(AgentIssuePriority).is_array().is_optional().is_nullable().validate(
            priorities, "priorities"
        )
        Validator(AgentIssueSortBy).is_optional().is_nullable().validate(
            sort_by, "sort_by"
        )
        Validator(str).is_optional().is_nullable().validate(
            owner_user_id, "owner_user_id"
        )
        Validator(str).is_optional().is_nullable().validate(
            assignee_user_id, "assignee_user_id"
        )
        Validator(str).is_optional().is_nullable().validate(label, "label")
        Validator(str).is_optional().is_nullable().validate(
            merged_into_issue_id, "merged_into_issue_id"
        )
        Validator(str).is_optional().is_nullable().validate(
            merged_into_ticket_id, "merged_into_ticket_id"
        )
        Validator(str).is_optional().is_nullable().validate(search, "search")
        Validator(str).is_optional().is_nullable().validate(cursor, "cursor")

        resolved_config = self._get_resolved_config(
            self._list_for_workspace_config, request_options
        )

        serialized_request = (
            Serializer(
                f"{self._resolve_base_url(resolved_config) or ElevenLabsEnvironment.DEFAULT.url}/v1/convai/triage-tickets",
                [],
                resolved_config,
            )
            .add_header("xi-api-key", self._global_headers.get("xi-api-key"))
            .add_query("page_size", page_size)
            .add_query("agent_id", agent_id)
            .add_query("conversation_id", conversation_id)
            .add_query("status", status)
            .add_query("sources", sources)
            .add_query("priorities", priorities)
            .add_query("sort_by", sort_by)
            .add_query("owner_user_id", owner_user_id)
            .add_query("assignee_user_id", assignee_user_id)
            .add_query("label", label)
            .add_query("merged_into_issue_id", merged_into_issue_id)
            .add_query("merged_into_ticket_id", merged_into_ticket_id)
            .add_query("search", search)
            .add_query("cursor", cursor)
            .serialize()
            .set_method("GET")
        )

        response, _response_status, _ = self.send_request(serialized_request)
        return _typing_cast(
            GetAgentIssuesPageResponseModel,
            (
                None
                if response in (b"", "")
                else (
                    GetAgentIssuesPageResponseModel.model_validate(response)
                    if should_validate_response(resolved_config)
                    else construct_lenient(GetAgentIssuesPageResponseModel, response)
                )
            ),
        )

    @cast_models
    def create(
        self,
        *,
        request: CreateAgentIssueRequestModel,
        request_options: Optional[RequestOptions] = None,
    ) -> AgentIssueResponseModel:
        """
        Raise an issue about an agent's performance on a conversation, to work on with Architect. Provide an overall comment and/or turn-level comments describing what went wrong.

        Parameters
        ----------
        request : CreateAgentIssueRequestModel

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AgentIssueResponseModel
            Successful Response

        Examples
        --------
        from elevenlabs import ElevenLabs
        from elevenlabs.environment import ElevenLabsEnvironment
        from elevenlabs.types import CreateAgentIssueRequestModel

        client = ElevenLabs(
            environment=ElevenLabsEnvironment.PRODUCTION,
        )
        client.agents.triage_tickets.create(
            request=CreateAgentIssueRequestModel(
                conversation_id="conversation_id"
            ),
        )
        """

        resolved_config = self._get_resolved_config(
            self._create_config, request_options
        )

        request_body = request
        Validator(CreateAgentIssueRequestModel).validate(request_body, "request_body")
        serialized_request = (
            Serializer(
                f"{self._resolve_base_url(resolved_config) or ElevenLabsEnvironment.DEFAULT.url}/v1/convai/triage-tickets",
                [],
                resolved_config,
            )
            .add_header("xi-api-key", self._global_headers.get("xi-api-key"))
            .serialize()
            .set_method("POST")
            .set_body(request_body)
        )

        response, status, _ = self.send_request(serialized_request)
        return _typing_cast(
            AgentIssueResponseModel,
            (
                None
                if response in (b"", "")
                else (
                    AgentIssueResponseModel.model_validate(response)
                    if should_validate_response(resolved_config)
                    else construct_lenient(AgentIssueResponseModel, response)
                )
            ),
        )

    @cast_models
    def list_assignable_users(
        self, agent_id: str, *, request_options: Optional[RequestOptions] = None
    ) -> List[AssignableUserResponseModel]:
        """
        All non-service-account workspace members, each flagged with whether they currently have at least viewer access to the agent. Members without access are included (not filtered out) so the UI can offer them as an assignee and prompt to grant access first.

        Parameters
        ----------
        agent_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[AssignableUserResponseModel]
            Successful Response

        Examples
        --------
        from elevenlabs import ElevenLabs
        from elevenlabs.environment import ElevenLabsEnvironment

        client = ElevenLabs(
            environment=ElevenLabsEnvironment.PRODUCTION,
        )
        client.agents.triage_tickets.list_assignable_users(
            agent_id="agent_id",
        )
        """

        Validator(str).validate(agent_id, "agent_id")

        resolved_config = self._get_resolved_config(
            self._list_assignable_users_config, request_options
        )

        serialized_request = (
            Serializer(
                f"{self._resolve_base_url(resolved_config) or ElevenLabsEnvironment.DEFAULT.url}/v1/convai/agents/{{agent_id}}/triage-tickets/assignable-users",
                [],
                resolved_config,
            )
            .add_header("xi-api-key", self._global_headers.get("xi-api-key"))
            .add_path("agent_id", agent_id)
            .serialize()
            .set_method("GET")
        )

        response, status, _ = self.send_request(serialized_request)
        return _typing_cast(
            List[AssignableUserResponseModel],
            (
                [
                    AssignableUserResponseModel.model_validate(item)
                    for item in (response if isinstance(response, list) else [])
                ]
                if should_validate_response(resolved_config)
                else construct_lenient(
                    List[AssignableUserResponseModel],
                    (response if isinstance(response, list) else []),
                )
            ),
        )

    @cast_models
    def get(
        self,
        agentqa_ticket_id: str,
        *,
        request_options: Optional[RequestOptions] = None,
    ) -> AgentIssueResponseModel:
        """
        Get an agent issue by ID.

        Parameters
        ----------
        agentqa_ticket_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AgentIssueResponseModel
            Successful Response

        Examples
        --------
        from elevenlabs import ElevenLabs
        from elevenlabs.environment import ElevenLabsEnvironment

        client = ElevenLabs(
            environment=ElevenLabsEnvironment.PRODUCTION,
        )
        client.agents.triage_tickets.get(
            agentqa_ticket_id="agentqa_ticket_id",
        )
        """

        Validator(str).validate(agentqa_ticket_id, "agentqa_ticket_id")

        resolved_config = self._get_resolved_config(self._get_config, request_options)

        serialized_request = (
            Serializer(
                f"{self._resolve_base_url(resolved_config) or ElevenLabsEnvironment.DEFAULT.url}/v1/convai/triage-tickets/{{agentqa_ticket_id}}",
                [],
                resolved_config,
            )
            .add_header("xi-api-key", self._global_headers.get("xi-api-key"))
            .add_path("agentqa_ticket_id", agentqa_ticket_id)
            .serialize()
            .set_method("GET")
        )

        response, status, _ = self.send_request(serialized_request)
        return _typing_cast(
            AgentIssueResponseModel,
            (
                None
                if response in (b"", "")
                else (
                    AgentIssueResponseModel.model_validate(response)
                    if should_validate_response(resolved_config)
                    else construct_lenient(AgentIssueResponseModel, response)
                )
            ),
        )

    @cast_models
    def update(
        self,
        agentqa_ticket_id: str,
        *,
        request: PatchAgentIssueRequestModel,
        request_options: Optional[RequestOptions] = None,
    ) -> AgentIssueResponseModel:
        """
        Update an agent issue's title, comment, status, priority, labels, and/or assignee. Requires viewer access to the issue's agent.

        Parameters
        ----------
        agentqa_ticket_id : str

        request : PatchAgentIssueRequestModel

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AgentIssueResponseModel
            Successful Response

        Examples
        --------
        from elevenlabs import ElevenLabs
        from elevenlabs.environment import ElevenLabsEnvironment
        from elevenlabs.types import PatchAgentIssueRequestModel

        client = ElevenLabs(
            environment=ElevenLabsEnvironment.PRODUCTION,
        )
        client.agents.triage_tickets.update(
            agentqa_ticket_id="agentqa_ticket_id",
            request=PatchAgentIssueRequestModel(

            ),
        )
        """

        Validator(str).validate(agentqa_ticket_id, "agentqa_ticket_id")

        resolved_config = self._get_resolved_config(
            self._update_config, request_options
        )

        request_body = request
        Validator(PatchAgentIssueRequestModel).validate(request_body, "request_body")
        serialized_request = (
            Serializer(
                f"{self._resolve_base_url(resolved_config) or ElevenLabsEnvironment.DEFAULT.url}/v1/convai/triage-tickets/{{agentqa_ticket_id}}",
                [],
                resolved_config,
            )
            .add_header("xi-api-key", self._global_headers.get("xi-api-key"))
            .add_path("agentqa_ticket_id", agentqa_ticket_id)
            .serialize()
            .set_method("PATCH")
            .set_body(request_body)
        )

        response, status, _ = self.send_request(serialized_request)
        return _typing_cast(
            AgentIssueResponseModel,
            (
                None
                if response in (b"", "")
                else (
                    AgentIssueResponseModel.model_validate(response)
                    if should_validate_response(resolved_config)
                    else construct_lenient(AgentIssueResponseModel, response)
                )
            ),
        )

    @cast_models
    def delete(
        self,
        agentqa_ticket_id: str,
        *,
        request_options: Optional[RequestOptions] = None,
    ) -> None:
        """
        Delete an agent issue. Restricted to the issue creator or a workspace admin.

        Parameters
        ----------
        agentqa_ticket_id : str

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
        client.agents.triage_tickets.delete(
            agentqa_ticket_id="agentqa_ticket_id",
        )
        """

        Validator(str).validate(agentqa_ticket_id, "agentqa_ticket_id")

        resolved_config = self._get_resolved_config(
            self._delete_config, request_options
        )

        serialized_request = (
            Serializer(
                f"{self._resolve_base_url(resolved_config) or ElevenLabsEnvironment.DEFAULT.url}/v1/convai/triage-tickets/{{agentqa_ticket_id}}",
                [],
                resolved_config,
            )
            .add_header("xi-api-key", self._global_headers.get("xi-api-key"))
            .add_path("agentqa_ticket_id", agentqa_ticket_id)
            .serialize()
            .set_method("DELETE")
        )

        response, status, content = self.send_request(serialized_request)

    @cast_models
    def add_comment(
        self,
        agentqa_ticket_id: str,
        *,
        request: AddIssueCommentRequestModel,
        request_options: Optional[RequestOptions] = None,
    ) -> AgentIssueResponseModel:
        """
        Append a comment discussing how to resolve the agent issue. Requires viewer access to the issue's agent.

        Parameters
        ----------
        agentqa_ticket_id : str

        request : AddIssueCommentRequestModel

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AgentIssueResponseModel
            Successful Response

        Examples
        --------
        from elevenlabs import ElevenLabs
        from elevenlabs.environment import ElevenLabsEnvironment
        from elevenlabs.types import AddIssueCommentRequestModel

        client = ElevenLabs(
            environment=ElevenLabsEnvironment.PRODUCTION,
        )
        client.agents.triage_tickets.add_comment(
            agentqa_ticket_id="agentqa_ticket_id",
            request=AddIssueCommentRequestModel(
                comment="comment"
            ),
        )
        """

        Validator(str).validate(agentqa_ticket_id, "agentqa_ticket_id")

        resolved_config = self._get_resolved_config(
            self._add_comment_config, request_options
        )

        request_body = request
        Validator(AddIssueCommentRequestModel).validate(request_body, "request_body")
        serialized_request = (
            Serializer(
                f"{self._resolve_base_url(resolved_config) or ElevenLabsEnvironment.DEFAULT.url}/v1/convai/triage-tickets/{{agentqa_ticket_id}}/comments",
                [],
                resolved_config,
            )
            .add_header("xi-api-key", self._global_headers.get("xi-api-key"))
            .add_path("agentqa_ticket_id", agentqa_ticket_id)
            .serialize()
            .set_method("POST")
            .set_body(request_body)
        )

        response, status, _ = self.send_request(serialized_request)
        return _typing_cast(
            AgentIssueResponseModel,
            (
                None
                if response in (b"", "")
                else (
                    AgentIssueResponseModel.model_validate(response)
                    if should_validate_response(resolved_config)
                    else construct_lenient(AgentIssueResponseModel, response)
                )
            ),
        )

    @cast_models
    def merge(
        self,
        agentqa_ticket_id: str,
        *,
        request: MergeAgentIssuesRequestModel,
        request_options: Optional[RequestOptions] = None,
    ) -> AgentIssueResponseModel:
        """
        Merge other open issues of the same agent into this pending, in-progress, or resolved one. Their conversations move onto this issue, its priority is raised to the highest among them, and they are kept with status 'merged'. Requires viewer access to the issue's agent.

        Parameters
        ----------
        agentqa_ticket_id : str

        request : MergeAgentIssuesRequestModel

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AgentIssueResponseModel
            Successful Response

        Examples
        --------
        from elevenlabs import ElevenLabs
        from elevenlabs.environment import ElevenLabsEnvironment
        from elevenlabs.types import MergeAgentIssuesRequestModel

        client = ElevenLabs(
            environment=ElevenLabsEnvironment.PRODUCTION,
        )
        client.agents.triage_tickets.merge(
            agentqa_ticket_id="agentqa_ticket_id",
            request=MergeAgentIssuesRequestModel(
                source_issue_ids=[
                    "source_issue_ids"
                ]
            ),
        )
        """

        Validator(str).validate(agentqa_ticket_id, "agentqa_ticket_id")

        resolved_config = self._get_resolved_config(self._merge_config, request_options)

        request_body = request
        Validator(MergeAgentIssuesRequestModel).validate(request_body, "request_body")
        serialized_request = (
            Serializer(
                f"{self._resolve_base_url(resolved_config) or ElevenLabsEnvironment.DEFAULT.url}/v1/convai/triage-tickets/{{agentqa_ticket_id}}/merge",
                [],
                resolved_config,
            )
            .add_header("xi-api-key", self._global_headers.get("xi-api-key"))
            .add_path("agentqa_ticket_id", agentqa_ticket_id)
            .serialize()
            .set_method("POST")
            .set_body(request_body)
        )

        response, status, _ = self.send_request(serialized_request)
        return _typing_cast(
            AgentIssueResponseModel,
            (
                None
                if response in (b"", "")
                else (
                    AgentIssueResponseModel.model_validate(response)
                    if should_validate_response(resolved_config)
                    else construct_lenient(AgentIssueResponseModel, response)
                )
            ),
        )

    @cast_models
    def add_turn_comment(
        self,
        agentqa_ticket_id: str,
        *,
        request: AddTurnCommentRequestModel,
        request_options: Optional[RequestOptions] = None,
    ) -> AgentIssueResponseModel:
        """
        Append a turn-level comment to an agent issue. Requires viewer access to the issue's agent.

        Parameters
        ----------
        agentqa_ticket_id : str

        request : AddTurnCommentRequestModel

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AgentIssueResponseModel
            Successful Response

        Examples
        --------
        from elevenlabs import ElevenLabs
        from elevenlabs.environment import ElevenLabsEnvironment
        from elevenlabs.types import AddTurnCommentRequestModel

        client = ElevenLabs(
            environment=ElevenLabsEnvironment.PRODUCTION,
        )
        client.agents.triage_tickets.add_turn_comment(
            agentqa_ticket_id="agentqa_ticket_id",
            request=AddTurnCommentRequestModel(
                turn_index=10,
                comment="comment"
            ),
        )
        """

        Validator(str).validate(agentqa_ticket_id, "agentqa_ticket_id")

        resolved_config = self._get_resolved_config(
            self._add_turn_comment_config, request_options
        )

        request_body = request
        Validator(AddTurnCommentRequestModel).validate(request_body, "request_body")
        serialized_request = (
            Serializer(
                f"{self._resolve_base_url(resolved_config) or ElevenLabsEnvironment.DEFAULT.url}/v1/convai/triage-tickets/{{agentqa_ticket_id}}/turn-comments",
                [],
                resolved_config,
            )
            .add_header("xi-api-key", self._global_headers.get("xi-api-key"))
            .add_path("agentqa_ticket_id", agentqa_ticket_id)
            .serialize()
            .set_method("POST")
            .set_body(request_body)
        )

        response, status, _ = self.send_request(serialized_request)
        return _typing_cast(
            AgentIssueResponseModel,
            (
                None
                if response in (b"", "")
                else (
                    AgentIssueResponseModel.model_validate(response)
                    if should_validate_response(resolved_config)
                    else construct_lenient(AgentIssueResponseModel, response)
                )
            ),
        )


class RawTriageTicketsClient:
    """
    Raw-response client for TriageTicketsClient.

    Each method delegates to the matching :class:`TriageTicketsClient` method and wraps the result in
    an ``HttpResponse[T]`` so callers can read ``.data`` alongside ``.status_code`` and
    ``.headers``.
    """

    def __init__(self, client: TriageTicketsClient):
        self._client = client
        self._client_wrapper = client._client_wrapper

    def list(
        self,
        agent_id: str,
        *,
        page_size: Union[int, None] = SENTINEL,
        conversation_id: Union[str, None] = SENTINEL,
        status: Union[AgentIssueStatus, None] = SENTINEL,
        sources: Union[List[AgentIssueSource], None] = SENTINEL,
        priorities: Union[List[AgentIssuePriority], None] = SENTINEL,
        sort_by: Union[AgentIssueSortBy, None] = SENTINEL,
        owner_user_id: Union[str, None] = SENTINEL,
        assignee_user_id: Union[str, None] = SENTINEL,
        label: Union[str, None] = SENTINEL,
        merged_into_issue_id: Union[str, None] = SENTINEL,
        merged_into_ticket_id: Union[str, None] = SENTINEL,
        search: Union[str, None] = SENTINEL,
        cursor: Union[str, None] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[GetAgentIssuesPageResponseModel]:
        data = TriageTicketsClient.list(
            self._client,
            agent_id,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "page_size": page_size,
                        "conversation_id": conversation_id,
                        "status": status,
                        "sources": sources,
                        "priorities": priorities,
                        "sort_by": sort_by,
                        "owner_user_id": owner_user_id,
                        "assignee_user_id": assignee_user_id,
                        "label": label,
                        "merged_into_issue_id": merged_into_issue_id,
                        "merged_into_ticket_id": merged_into_ticket_id,
                        "search": search,
                        "cursor": cursor,
                    }.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)

    def create_manual(
        self,
        agent_id: str,
        *,
        request: CreateManualIssueRequestModel,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[AgentIssueResponseModel]:
        data = TriageTicketsClient.create_manual(
            self._client, agent_id, request=request, request_options=request_options
        )
        return HttpResponse(data=data, response=self._client._last_response)

    def list_for_workspace(
        self,
        *,
        page_size: Union[int, None] = SENTINEL,
        agent_id: Union[str, None] = SENTINEL,
        conversation_id: Union[str, None] = SENTINEL,
        status: Union[AgentIssueStatus, None] = SENTINEL,
        sources: Union[List[AgentIssueSource], None] = SENTINEL,
        priorities: Union[List[AgentIssuePriority], None] = SENTINEL,
        sort_by: Union[AgentIssueSortBy, None] = SENTINEL,
        owner_user_id: Union[str, None] = SENTINEL,
        assignee_user_id: Union[str, None] = SENTINEL,
        label: Union[str, None] = SENTINEL,
        merged_into_issue_id: Union[str, None] = SENTINEL,
        merged_into_ticket_id: Union[str, None] = SENTINEL,
        search: Union[str, None] = SENTINEL,
        cursor: Union[str, None] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[GetAgentIssuesPageResponseModel]:
        data = TriageTicketsClient.list_for_workspace(
            self._client,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "page_size": page_size,
                        "agent_id": agent_id,
                        "conversation_id": conversation_id,
                        "status": status,
                        "sources": sources,
                        "priorities": priorities,
                        "sort_by": sort_by,
                        "owner_user_id": owner_user_id,
                        "assignee_user_id": assignee_user_id,
                        "label": label,
                        "merged_into_issue_id": merged_into_issue_id,
                        "merged_into_ticket_id": merged_into_ticket_id,
                        "search": search,
                        "cursor": cursor,
                    }.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)

    def create(
        self,
        *,
        request: CreateAgentIssueRequestModel,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[AgentIssueResponseModel]:
        data = TriageTicketsClient.create(
            self._client, request=request, request_options=request_options
        )
        return HttpResponse(data=data, response=self._client._last_response)

    def list_assignable_users(
        self, agent_id: str, *, request_options: Optional[RequestOptions] = None
    ) -> HttpResponse[List[AssignableUserResponseModel]]:
        data = TriageTicketsClient.list_assignable_users(
            self._client, agent_id, request_options=request_options
        )
        return HttpResponse(data=data, response=self._client._last_response)

    def get(
        self,
        agentqa_ticket_id: str,
        *,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[AgentIssueResponseModel]:
        data = TriageTicketsClient.get(
            self._client, agentqa_ticket_id, request_options=request_options
        )
        return HttpResponse(data=data, response=self._client._last_response)

    def update(
        self,
        agentqa_ticket_id: str,
        *,
        request: PatchAgentIssueRequestModel,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[AgentIssueResponseModel]:
        data = TriageTicketsClient.update(
            self._client,
            agentqa_ticket_id,
            request=request,
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)

    def delete(
        self,
        agentqa_ticket_id: str,
        *,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[None]:
        TriageTicketsClient.delete(
            self._client, agentqa_ticket_id, request_options=request_options
        )
        return HttpResponse(data=None, response=self._client._last_response)

    def add_comment(
        self,
        agentqa_ticket_id: str,
        *,
        request: AddIssueCommentRequestModel,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[AgentIssueResponseModel]:
        data = TriageTicketsClient.add_comment(
            self._client,
            agentqa_ticket_id,
            request=request,
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)

    def merge(
        self,
        agentqa_ticket_id: str,
        *,
        request: MergeAgentIssuesRequestModel,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[AgentIssueResponseModel]:
        data = TriageTicketsClient.merge(
            self._client,
            agentqa_ticket_id,
            request=request,
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)

    def add_turn_comment(
        self,
        agentqa_ticket_id: str,
        *,
        request: AddTurnCommentRequestModel,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[AgentIssueResponseModel]:
        data = TriageTicketsClient.add_turn_comment(
            self._client,
            agentqa_ticket_id,
            request=request,
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)


class AsyncTriageTicketsClient(TriageTicketsClient):
    """
    Async wrapper for TriageTicketsClient. Mirrors the sync client's endpoints (awaitable) and, for a
    resource with sub-resources, its lazy child accessors (returning the async child clients).
    """

    @property
    def with_raw_response(self) -> "AsyncRawTriageTicketsClient":  # type: ignore[override]
        """
        Returns an async raw-response client whose methods mirror this resource but return
        ``HttpResponse[T]`` (parsed body plus the raw status code and headers).
        """
        return AsyncRawTriageTicketsClient(self)

    def list(  # type: ignore[override]
        self,
        agent_id: str,
        *,
        page_size: Union[int, None] = SENTINEL,
        conversation_id: Union[str, None] = SENTINEL,
        status: Union[AgentIssueStatus, None] = SENTINEL,
        sources: Union[List[AgentIssueSource], None] = SENTINEL,
        priorities: Union[List[AgentIssuePriority], None] = SENTINEL,
        sort_by: Union[AgentIssueSortBy, None] = SENTINEL,
        owner_user_id: Union[str, None] = SENTINEL,
        assignee_user_id: Union[str, None] = SENTINEL,
        label: Union[str, None] = SENTINEL,
        merged_into_issue_id: Union[str, None] = SENTINEL,
        merged_into_ticket_id: Union[str, None] = SENTINEL,
        search: Union[str, None] = SENTINEL,
        cursor: Union[str, None] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> Awaitable[GetAgentIssuesPageResponseModel]:
        """
        List an agent's issues, ordered by most recently created first unless sorted by priority. These are issues about the agent's own performance on a conversation (to work on with Architect), not issues an agent opens for end users.

        Parameters
        ----------
        agent_id : str

        page_size : typing.Optional[int]
            How many agent issues to return. Can not exceed 100.

        conversation_id : typing.Optional[str]
            Filter agent issues by conversation id.

        status : typing.Optional[AgentIssueStatus]
            Filter agent issues by status.

        sources : typing.Optional[typing.Sequence[AgentIssueSource]]
            Filter agent issues by how they were raised (qa, agent, manual). Repeat the parameter to filter by multiple sources.

        priorities : typing.Optional[typing.Sequence[AgentIssuePriority]]
            Filter agent issues by priority. Repeat the parameter to filter by multiple priorities.

        sort_by : typing.Optional[AgentIssueSortBy]
            Order by most recently created, by priority (most urgent first, then most recently created), by most recently reported (the newest report merged into the agent issue, else its creation), or by report count (most reports merged into the agent issue first, then most recently created).

        owner_user_id : typing.Optional[str]
            Filter agent issues by creator. Use 'agent' for agent-raised issues.

        assignee_user_id : typing.Optional[str]
            Filter agent issues by assignee. Use 'unassigned' for issues with no assignee.

        label : typing.Optional[str]
            Filter agent issues by an exact label.

        merged_into_issue_id : typing.Optional[str]
            Filter agent issues merged into this issue.

        merged_into_ticket_id : typing.Optional[str]
            Deprecated: use `merged_into_issue_id`.

        search : typing.Optional[str]
            Case-insensitive free-text search across the agent issue's title, description, comments, and turn comments.

        cursor : typing.Optional[str]
            Used for fetching next page. Cursor is returned in the response.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetAgentIssuesPageResponseModel
            Successful Response

        Examples
        --------
        import asyncio

        from elevenlabs import AsyncElevenLabs
        from elevenlabs.environment import ElevenLabsEnvironment
        from elevenlabs.types import AgentIssueStatus, AgentIssueSortBy

        client = AsyncElevenLabs(
            environment=ElevenLabsEnvironment.PRODUCTION,
        )


        async def main() -> None:
            await client.agents.triage_tickets.list(
                agent_id="agent_id",
                page_size=100,
                conversation_id="conversation_id",
                status="open",
                sources=[
                    "qa"
                ],
                priorities=[
                    "low"
                ],
                sort_by="created_at",
                owner_user_id="owner_user_id",
                assignee_user_id="assignee_user_id",
                label="label",
                merged_into_issue_id="merged_into_issue_id",
                merged_into_ticket_id="merged_into_ticket_id",
                search="search",
                cursor="cursor",
            )


        asyncio.run(main())
        """
        return to_async(super().list)(
            agent_id,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "page_size": page_size,
                        "conversation_id": conversation_id,
                        "status": status,
                        "sources": sources,
                        "priorities": priorities,
                        "sort_by": sort_by,
                        "owner_user_id": owner_user_id,
                        "assignee_user_id": assignee_user_id,
                        "label": label,
                        "merged_into_issue_id": merged_into_issue_id,
                        "merged_into_ticket_id": merged_into_ticket_id,
                        "search": search,
                        "cursor": cursor,
                    }.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )

    def create_manual(  # type: ignore[override]
        self,
        agent_id: str,
        *,
        request: CreateManualIssueRequestModel,
        request_options: Optional[RequestOptions] = None,
    ) -> Awaitable[AgentIssueResponseModel]:
        """
        Manually raise a follow-up issue against an agent, not tied to any conversation (for example a task like 'add the KB about X'). Without a title, one is derived from the comment. Requires viewer access to the agent.

        Parameters
        ----------
        agent_id : str

        request : CreateManualIssueRequestModel

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AgentIssueResponseModel
            Successful Response

        Examples
        --------
        import asyncio

        from elevenlabs import AsyncElevenLabs
        from elevenlabs.environment import ElevenLabsEnvironment
        from elevenlabs.types import CreateManualIssueRequestModel

        client = AsyncElevenLabs(
            environment=ElevenLabsEnvironment.PRODUCTION,
        )


        async def main() -> None:
            await client.agents.triage_tickets.create_manual(
                agent_id="agent_id",
                request=CreateManualIssueRequestModel(
                    qa_comment="qa_comment"
                ),
            )


        asyncio.run(main())
        """
        return to_async(super().create_manual)(
            agent_id, request=request, request_options=request_options
        )

    def list_for_workspace(  # type: ignore[override]
        self,
        *,
        page_size: Union[int, None] = SENTINEL,
        agent_id: Union[str, None] = SENTINEL,
        conversation_id: Union[str, None] = SENTINEL,
        status: Union[AgentIssueStatus, None] = SENTINEL,
        sources: Union[List[AgentIssueSource], None] = SENTINEL,
        priorities: Union[List[AgentIssuePriority], None] = SENTINEL,
        sort_by: Union[AgentIssueSortBy, None] = SENTINEL,
        owner_user_id: Union[str, None] = SENTINEL,
        assignee_user_id: Union[str, None] = SENTINEL,
        label: Union[str, None] = SENTINEL,
        merged_into_issue_id: Union[str, None] = SENTINEL,
        merged_into_ticket_id: Union[str, None] = SENTINEL,
        search: Union[str, None] = SENTINEL,
        cursor: Union[str, None] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> Awaitable[GetAgentIssuesPageResponseModel]:
        """
        List agent issues across every agent in the workspace, ordered by most recently created first. Use this to build a workspace-wide view (for example, issues assigned to the caller). Supports the same filters, sorting and search as the per-agent endpoint. Issues for agents the caller cannot access are omitted.

        Parameters
        ----------
        page_size : typing.Optional[int]
            How many agent issues to return. Can not exceed 100.

        agent_id : typing.Optional[str]
            Only issues for this agent.

        conversation_id : typing.Optional[str]
            Filter agent issues by conversation id.

        status : typing.Optional[AgentIssueStatus]
            Filter agent issues by status.

        sources : typing.Optional[typing.Sequence[AgentIssueSource]]
            Filter agent issues by how they were raised (qa, agent, manual). Repeat the parameter to filter by multiple sources.

        priorities : typing.Optional[typing.Sequence[AgentIssuePriority]]
            Filter agent issues by priority. Repeat the parameter to filter by multiple priorities.

        sort_by : typing.Optional[AgentIssueSortBy]
            Order by most recently created, by priority (most urgent first, then most recently created), by most recently reported (the newest report merged into the agent issue, else its creation), or by report count (most reports merged into the agent issue first, then most recently created).

        owner_user_id : typing.Optional[str]
            Filter agent issues by creator. Use 'agent' for agent-raised issues.

        assignee_user_id : typing.Optional[str]
            Filter agent issues by assignee. Use 'unassigned' for issues with no assignee.

        label : typing.Optional[str]
            Filter agent issues by an exact label.

        merged_into_issue_id : typing.Optional[str]
            Filter agent issues merged into this issue.

        merged_into_ticket_id : typing.Optional[str]
            Deprecated: use `merged_into_issue_id`.

        search : typing.Optional[str]
            Case-insensitive free-text search across the agent issue's title, description, comments, and turn comments.

        cursor : typing.Optional[str]
            Used for fetching next page. Cursor is returned in the response.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetAgentIssuesPageResponseModel
            Successful Response

        Examples
        --------
        import asyncio

        from elevenlabs import AsyncElevenLabs
        from elevenlabs.environment import ElevenLabsEnvironment
        from elevenlabs.types import AgentIssueStatus, AgentIssueSortBy

        client = AsyncElevenLabs(
            environment=ElevenLabsEnvironment.PRODUCTION,
        )


        async def main() -> None:
            await client.agents.triage_tickets.list_for_workspace(
                page_size=100,
                agent_id="agent_id",
                conversation_id="conversation_id",
                status="open",
                sources=[
                    "qa"
                ],
                priorities=[
                    "low"
                ],
                sort_by="created_at",
                owner_user_id="owner_user_id",
                assignee_user_id="assignee_user_id",
                label="label",
                merged_into_issue_id="merged_into_issue_id",
                merged_into_ticket_id="merged_into_ticket_id",
                search="search",
                cursor="cursor",
            )


        asyncio.run(main())
        """
        return to_async(super().list_for_workspace)(
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "page_size": page_size,
                        "agent_id": agent_id,
                        "conversation_id": conversation_id,
                        "status": status,
                        "sources": sources,
                        "priorities": priorities,
                        "sort_by": sort_by,
                        "owner_user_id": owner_user_id,
                        "assignee_user_id": assignee_user_id,
                        "label": label,
                        "merged_into_issue_id": merged_into_issue_id,
                        "merged_into_ticket_id": merged_into_ticket_id,
                        "search": search,
                        "cursor": cursor,
                    }.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )

    def create(  # type: ignore[override]
        self,
        *,
        request: CreateAgentIssueRequestModel,
        request_options: Optional[RequestOptions] = None,
    ) -> Awaitable[AgentIssueResponseModel]:
        """
        Raise an issue about an agent's performance on a conversation, to work on with Architect. Provide an overall comment and/or turn-level comments describing what went wrong.

        Parameters
        ----------
        request : CreateAgentIssueRequestModel

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AgentIssueResponseModel
            Successful Response

        Examples
        --------
        import asyncio

        from elevenlabs import AsyncElevenLabs
        from elevenlabs.environment import ElevenLabsEnvironment
        from elevenlabs.types import CreateAgentIssueRequestModel

        client = AsyncElevenLabs(
            environment=ElevenLabsEnvironment.PRODUCTION,
        )


        async def main() -> None:
            await client.agents.triage_tickets.create(
                request=CreateAgentIssueRequestModel(
                    conversation_id="conversation_id"
                ),
            )


        asyncio.run(main())
        """
        return to_async(super().create)(
            request=request, request_options=request_options
        )

    def list_assignable_users(  # type: ignore[override]
        self, agent_id: str, *, request_options: Optional[RequestOptions] = None
    ) -> Awaitable[List[AssignableUserResponseModel]]:
        """
        All non-service-account workspace members, each flagged with whether they currently have at least viewer access to the agent. Members without access are included (not filtered out) so the UI can offer them as an assignee and prompt to grant access first.

        Parameters
        ----------
        agent_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[AssignableUserResponseModel]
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
            await client.agents.triage_tickets.list_assignable_users(
                agent_id="agent_id",
            )


        asyncio.run(main())
        """
        return to_async(super().list_assignable_users)(
            agent_id, request_options=request_options
        )

    def get(  # type: ignore[override]
        self,
        agentqa_ticket_id: str,
        *,
        request_options: Optional[RequestOptions] = None,
    ) -> Awaitable[AgentIssueResponseModel]:
        """
        Get an agent issue by ID.

        Parameters
        ----------
        agentqa_ticket_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AgentIssueResponseModel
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
            await client.agents.triage_tickets.get(
                agentqa_ticket_id="agentqa_ticket_id",
            )


        asyncio.run(main())
        """
        return to_async(super().get)(agentqa_ticket_id, request_options=request_options)

    def update(  # type: ignore[override]
        self,
        agentqa_ticket_id: str,
        *,
        request: PatchAgentIssueRequestModel,
        request_options: Optional[RequestOptions] = None,
    ) -> Awaitable[AgentIssueResponseModel]:
        """
        Update an agent issue's title, comment, status, priority, labels, and/or assignee. Requires viewer access to the issue's agent.

        Parameters
        ----------
        agentqa_ticket_id : str

        request : PatchAgentIssueRequestModel

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AgentIssueResponseModel
            Successful Response

        Examples
        --------
        import asyncio

        from elevenlabs import AsyncElevenLabs
        from elevenlabs.environment import ElevenLabsEnvironment
        from elevenlabs.types import PatchAgentIssueRequestModel

        client = AsyncElevenLabs(
            environment=ElevenLabsEnvironment.PRODUCTION,
        )


        async def main() -> None:
            await client.agents.triage_tickets.update(
                agentqa_ticket_id="agentqa_ticket_id",
                request=PatchAgentIssueRequestModel(

                ),
            )


        asyncio.run(main())
        """
        return to_async(super().update)(
            agentqa_ticket_id, request=request, request_options=request_options
        )

    def delete(  # type: ignore[override]
        self,
        agentqa_ticket_id: str,
        *,
        request_options: Optional[RequestOptions] = None,
    ) -> Awaitable[None]:
        """
        Delete an agent issue. Restricted to the issue creator or a workspace admin.

        Parameters
        ----------
        agentqa_ticket_id : str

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
            await client.agents.triage_tickets.delete(
                agentqa_ticket_id="agentqa_ticket_id",
            )


        asyncio.run(main())
        """
        return to_async(super().delete)(
            agentqa_ticket_id, request_options=request_options
        )

    def add_comment(  # type: ignore[override]
        self,
        agentqa_ticket_id: str,
        *,
        request: AddIssueCommentRequestModel,
        request_options: Optional[RequestOptions] = None,
    ) -> Awaitable[AgentIssueResponseModel]:
        """
        Append a comment discussing how to resolve the agent issue. Requires viewer access to the issue's agent.

        Parameters
        ----------
        agentqa_ticket_id : str

        request : AddIssueCommentRequestModel

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AgentIssueResponseModel
            Successful Response

        Examples
        --------
        import asyncio

        from elevenlabs import AsyncElevenLabs
        from elevenlabs.environment import ElevenLabsEnvironment
        from elevenlabs.types import AddIssueCommentRequestModel

        client = AsyncElevenLabs(
            environment=ElevenLabsEnvironment.PRODUCTION,
        )


        async def main() -> None:
            await client.agents.triage_tickets.add_comment(
                agentqa_ticket_id="agentqa_ticket_id",
                request=AddIssueCommentRequestModel(
                    comment="comment"
                ),
            )


        asyncio.run(main())
        """
        return to_async(super().add_comment)(
            agentqa_ticket_id, request=request, request_options=request_options
        )

    def merge(  # type: ignore[override]
        self,
        agentqa_ticket_id: str,
        *,
        request: MergeAgentIssuesRequestModel,
        request_options: Optional[RequestOptions] = None,
    ) -> Awaitable[AgentIssueResponseModel]:
        """
        Merge other open issues of the same agent into this pending, in-progress, or resolved one. Their conversations move onto this issue, its priority is raised to the highest among them, and they are kept with status 'merged'. Requires viewer access to the issue's agent.

        Parameters
        ----------
        agentqa_ticket_id : str

        request : MergeAgentIssuesRequestModel

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AgentIssueResponseModel
            Successful Response

        Examples
        --------
        import asyncio

        from elevenlabs import AsyncElevenLabs
        from elevenlabs.environment import ElevenLabsEnvironment
        from elevenlabs.types import MergeAgentIssuesRequestModel

        client = AsyncElevenLabs(
            environment=ElevenLabsEnvironment.PRODUCTION,
        )


        async def main() -> None:
            await client.agents.triage_tickets.merge(
                agentqa_ticket_id="agentqa_ticket_id",
                request=MergeAgentIssuesRequestModel(
                    source_issue_ids=[
                        "source_issue_ids"
                    ]
                ),
            )


        asyncio.run(main())
        """
        return to_async(super().merge)(
            agentqa_ticket_id, request=request, request_options=request_options
        )

    def add_turn_comment(  # type: ignore[override]
        self,
        agentqa_ticket_id: str,
        *,
        request: AddTurnCommentRequestModel,
        request_options: Optional[RequestOptions] = None,
    ) -> Awaitable[AgentIssueResponseModel]:
        """
        Append a turn-level comment to an agent issue. Requires viewer access to the issue's agent.

        Parameters
        ----------
        agentqa_ticket_id : str

        request : AddTurnCommentRequestModel

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AgentIssueResponseModel
            Successful Response

        Examples
        --------
        import asyncio

        from elevenlabs import AsyncElevenLabs
        from elevenlabs.environment import ElevenLabsEnvironment
        from elevenlabs.types import AddTurnCommentRequestModel

        client = AsyncElevenLabs(
            environment=ElevenLabsEnvironment.PRODUCTION,
        )


        async def main() -> None:
            await client.agents.triage_tickets.add_turn_comment(
                agentqa_ticket_id="agentqa_ticket_id",
                request=AddTurnCommentRequestModel(
                    turn_index=10,
                    comment="comment"
                ),
            )


        asyncio.run(main())
        """
        return to_async(super().add_turn_comment)(
            agentqa_ticket_id, request=request, request_options=request_options
        )


class AsyncRawTriageTicketsClient:
    """
    Async raw-response client for AsyncTriageTicketsClient.
    """

    def __init__(self, client: AsyncTriageTicketsClient):
        self._client = client
        self._client_wrapper = client._client_wrapper

    async def list(
        self,
        agent_id: str,
        *,
        page_size: Union[int, None] = SENTINEL,
        conversation_id: Union[str, None] = SENTINEL,
        status: Union[AgentIssueStatus, None] = SENTINEL,
        sources: Union[List[AgentIssueSource], None] = SENTINEL,
        priorities: Union[List[AgentIssuePriority], None] = SENTINEL,
        sort_by: Union[AgentIssueSortBy, None] = SENTINEL,
        owner_user_id: Union[str, None] = SENTINEL,
        assignee_user_id: Union[str, None] = SENTINEL,
        label: Union[str, None] = SENTINEL,
        merged_into_issue_id: Union[str, None] = SENTINEL,
        merged_into_ticket_id: Union[str, None] = SENTINEL,
        search: Union[str, None] = SENTINEL,
        cursor: Union[str, None] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[GetAgentIssuesPageResponseModel]:
        data = await AsyncTriageTicketsClient.list(
            self._client,
            agent_id,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "page_size": page_size,
                        "conversation_id": conversation_id,
                        "status": status,
                        "sources": sources,
                        "priorities": priorities,
                        "sort_by": sort_by,
                        "owner_user_id": owner_user_id,
                        "assignee_user_id": assignee_user_id,
                        "label": label,
                        "merged_into_issue_id": merged_into_issue_id,
                        "merged_into_ticket_id": merged_into_ticket_id,
                        "search": search,
                        "cursor": cursor,
                    }.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)

    async def create_manual(
        self,
        agent_id: str,
        *,
        request: CreateManualIssueRequestModel,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[AgentIssueResponseModel]:
        data = await AsyncTriageTicketsClient.create_manual(
            self._client, agent_id, request=request, request_options=request_options
        )
        return HttpResponse(data=data, response=self._client._last_response)

    async def list_for_workspace(
        self,
        *,
        page_size: Union[int, None] = SENTINEL,
        agent_id: Union[str, None] = SENTINEL,
        conversation_id: Union[str, None] = SENTINEL,
        status: Union[AgentIssueStatus, None] = SENTINEL,
        sources: Union[List[AgentIssueSource], None] = SENTINEL,
        priorities: Union[List[AgentIssuePriority], None] = SENTINEL,
        sort_by: Union[AgentIssueSortBy, None] = SENTINEL,
        owner_user_id: Union[str, None] = SENTINEL,
        assignee_user_id: Union[str, None] = SENTINEL,
        label: Union[str, None] = SENTINEL,
        merged_into_issue_id: Union[str, None] = SENTINEL,
        merged_into_ticket_id: Union[str, None] = SENTINEL,
        search: Union[str, None] = SENTINEL,
        cursor: Union[str, None] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[GetAgentIssuesPageResponseModel]:
        data = await AsyncTriageTicketsClient.list_for_workspace(
            self._client,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "page_size": page_size,
                        "agent_id": agent_id,
                        "conversation_id": conversation_id,
                        "status": status,
                        "sources": sources,
                        "priorities": priorities,
                        "sort_by": sort_by,
                        "owner_user_id": owner_user_id,
                        "assignee_user_id": assignee_user_id,
                        "label": label,
                        "merged_into_issue_id": merged_into_issue_id,
                        "merged_into_ticket_id": merged_into_ticket_id,
                        "search": search,
                        "cursor": cursor,
                    }.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)

    async def create(
        self,
        *,
        request: CreateAgentIssueRequestModel,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[AgentIssueResponseModel]:
        data = await AsyncTriageTicketsClient.create(
            self._client, request=request, request_options=request_options
        )
        return HttpResponse(data=data, response=self._client._last_response)

    async def list_assignable_users(
        self, agent_id: str, *, request_options: Optional[RequestOptions] = None
    ) -> HttpResponse[List[AssignableUserResponseModel]]:
        data = await AsyncTriageTicketsClient.list_assignable_users(
            self._client, agent_id, request_options=request_options
        )
        return HttpResponse(data=data, response=self._client._last_response)

    async def get(
        self,
        agentqa_ticket_id: str,
        *,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[AgentIssueResponseModel]:
        data = await AsyncTriageTicketsClient.get(
            self._client, agentqa_ticket_id, request_options=request_options
        )
        return HttpResponse(data=data, response=self._client._last_response)

    async def update(
        self,
        agentqa_ticket_id: str,
        *,
        request: PatchAgentIssueRequestModel,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[AgentIssueResponseModel]:
        data = await AsyncTriageTicketsClient.update(
            self._client,
            agentqa_ticket_id,
            request=request,
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)

    async def delete(
        self,
        agentqa_ticket_id: str,
        *,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[None]:
        await AsyncTriageTicketsClient.delete(
            self._client, agentqa_ticket_id, request_options=request_options
        )
        return HttpResponse(data=None, response=self._client._last_response)

    async def add_comment(
        self,
        agentqa_ticket_id: str,
        *,
        request: AddIssueCommentRequestModel,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[AgentIssueResponseModel]:
        data = await AsyncTriageTicketsClient.add_comment(
            self._client,
            agentqa_ticket_id,
            request=request,
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)

    async def merge(
        self,
        agentqa_ticket_id: str,
        *,
        request: MergeAgentIssuesRequestModel,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[AgentIssueResponseModel]:
        data = await AsyncTriageTicketsClient.merge(
            self._client,
            agentqa_ticket_id,
            request=request,
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)

    async def add_turn_comment(
        self,
        agentqa_ticket_id: str,
        *,
        request: AddTurnCommentRequestModel,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[AgentIssueResponseModel]:
        data = await AsyncTriageTicketsClient.add_turn_comment(
            self._client,
            agentqa_ticket_id,
            request=request,
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)
