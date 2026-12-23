from typing import Any, Optional, cast as _typing_cast, List, Union
from ...services.utils.validator import Validator
from ...services.utils.base_service import BaseService
from ...types.utils.sentinel import SENTINEL
from ...types.utils.cast_models import cast_models
from ...types.utils.base_model import construct_lenient
from ...types.utils.base_model import build_request_model
from ...types import (
    AgentMergeProposalResponse,
    BodyCommentOnAMergeProposalV1ConvaiAgentsAgentIdMergeProposalsMergeProposalIdCommentsPost,
    BodyCreateAMergeProposalV1ConvaiAgentsAgentIdMergeProposalsPost,
    BodyMergeAMergeProposalV1ConvaiAgentsAgentIdMergeProposalsMergeProposalIdMergePost,
    BodyReviewAMergeProposalV1ConvaiAgentsAgentIdMergeProposalsMergeProposalIdReviewsPost,
    BodyUpdateAMergeProposalV1ConvaiAgentsAgentIdMergeProposalsMergeProposalIdPatch,
    CreateAgentMergeProposalResponseModel,
    HttpValidationError,
    MergeProposalReviewState,
    MergeProposalStatus,
    PaginatedResultAgentMergeProposalResponse,
)
from ...net.transport.serializer import Serializer
from ...net.transport.http_response import HttpResponse
from ...net.sdk_config import should_validate_response
from ...net.sdk_config import SdkConfig
from ...net.environment.environment import ElevenLabsEnvironment
from ...core.request_options import RequestOptions
from ...services.async_.utils.to_async import to_async
from typing import Awaitable


class MergeProposalsClient(BaseService):
    """
    Fern-style resource client for MergeProposalsClient.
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
        self._submit_review_config: SdkConfig = {}
        self._add_comment_config: SdkConfig = {}
        self._merge_config: SdkConfig = {}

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

    def set_submit_review_config(self, config: SdkConfig):
        """
        Sets method-level configuration for submit_review.

        :param SdkConfig config: Configuration dictionary to override service-level defaults.
        :return: The service instance for method chaining.
        """
        self._submit_review_config = config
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

    @property
    def with_raw_response(self) -> "RawMergeProposalsClient":
        """
        Returns a raw-response client whose methods mirror this resource but return
        ``HttpResponse[T]`` (parsed body plus the raw status code and headers) instead of
        the bare deserialized body.
        """
        return RawMergeProposalsClient(self)

    @cast_models
    def list(
        self,
        agent_id: str,
        *,
        status: Union[MergeProposalStatus, None] = SENTINEL,
        source_branch_id: Union[str, None] = SENTINEL,
        target_branch_id: Union[str, None] = SENTINEL,
        search: Union[str, None] = SENTINEL,
        page_size: Union[int, None] = SENTINEL,
        cursor: Union[str, None] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> PaginatedResultAgentMergeProposalResponse:
        """
        List the proposals for an agent, newest first.

        Parameters
        ----------
        agent_id : str
            The id of an agent. This is returned on agent creation.

        status : typing.Optional[MergeProposalStatus]
            Only return proposals with this status.

        source_branch_id : typing.Optional[str]
            Only return proposals with this source branch.

        target_branch_id : typing.Optional[str]
            Only return proposals with this target branch.

        search : typing.Optional[str]
            Case-insensitive substring match over title and description.

        page_size : typing.Optional[int]
            How many results at most should be returned

        cursor : typing.Optional[str]
            Used for fetching next page. Cursor is returned in the response.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PaginatedResultAgentMergeProposalResponse
            Successful Response

        Examples
        --------
        from elevenlabs import ElevenLabs
        from elevenlabs.environment import ElevenLabsEnvironment
        from elevenlabs.types import MergeProposalStatus

        client = ElevenLabs(
            environment=ElevenLabsEnvironment.PRODUCTION,
        )
        client.agents.merge_proposals.list(
            agent_id="agent_3701k3ttaq12ewp8b7qv5rfyszkz",
            status="open",
            source_branch_id="source_branch_id",
            target_branch_id="target_branch_id",
            search="search",
            page_size=100,
            cursor="cursor",
        )
        """

        Validator(str).validate(agent_id, "agent_id")
        Validator(MergeProposalStatus).is_optional().is_nullable().validate(
            status, "status"
        )
        Validator(str).is_optional().is_nullable().validate(
            source_branch_id, "source_branch_id"
        )
        Validator(str).is_optional().is_nullable().validate(
            target_branch_id, "target_branch_id"
        )
        Validator(str).is_optional().is_nullable().validate(search, "search")
        Validator(int).is_optional().is_nullable().validate(page_size, "page_size")
        Validator(str).is_optional().is_nullable().validate(cursor, "cursor")

        resolved_config = self._get_resolved_config(self._list_config, request_options)

        serialized_request = (
            Serializer(
                f"{self._resolve_base_url(resolved_config) or ElevenLabsEnvironment.DEFAULT.url}/v1/convai/agents/{{agent_id}}/merge-proposals",
                [],
                resolved_config,
            )
            .add_header("xi-api-key", self._global_headers.get("xi-api-key"))
            .add_path("agent_id", agent_id)
            .add_query("status", status)
            .add_query("source_branch_id", source_branch_id)
            .add_query("target_branch_id", target_branch_id)
            .add_query("search", search)
            .add_query("page_size", page_size)
            .add_query("cursor", cursor)
            .serialize()
            .set_method("GET")
        )

        response, _response_status, _ = self.send_request(serialized_request)
        return _typing_cast(
            PaginatedResultAgentMergeProposalResponse,
            (
                None
                if response in (b"", "")
                else (
                    PaginatedResultAgentMergeProposalResponse.model_validate(response)
                    if should_validate_response(resolved_config)
                    else construct_lenient(
                        PaginatedResultAgentMergeProposalResponse, response
                    )
                )
            ),
        )

    @cast_models
    def create(
        self,
        agent_id: str,
        *,
        source_branch_id: str,
        target_branch_id: str,
        title: str,
        description: Optional[str] = SENTINEL,
        requested_reviewer_user_ids: Union[List[str], None] = SENTINEL,
        issue_id: Union[str, None] = SENTINEL,
        triage_ticket_id: Union[str, None] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> CreateAgentMergeProposalResponseModel:
        """
        Create a request to merge a source branch into a target branch. Callers with only propose access can open a proposal from a branch they own into its parent. Merging requires write access to the target branch.

        Parameters
        ----------
        agent_id : str
            The id of an agent. This is returned on agent creation.

        source_branch_id : str
            Branch whose changes should be merged.

        target_branch_id : str
            Branch that should receive the changes.

        title : str
            Short title for the merge_proposal.

        description : typing.Optional[str]
            Optional longer description for reviewers.

        requested_reviewer_user_ids : typing.Optional[typing.Sequence[str]]
            User IDs to request a review from.

        issue_id : typing.Optional[str]
            Issue of this agent that the merge_proposal resolves. Merging it resolves the issue if still open.

        triage_ticket_id : typing.Optional[str]
            Deprecated: use `issue_id`.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CreateAgentMergeProposalResponseModel
            Successful Response

        Examples
        --------
        from elevenlabs import ElevenLabs
        from elevenlabs.environment import ElevenLabsEnvironment

        client = ElevenLabs(
            environment=ElevenLabsEnvironment.PRODUCTION,
        )
        client.agents.merge_proposals.create(
            agent_id="agent_3701k3ttaq12ewp8b7qv5rfyszkz",
            source_branch_id="source_branch_id",
            target_branch_id="target_branch_id",
            title="title",
        )
        """

        Validator(str).validate(agent_id, "agent_id")

        resolved_config = self._get_resolved_config(
            self._create_config, request_options
        )

        request_body = build_request_model(
            BodyCreateAMergeProposalV1ConvaiAgentsAgentIdMergeProposalsPost,
            source_branch_id=source_branch_id,
            target_branch_id=target_branch_id,
            title=title,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "description": description,
                        "requested_reviewer_user_ids": requested_reviewer_user_ids,
                        "issue_id": issue_id,
                        "triage_ticket_id": triage_ticket_id,
                    }.items()
                    if v is not SENTINEL
                }
            ),
        )
        Validator(
            BodyCreateAMergeProposalV1ConvaiAgentsAgentIdMergeProposalsPost
        ).validate(request_body, "request_body")
        serialized_request = (
            Serializer(
                f"{self._resolve_base_url(resolved_config) or ElevenLabsEnvironment.DEFAULT.url}/v1/convai/agents/{{agent_id}}/merge-proposals",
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
            CreateAgentMergeProposalResponseModel,
            (
                None
                if response in (b"", "")
                else (
                    CreateAgentMergeProposalResponseModel.model_validate(response)
                    if should_validate_response(resolved_config)
                    else construct_lenient(
                        CreateAgentMergeProposalResponseModel, response
                    )
                )
            ),
        )

    @cast_models
    def get(
        self,
        agent_id: str,
        merge_proposal_id: str,
        *,
        request_options: Optional[RequestOptions] = None,
    ) -> AgentMergeProposalResponse:
        """
        Get a single merge_proposal.

        Parameters
        ----------
        agent_id : str
            The id of an agent. This is returned on agent creation.

        merge_proposal_id : str
            Unique identifier for the merge_proposal.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AgentMergeProposalResponse
            Successful Response

        Examples
        --------
        from elevenlabs import ElevenLabs
        from elevenlabs.environment import ElevenLabsEnvironment

        client = ElevenLabs(
            environment=ElevenLabsEnvironment.PRODUCTION,
        )
        client.agents.merge_proposals.get(
            agent_id="agent_3701k3ttaq12ewp8b7qv5rfyszkz",
            merge_proposal_id="agtmprop_8901k4t9z5defmb8vh3e9361y7nj",
        )
        """

        Validator(str).validate(agent_id, "agent_id")
        Validator(str).validate(merge_proposal_id, "merge_proposal_id")

        resolved_config = self._get_resolved_config(self._get_config, request_options)

        serialized_request = (
            Serializer(
                f"{self._resolve_base_url(resolved_config) or ElevenLabsEnvironment.DEFAULT.url}/v1/convai/agents/{{agent_id}}/merge-proposals/{{merge_proposal_id}}",
                [],
                resolved_config,
            )
            .add_header("xi-api-key", self._global_headers.get("xi-api-key"))
            .add_path("agent_id", agent_id)
            .add_path("merge_proposal_id", merge_proposal_id)
            .serialize()
            .set_method("GET")
        )

        response, status, _ = self.send_request(serialized_request)
        return _typing_cast(
            AgentMergeProposalResponse,
            (
                None
                if response in (b"", "")
                else (
                    AgentMergeProposalResponse.model_validate(response)
                    if should_validate_response(resolved_config)
                    else construct_lenient(AgentMergeProposalResponse, response)
                )
            ),
        )

    @cast_models
    def update(
        self,
        agent_id: str,
        merge_proposal_id: str,
        *,
        title: Union[str, None] = SENTINEL,
        description: Union[str, None] = SENTINEL,
        requested_reviewer_user_ids: Union[List[str], None] = SENTINEL,
        close: Optional[bool] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> AgentMergeProposalResponse:
        """
        Edit an open merge_proposal's title or description, or close it. The author closing it is recorded as withdrawn; anyone else as rejected.

        Parameters
        ----------
        agent_id : str
            The id of an agent. This is returned on agent creation.

        merge_proposal_id : str
            Unique identifier for the merge_proposal.

        title : typing.Optional[str]
            New title for the merge_proposal.

        description : typing.Optional[str]
            New description for the merge_proposal.

        requested_reviewer_user_ids : typing.Optional[typing.Sequence[str]]
            Replacement list of user IDs to request a review from.

        close : typing.Optional[bool]
            When true, close the merge_proposal without merging.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AgentMergeProposalResponse
            Successful Response

        Examples
        --------
        from elevenlabs import ElevenLabs
        from elevenlabs.environment import ElevenLabsEnvironment

        client = ElevenLabs(
            environment=ElevenLabsEnvironment.PRODUCTION,
        )
        client.agents.merge_proposals.update(
            agent_id="agent_3701k3ttaq12ewp8b7qv5rfyszkz",
            merge_proposal_id="agtmprop_8901k4t9z5defmb8vh3e9361y7nj",
        )
        """

        Validator(str).validate(agent_id, "agent_id")
        Validator(str).validate(merge_proposal_id, "merge_proposal_id")

        resolved_config = self._get_resolved_config(
            self._update_config, request_options
        )

        request_body = build_request_model(
            BodyUpdateAMergeProposalV1ConvaiAgentsAgentIdMergeProposalsMergeProposalIdPatch,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "title": title,
                        "description": description,
                        "requested_reviewer_user_ids": requested_reviewer_user_ids,
                        "close": close,
                    }.items()
                    if v is not SENTINEL
                }
            ),
        )
        Validator(
            BodyUpdateAMergeProposalV1ConvaiAgentsAgentIdMergeProposalsMergeProposalIdPatch
        ).is_optional().validate(request_body, "request_body")
        serialized_request = (
            Serializer(
                f"{self._resolve_base_url(resolved_config) or ElevenLabsEnvironment.DEFAULT.url}/v1/convai/agents/{{agent_id}}/merge-proposals/{{merge_proposal_id}}",
                [],
                resolved_config,
            )
            .add_header("xi-api-key", self._global_headers.get("xi-api-key"))
            .add_path("agent_id", agent_id)
            .add_path("merge_proposal_id", merge_proposal_id)
            .serialize()
            .set_method("PATCH")
            .set_body(request_body)
        )

        response, status, _ = self.send_request(serialized_request)
        return _typing_cast(
            AgentMergeProposalResponse,
            (
                None
                if response in (b"", "")
                else (
                    AgentMergeProposalResponse.model_validate(response)
                    if should_validate_response(resolved_config)
                    else construct_lenient(AgentMergeProposalResponse, response)
                )
            ),
        )

    @cast_models
    def submit_review(
        self,
        agent_id: str,
        merge_proposal_id: str,
        *,
        state: MergeProposalReviewState,
        comment: Optional[str] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> AgentMergeProposalResponse:
        """
        Approve a merge_proposal or request changes on it. A user's latest review replaces their previous one. Non-admins need an approval from another user before the merge is allowed.

        Parameters
        ----------
        agent_id : str
            The id of an agent. This is returned on agent creation.

        merge_proposal_id : str
            Unique identifier for the merge_proposal.

        state : MergeProposalReviewState

        comment : typing.Optional[str]
            Optional comment to leave with the review.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AgentMergeProposalResponse
            Successful Response

        Examples
        --------
        from elevenlabs import ElevenLabs
        from elevenlabs.environment import ElevenLabsEnvironment

        client = ElevenLabs(
            environment=ElevenLabsEnvironment.PRODUCTION,
        )
        client.agents.merge_proposals.submit_review(
            agent_id="agent_3701k3ttaq12ewp8b7qv5rfyszkz",
            merge_proposal_id="agtmprop_8901k4t9z5defmb8vh3e9361y7nj",
            state="approved",
        )
        """

        Validator(str).validate(agent_id, "agent_id")
        Validator(str).validate(merge_proposal_id, "merge_proposal_id")

        resolved_config = self._get_resolved_config(
            self._submit_review_config, request_options
        )

        request_body = build_request_model(
            BodyReviewAMergeProposalV1ConvaiAgentsAgentIdMergeProposalsMergeProposalIdReviewsPost,
            state=state,
            **dict[str, Any](
                {k: v for k, v in {"comment": comment}.items() if v is not SENTINEL}
            ),
        )
        Validator(
            BodyReviewAMergeProposalV1ConvaiAgentsAgentIdMergeProposalsMergeProposalIdReviewsPost
        ).validate(request_body, "request_body")
        serialized_request = (
            Serializer(
                f"{self._resolve_base_url(resolved_config) or ElevenLabsEnvironment.DEFAULT.url}/v1/convai/agents/{{agent_id}}/merge-proposals/{{merge_proposal_id}}/reviews",
                [],
                resolved_config,
            )
            .add_header("xi-api-key", self._global_headers.get("xi-api-key"))
            .add_path("agent_id", agent_id)
            .add_path("merge_proposal_id", merge_proposal_id)
            .serialize()
            .set_method("POST")
            .set_body(request_body)
        )

        response, status, _ = self.send_request(serialized_request)
        return _typing_cast(
            AgentMergeProposalResponse,
            (
                None
                if response in (b"", "")
                else (
                    AgentMergeProposalResponse.model_validate(response)
                    if should_validate_response(resolved_config)
                    else construct_lenient(AgentMergeProposalResponse, response)
                )
            ),
        )

    @cast_models
    def add_comment(
        self,
        agent_id: str,
        merge_proposal_id: str,
        *,
        body: str,
        request_options: Optional[RequestOptions] = None,
    ) -> AgentMergeProposalResponse:
        """
        Leave a comment on a merge_proposal without recording a review verdict. Unlike reviews, comments accumulate and can still be added once the merge_proposal is merged or closed.

        Parameters
        ----------
        agent_id : str
            The id of an agent. This is returned on agent creation.

        merge_proposal_id : str
            Unique identifier for the merge_proposal.

        body : str
            The comment text. Markdown is supported.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AgentMergeProposalResponse
            Successful Response

        Examples
        --------
        from elevenlabs import ElevenLabs
        from elevenlabs.environment import ElevenLabsEnvironment

        client = ElevenLabs(
            environment=ElevenLabsEnvironment.PRODUCTION,
        )
        client.agents.merge_proposals.add_comment(
            agent_id="agent_3701k3ttaq12ewp8b7qv5rfyszkz",
            merge_proposal_id="agtmprop_8901k4t9z5defmb8vh3e9361y7nj",
            body="body",
        )
        """

        Validator(str).validate(agent_id, "agent_id")
        Validator(str).validate(merge_proposal_id, "merge_proposal_id")

        resolved_config = self._get_resolved_config(
            self._add_comment_config, request_options
        )

        request_body = build_request_model(
            BodyCommentOnAMergeProposalV1ConvaiAgentsAgentIdMergeProposalsMergeProposalIdCommentsPost,
            body=body,
        )
        Validator(
            BodyCommentOnAMergeProposalV1ConvaiAgentsAgentIdMergeProposalsMergeProposalIdCommentsPost
        ).validate(request_body, "request_body")
        serialized_request = (
            Serializer(
                f"{self._resolve_base_url(resolved_config) or ElevenLabsEnvironment.DEFAULT.url}/v1/convai/agents/{{agent_id}}/merge-proposals/{{merge_proposal_id}}/comments",
                [],
                resolved_config,
            )
            .add_header("xi-api-key", self._global_headers.get("xi-api-key"))
            .add_path("agent_id", agent_id)
            .add_path("merge_proposal_id", merge_proposal_id)
            .serialize()
            .set_method("POST")
            .set_body(request_body)
        )

        response, status, _ = self.send_request(serialized_request)
        return _typing_cast(
            AgentMergeProposalResponse,
            (
                None
                if response in (b"", "")
                else (
                    AgentMergeProposalResponse.model_validate(response)
                    if should_validate_response(resolved_config)
                    else construct_lenient(AgentMergeProposalResponse, response)
                )
            ),
        )

    @cast_models
    def merge(
        self,
        agent_id: str,
        merge_proposal_id: str,
        *,
        archive_source_branch: Optional[bool] = SENTINEL,
        force: Optional[bool] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> AgentMergeProposalResponse:
        """
        Execute the merge. The caller must have write access to the target branch (admins only, for a protected branch), so this is where a reviewer approves and merges a request opened by someone who could not.

        Parameters
        ----------
        agent_id : str
            The id of an agent. This is returned on agent creation.

        merge_proposal_id : str
            Unique identifier for the merge_proposal.

        archive_source_branch : typing.Optional[bool]
            Whether to archive the source branch after merging.

        force : typing.Optional[bool]
            Keep the source branch's value for every conflict.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AgentMergeProposalResponse
            Successful Response

        Examples
        --------
        from elevenlabs import ElevenLabs
        from elevenlabs.environment import ElevenLabsEnvironment

        client = ElevenLabs(
            environment=ElevenLabsEnvironment.PRODUCTION,
        )
        client.agents.merge_proposals.merge(
            agent_id="agent_3701k3ttaq12ewp8b7qv5rfyszkz",
            merge_proposal_id="agtmprop_8901k4t9z5defmb8vh3e9361y7nj",
        )
        """

        Validator(str).validate(agent_id, "agent_id")
        Validator(str).validate(merge_proposal_id, "merge_proposal_id")

        resolved_config = self._get_resolved_config(self._merge_config, request_options)

        request_body = build_request_model(
            BodyMergeAMergeProposalV1ConvaiAgentsAgentIdMergeProposalsMergeProposalIdMergePost,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "archive_source_branch": archive_source_branch,
                        "force": force,
                    }.items()
                    if v is not SENTINEL
                }
            ),
        )
        Validator(
            BodyMergeAMergeProposalV1ConvaiAgentsAgentIdMergeProposalsMergeProposalIdMergePost
        ).is_optional().validate(request_body, "request_body")
        serialized_request = (
            Serializer(
                f"{self._resolve_base_url(resolved_config) or ElevenLabsEnvironment.DEFAULT.url}/v1/convai/agents/{{agent_id}}/merge-proposals/{{merge_proposal_id}}/merge",
                [],
                resolved_config,
            )
            .add_header("xi-api-key", self._global_headers.get("xi-api-key"))
            .add_path("agent_id", agent_id)
            .add_path("merge_proposal_id", merge_proposal_id)
            .serialize()
            .set_method("POST")
            .set_body(request_body)
        )

        response, status, _ = self.send_request(serialized_request)
        return _typing_cast(
            AgentMergeProposalResponse,
            (
                None
                if response in (b"", "")
                else (
                    AgentMergeProposalResponse.model_validate(response)
                    if should_validate_response(resolved_config)
                    else construct_lenient(AgentMergeProposalResponse, response)
                )
            ),
        )


class RawMergeProposalsClient:
    """
    Raw-response client for MergeProposalsClient.

    Each method delegates to the matching :class:`MergeProposalsClient` method and wraps the result in
    an ``HttpResponse[T]`` so callers can read ``.data`` alongside ``.status_code`` and
    ``.headers``.
    """

    def __init__(self, client: MergeProposalsClient):
        self._client = client
        self._client_wrapper = client._client_wrapper

    def list(
        self,
        agent_id: str,
        *,
        status: Union[MergeProposalStatus, None] = SENTINEL,
        source_branch_id: Union[str, None] = SENTINEL,
        target_branch_id: Union[str, None] = SENTINEL,
        search: Union[str, None] = SENTINEL,
        page_size: Union[int, None] = SENTINEL,
        cursor: Union[str, None] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[PaginatedResultAgentMergeProposalResponse]:
        data = MergeProposalsClient.list(
            self._client,
            agent_id,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "status": status,
                        "source_branch_id": source_branch_id,
                        "target_branch_id": target_branch_id,
                        "search": search,
                        "page_size": page_size,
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
        agent_id: str,
        *,
        source_branch_id: str,
        target_branch_id: str,
        title: str,
        description: Optional[str] = SENTINEL,
        requested_reviewer_user_ids: Union[List[str], None] = SENTINEL,
        issue_id: Union[str, None] = SENTINEL,
        triage_ticket_id: Union[str, None] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[CreateAgentMergeProposalResponseModel]:
        data = MergeProposalsClient.create(
            self._client,
            agent_id,
            source_branch_id=source_branch_id,
            target_branch_id=target_branch_id,
            title=title,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "description": description,
                        "requested_reviewer_user_ids": requested_reviewer_user_ids,
                        "issue_id": issue_id,
                        "triage_ticket_id": triage_ticket_id,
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
        merge_proposal_id: str,
        *,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[AgentMergeProposalResponse]:
        data = MergeProposalsClient.get(
            self._client, agent_id, merge_proposal_id, request_options=request_options
        )
        return HttpResponse(data=data, response=self._client._last_response)

    def update(
        self,
        agent_id: str,
        merge_proposal_id: str,
        *,
        title: Union[str, None] = SENTINEL,
        description: Union[str, None] = SENTINEL,
        requested_reviewer_user_ids: Union[List[str], None] = SENTINEL,
        close: Optional[bool] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[AgentMergeProposalResponse]:
        data = MergeProposalsClient.update(
            self._client,
            agent_id,
            merge_proposal_id,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "title": title,
                        "description": description,
                        "requested_reviewer_user_ids": requested_reviewer_user_ids,
                        "close": close,
                    }.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)

    def submit_review(
        self,
        agent_id: str,
        merge_proposal_id: str,
        *,
        state: MergeProposalReviewState,
        comment: Optional[str] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[AgentMergeProposalResponse]:
        data = MergeProposalsClient.submit_review(
            self._client,
            agent_id,
            merge_proposal_id,
            state=state,
            **dict[str, Any](
                {k: v for k, v in {"comment": comment}.items() if v is not SENTINEL}
            ),
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)

    def add_comment(
        self,
        agent_id: str,
        merge_proposal_id: str,
        *,
        body: str,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[AgentMergeProposalResponse]:
        data = MergeProposalsClient.add_comment(
            self._client,
            agent_id,
            merge_proposal_id,
            body=body,
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)

    def merge(
        self,
        agent_id: str,
        merge_proposal_id: str,
        *,
        archive_source_branch: Optional[bool] = SENTINEL,
        force: Optional[bool] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[AgentMergeProposalResponse]:
        data = MergeProposalsClient.merge(
            self._client,
            agent_id,
            merge_proposal_id,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "archive_source_branch": archive_source_branch,
                        "force": force,
                    }.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)


class AsyncMergeProposalsClient(MergeProposalsClient):
    """
    Async wrapper for MergeProposalsClient. Mirrors the sync client's endpoints (awaitable) and, for a
    resource with sub-resources, its lazy child accessors (returning the async child clients).
    """

    @property
    def with_raw_response(self) -> "AsyncRawMergeProposalsClient":  # type: ignore[override]
        """
        Returns an async raw-response client whose methods mirror this resource but return
        ``HttpResponse[T]`` (parsed body plus the raw status code and headers).
        """
        return AsyncRawMergeProposalsClient(self)

    def list(  # type: ignore[override]
        self,
        agent_id: str,
        *,
        status: Union[MergeProposalStatus, None] = SENTINEL,
        source_branch_id: Union[str, None] = SENTINEL,
        target_branch_id: Union[str, None] = SENTINEL,
        search: Union[str, None] = SENTINEL,
        page_size: Union[int, None] = SENTINEL,
        cursor: Union[str, None] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> Awaitable[PaginatedResultAgentMergeProposalResponse]:
        """
        List the proposals for an agent, newest first.

        Parameters
        ----------
        agent_id : str
            The id of an agent. This is returned on agent creation.

        status : typing.Optional[MergeProposalStatus]
            Only return proposals with this status.

        source_branch_id : typing.Optional[str]
            Only return proposals with this source branch.

        target_branch_id : typing.Optional[str]
            Only return proposals with this target branch.

        search : typing.Optional[str]
            Case-insensitive substring match over title and description.

        page_size : typing.Optional[int]
            How many results at most should be returned

        cursor : typing.Optional[str]
            Used for fetching next page. Cursor is returned in the response.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PaginatedResultAgentMergeProposalResponse
            Successful Response

        Examples
        --------
        import asyncio

        from elevenlabs import AsyncElevenLabs
        from elevenlabs.environment import ElevenLabsEnvironment
        from elevenlabs.types import MergeProposalStatus

        client = AsyncElevenLabs(
            environment=ElevenLabsEnvironment.PRODUCTION,
        )


        async def main() -> None:
            await client.agents.merge_proposals.list(
                agent_id="agent_3701k3ttaq12ewp8b7qv5rfyszkz",
                status="open",
                source_branch_id="source_branch_id",
                target_branch_id="target_branch_id",
                search="search",
                page_size=100,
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
                        "status": status,
                        "source_branch_id": source_branch_id,
                        "target_branch_id": target_branch_id,
                        "search": search,
                        "page_size": page_size,
                        "cursor": cursor,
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
        source_branch_id: str,
        target_branch_id: str,
        title: str,
        description: Optional[str] = SENTINEL,
        requested_reviewer_user_ids: Union[List[str], None] = SENTINEL,
        issue_id: Union[str, None] = SENTINEL,
        triage_ticket_id: Union[str, None] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> Awaitable[CreateAgentMergeProposalResponseModel]:
        """
        Create a request to merge a source branch into a target branch. Callers with only propose access can open a proposal from a branch they own into its parent. Merging requires write access to the target branch.

        Parameters
        ----------
        agent_id : str
            The id of an agent. This is returned on agent creation.

        source_branch_id : str
            Branch whose changes should be merged.

        target_branch_id : str
            Branch that should receive the changes.

        title : str
            Short title for the merge_proposal.

        description : typing.Optional[str]
            Optional longer description for reviewers.

        requested_reviewer_user_ids : typing.Optional[typing.Sequence[str]]
            User IDs to request a review from.

        issue_id : typing.Optional[str]
            Issue of this agent that the merge_proposal resolves. Merging it resolves the issue if still open.

        triage_ticket_id : typing.Optional[str]
            Deprecated: use `issue_id`.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CreateAgentMergeProposalResponseModel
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
            await client.agents.merge_proposals.create(
                agent_id="agent_3701k3ttaq12ewp8b7qv5rfyszkz",
                source_branch_id="source_branch_id",
                target_branch_id="target_branch_id",
                title="title",
            )


        asyncio.run(main())
        """
        return to_async(super().create)(
            agent_id,
            source_branch_id=source_branch_id,
            target_branch_id=target_branch_id,
            title=title,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "description": description,
                        "requested_reviewer_user_ids": requested_reviewer_user_ids,
                        "issue_id": issue_id,
                        "triage_ticket_id": triage_ticket_id,
                    }.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )

    def get(  # type: ignore[override]
        self,
        agent_id: str,
        merge_proposal_id: str,
        *,
        request_options: Optional[RequestOptions] = None,
    ) -> Awaitable[AgentMergeProposalResponse]:
        """
        Get a single merge_proposal.

        Parameters
        ----------
        agent_id : str
            The id of an agent. This is returned on agent creation.

        merge_proposal_id : str
            Unique identifier for the merge_proposal.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AgentMergeProposalResponse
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
            await client.agents.merge_proposals.get(
                agent_id="agent_3701k3ttaq12ewp8b7qv5rfyszkz",
                merge_proposal_id="agtmprop_8901k4t9z5defmb8vh3e9361y7nj",
            )


        asyncio.run(main())
        """
        return to_async(super().get)(
            agent_id, merge_proposal_id, request_options=request_options
        )

    def update(  # type: ignore[override]
        self,
        agent_id: str,
        merge_proposal_id: str,
        *,
        title: Union[str, None] = SENTINEL,
        description: Union[str, None] = SENTINEL,
        requested_reviewer_user_ids: Union[List[str], None] = SENTINEL,
        close: Optional[bool] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> Awaitable[AgentMergeProposalResponse]:
        """
        Edit an open merge_proposal's title or description, or close it. The author closing it is recorded as withdrawn; anyone else as rejected.

        Parameters
        ----------
        agent_id : str
            The id of an agent. This is returned on agent creation.

        merge_proposal_id : str
            Unique identifier for the merge_proposal.

        title : typing.Optional[str]
            New title for the merge_proposal.

        description : typing.Optional[str]
            New description for the merge_proposal.

        requested_reviewer_user_ids : typing.Optional[typing.Sequence[str]]
            Replacement list of user IDs to request a review from.

        close : typing.Optional[bool]
            When true, close the merge_proposal without merging.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AgentMergeProposalResponse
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
            await client.agents.merge_proposals.update(
                agent_id="agent_3701k3ttaq12ewp8b7qv5rfyszkz",
                merge_proposal_id="agtmprop_8901k4t9z5defmb8vh3e9361y7nj",
            )


        asyncio.run(main())
        """
        return to_async(super().update)(
            agent_id,
            merge_proposal_id,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "title": title,
                        "description": description,
                        "requested_reviewer_user_ids": requested_reviewer_user_ids,
                        "close": close,
                    }.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )

    def submit_review(  # type: ignore[override]
        self,
        agent_id: str,
        merge_proposal_id: str,
        *,
        state: MergeProposalReviewState,
        comment: Optional[str] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> Awaitable[AgentMergeProposalResponse]:
        """
        Approve a merge_proposal or request changes on it. A user's latest review replaces their previous one. Non-admins need an approval from another user before the merge is allowed.

        Parameters
        ----------
        agent_id : str
            The id of an agent. This is returned on agent creation.

        merge_proposal_id : str
            Unique identifier for the merge_proposal.

        state : MergeProposalReviewState

        comment : typing.Optional[str]
            Optional comment to leave with the review.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AgentMergeProposalResponse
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
            await client.agents.merge_proposals.submit_review(
                agent_id="agent_3701k3ttaq12ewp8b7qv5rfyszkz",
                merge_proposal_id="agtmprop_8901k4t9z5defmb8vh3e9361y7nj",
                state="approved",
            )


        asyncio.run(main())
        """
        return to_async(super().submit_review)(
            agent_id,
            merge_proposal_id,
            state=state,
            **dict[str, Any](
                {k: v for k, v in {"comment": comment}.items() if v is not SENTINEL}
            ),
            request_options=request_options,
        )

    def add_comment(  # type: ignore[override]
        self,
        agent_id: str,
        merge_proposal_id: str,
        *,
        body: str,
        request_options: Optional[RequestOptions] = None,
    ) -> Awaitable[AgentMergeProposalResponse]:
        """
        Leave a comment on a merge_proposal without recording a review verdict. Unlike reviews, comments accumulate and can still be added once the merge_proposal is merged or closed.

        Parameters
        ----------
        agent_id : str
            The id of an agent. This is returned on agent creation.

        merge_proposal_id : str
            Unique identifier for the merge_proposal.

        body : str
            The comment text. Markdown is supported.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AgentMergeProposalResponse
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
            await client.agents.merge_proposals.add_comment(
                agent_id="agent_3701k3ttaq12ewp8b7qv5rfyszkz",
                merge_proposal_id="agtmprop_8901k4t9z5defmb8vh3e9361y7nj",
                body="body",
            )


        asyncio.run(main())
        """
        return to_async(super().add_comment)(
            agent_id, merge_proposal_id, body=body, request_options=request_options
        )

    def merge(  # type: ignore[override]
        self,
        agent_id: str,
        merge_proposal_id: str,
        *,
        archive_source_branch: Optional[bool] = SENTINEL,
        force: Optional[bool] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> Awaitable[AgentMergeProposalResponse]:
        """
        Execute the merge. The caller must have write access to the target branch (admins only, for a protected branch), so this is where a reviewer approves and merges a request opened by someone who could not.

        Parameters
        ----------
        agent_id : str
            The id of an agent. This is returned on agent creation.

        merge_proposal_id : str
            Unique identifier for the merge_proposal.

        archive_source_branch : typing.Optional[bool]
            Whether to archive the source branch after merging.

        force : typing.Optional[bool]
            Keep the source branch's value for every conflict.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AgentMergeProposalResponse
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
            await client.agents.merge_proposals.merge(
                agent_id="agent_3701k3ttaq12ewp8b7qv5rfyszkz",
                merge_proposal_id="agtmprop_8901k4t9z5defmb8vh3e9361y7nj",
            )


        asyncio.run(main())
        """
        return to_async(super().merge)(
            agent_id,
            merge_proposal_id,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "archive_source_branch": archive_source_branch,
                        "force": force,
                    }.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )


class AsyncRawMergeProposalsClient:
    """
    Async raw-response client for AsyncMergeProposalsClient.
    """

    def __init__(self, client: AsyncMergeProposalsClient):
        self._client = client
        self._client_wrapper = client._client_wrapper

    async def list(
        self,
        agent_id: str,
        *,
        status: Union[MergeProposalStatus, None] = SENTINEL,
        source_branch_id: Union[str, None] = SENTINEL,
        target_branch_id: Union[str, None] = SENTINEL,
        search: Union[str, None] = SENTINEL,
        page_size: Union[int, None] = SENTINEL,
        cursor: Union[str, None] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[PaginatedResultAgentMergeProposalResponse]:
        data = await AsyncMergeProposalsClient.list(
            self._client,
            agent_id,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "status": status,
                        "source_branch_id": source_branch_id,
                        "target_branch_id": target_branch_id,
                        "search": search,
                        "page_size": page_size,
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
        agent_id: str,
        *,
        source_branch_id: str,
        target_branch_id: str,
        title: str,
        description: Optional[str] = SENTINEL,
        requested_reviewer_user_ids: Union[List[str], None] = SENTINEL,
        issue_id: Union[str, None] = SENTINEL,
        triage_ticket_id: Union[str, None] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[CreateAgentMergeProposalResponseModel]:
        data = await AsyncMergeProposalsClient.create(
            self._client,
            agent_id,
            source_branch_id=source_branch_id,
            target_branch_id=target_branch_id,
            title=title,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "description": description,
                        "requested_reviewer_user_ids": requested_reviewer_user_ids,
                        "issue_id": issue_id,
                        "triage_ticket_id": triage_ticket_id,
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
        merge_proposal_id: str,
        *,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[AgentMergeProposalResponse]:
        data = await AsyncMergeProposalsClient.get(
            self._client, agent_id, merge_proposal_id, request_options=request_options
        )
        return HttpResponse(data=data, response=self._client._last_response)

    async def update(
        self,
        agent_id: str,
        merge_proposal_id: str,
        *,
        title: Union[str, None] = SENTINEL,
        description: Union[str, None] = SENTINEL,
        requested_reviewer_user_ids: Union[List[str], None] = SENTINEL,
        close: Optional[bool] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[AgentMergeProposalResponse]:
        data = await AsyncMergeProposalsClient.update(
            self._client,
            agent_id,
            merge_proposal_id,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "title": title,
                        "description": description,
                        "requested_reviewer_user_ids": requested_reviewer_user_ids,
                        "close": close,
                    }.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)

    async def submit_review(
        self,
        agent_id: str,
        merge_proposal_id: str,
        *,
        state: MergeProposalReviewState,
        comment: Optional[str] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[AgentMergeProposalResponse]:
        data = await AsyncMergeProposalsClient.submit_review(
            self._client,
            agent_id,
            merge_proposal_id,
            state=state,
            **dict[str, Any](
                {k: v for k, v in {"comment": comment}.items() if v is not SENTINEL}
            ),
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)

    async def add_comment(
        self,
        agent_id: str,
        merge_proposal_id: str,
        *,
        body: str,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[AgentMergeProposalResponse]:
        data = await AsyncMergeProposalsClient.add_comment(
            self._client,
            agent_id,
            merge_proposal_id,
            body=body,
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)

    async def merge(
        self,
        agent_id: str,
        merge_proposal_id: str,
        *,
        archive_source_branch: Optional[bool] = SENTINEL,
        force: Optional[bool] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[AgentMergeProposalResponse]:
        data = await AsyncMergeProposalsClient.merge(
            self._client,
            agent_id,
            merge_proposal_id,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "archive_source_branch": archive_source_branch,
                        "force": force,
                    }.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)
