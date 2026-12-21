from typing import Any, Optional, cast as _typing_cast, Generator, List, Union
from ...services.utils.validator import Validator
from ...services.utils.base_service import BaseService
from ...types.utils.sentinel import SENTINEL
from ...types.utils.cast_models import cast_models
from ...types.utils.base_model import construct_lenient
from ...types.utils.base_model import build_request_model
from ...types import (
    AgentMessagesPersistedAgent,
    ConversationInitiationSource,
    ConversationProduct,
    ConversationSignedUrlResponseModel,
    ConversationTurn,
    CreateAgentConversationRequest,
    CreateAgentConversationResponse,
    EvaluationResultFilter,
    GetConversationResponseModel,
    GetConversationsPageResponseModel,
    GetConversationSummaryResponseModel,
    GetFormat,
    GetSipLogMessagesResponse,
    GuardrailType,
    HttpValidationError,
    ListExcludeStatuses,
    ListSummaryMode,
    SendConversationMessageRequest,
    SendConversationMessageRequestInputItem,
    SendConversationMessageStreamRequest,
    SendConversationMessageStreamRequestInputItem,
    SortDirection,
    StopConversationTurnRequest,
    StreamEnvelope,
    TokenResponseModel,
)
from ...net.transport.serializer import Serializer
from ...net.transport.http_response import HttpResponse
from ...net.transport.api_error import ApiError
from ...net.sdk_config import should_validate_response
from ...net.sdk_config import SdkConfig
from ...net.environment.environment import ElevenLabsEnvironment
from ...core.request_options import RequestOptions
from ...services.async_.utils.to_async import to_async
from typing import Awaitable, AsyncGenerator
import asyncio
import threading
from typing import Union
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from .audio.client import (
        AudioClient as _AudioClient,
        AsyncAudioClient as _AsyncAudioClient,
    )
    from .files.client import (
        FilesClient as _FilesClient,
        AsyncFilesClient as _AsyncFilesClient,
    )
    from .feedback.client import (
        FeedbackClient as _FeedbackClient,
        AsyncFeedbackClient as _AsyncFeedbackClient,
    )
    from .messages.client import (
        MessagesClient as _MessagesClient,
        AsyncMessagesClient as _AsyncMessagesClient,
    )
    from .tags.client import (
        TagsClient as _TagsClient,
        AsyncTagsClient as _AsyncTagsClient,
    )
    from .topics.client import (
        TopicsClient as _TopicsClient,
        AsyncTopicsClient as _AsyncTopicsClient,
    )
    from .analysis.client import (
        AnalysisClient as _AnalysisClient,
        AsyncAnalysisClient as _AsyncAnalysisClient,
    )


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
        self._audio: Any = None
        self._files: Any = None
        self._feedback: Any = None
        self._messages: Any = None
        self._tags: Any = None
        self._topics: Any = None
        self._analysis: Any = None
        self._get_signed_url_config: SdkConfig = {}
        self._get_webrtc_token_config: SdkConfig = {}
        self._list_config: SdkConfig = {}
        self._create_config: SdkConfig = {}
        self._resolve_config: SdkConfig = {}
        self._get_config: SdkConfig = {}
        self._delete_config: SdkConfig = {}
        self._get_summary_config: SdkConfig = {}
        self._get_sip_messages_config: SdkConfig = {}
        self._send_message_config: SdkConfig = {}
        self._send_message_stream_config: SdkConfig = {}
        self._get_turn_config: SdkConfig = {}
        self._stop_turn_config: SdkConfig = {}
        self._stream_turn_events_config: SdkConfig = {}

    @property
    def audio(self) -> "_AudioClient":
        """Lazily construct and return the audio sub-resource client."""
        if self._audio is None:
            from .audio.client import AudioClient

            _child = AudioClient(base_url=self.base_url)
            _child._default_headers = self._default_headers.copy()
            _child._global_headers = self._global_headers
            _child._timeout = self._timeout
            _child._service_config = self._service_config
            _child._update_request_handler()
            self._audio = _child
        return self._audio

    @property
    def files(self) -> "_FilesClient":
        """Lazily construct and return the files sub-resource client."""
        if self._files is None:
            from .files.client import FilesClient

            _child = FilesClient(base_url=self.base_url)
            _child._default_headers = self._default_headers.copy()
            _child._global_headers = self._global_headers
            _child._timeout = self._timeout
            _child._service_config = self._service_config
            _child._update_request_handler()
            self._files = _child
        return self._files

    @property
    def feedback(self) -> "_FeedbackClient":
        """Lazily construct and return the feedback sub-resource client."""
        if self._feedback is None:
            from .feedback.client import FeedbackClient

            _child = FeedbackClient(base_url=self.base_url)
            _child._default_headers = self._default_headers.copy()
            _child._global_headers = self._global_headers
            _child._timeout = self._timeout
            _child._service_config = self._service_config
            _child._update_request_handler()
            self._feedback = _child
        return self._feedback

    @property
    def messages(self) -> "_MessagesClient":
        """Lazily construct and return the messages sub-resource client."""
        if self._messages is None:
            from .messages.client import MessagesClient

            _child = MessagesClient(base_url=self.base_url)
            _child._default_headers = self._default_headers.copy()
            _child._global_headers = self._global_headers
            _child._timeout = self._timeout
            _child._service_config = self._service_config
            _child._update_request_handler()
            self._messages = _child
        return self._messages

    @property
    def tags(self) -> "_TagsClient":
        """Lazily construct and return the tags sub-resource client."""
        if self._tags is None:
            from .tags.client import TagsClient

            _child = TagsClient(base_url=self.base_url)
            _child._default_headers = self._default_headers.copy()
            _child._global_headers = self._global_headers
            _child._timeout = self._timeout
            _child._service_config = self._service_config
            _child._update_request_handler()
            self._tags = _child
        return self._tags

    @property
    def topics(self) -> "_TopicsClient":
        """Lazily construct and return the topics sub-resource client."""
        if self._topics is None:
            from .topics.client import TopicsClient

            _child = TopicsClient(base_url=self.base_url)
            _child._default_headers = self._default_headers.copy()
            _child._global_headers = self._global_headers
            _child._timeout = self._timeout
            _child._service_config = self._service_config
            _child._update_request_handler()
            self._topics = _child
        return self._topics

    @property
    def analysis(self) -> "_AnalysisClient":
        """Lazily construct and return the analysis sub-resource client."""
        if self._analysis is None:
            from .analysis.client import AnalysisClient

            _child = AnalysisClient(base_url=self.base_url)
            _child._default_headers = self._default_headers.copy()
            _child._global_headers = self._global_headers
            _child._timeout = self._timeout
            _child._service_config = self._service_config
            _child._update_request_handler()
            self._analysis = _child
        return self._analysis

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
        if self._audio is not None:
            self._audio.set_base_url(base_url)
        if self._files is not None:
            self._files.set_base_url(base_url)
        if self._feedback is not None:
            self._feedback.set_base_url(base_url)
        if self._messages is not None:
            self._messages.set_base_url(base_url)
        if self._tags is not None:
            self._tags.set_base_url(base_url)
        if self._topics is not None:
            self._topics.set_base_url(base_url)
        if self._analysis is not None:
            self._analysis.set_base_url(base_url)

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
        if self._audio is not None:
            self._audio.set_config(config)
        if self._files is not None:
            self._files.set_config(config)
        if self._feedback is not None:
            self._feedback.set_config(config)
        if self._messages is not None:
            self._messages.set_config(config)
        if self._tags is not None:
            self._tags.set_config(config)
        if self._topics is not None:
            self._topics.set_config(config)
        if self._analysis is not None:
            self._analysis.set_config(config)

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
        if self._audio is not None:
            self._audio.set_timeout(timeout)
        if self._files is not None:
            self._files.set_timeout(timeout)
        if self._feedback is not None:
            self._feedback.set_timeout(timeout)
        if self._messages is not None:
            self._messages.set_timeout(timeout)
        if self._tags is not None:
            self._tags.set_timeout(timeout)
        if self._topics is not None:
            self._topics.set_timeout(timeout)
        if self._analysis is not None:
            self._analysis.set_timeout(timeout)

        return self

    def set_get_signed_url_config(self, config: SdkConfig):
        """
        Sets method-level configuration for get_signed_url.

        :param SdkConfig config: Configuration dictionary to override service-level defaults.
        :return: The service instance for method chaining.
        """
        self._get_signed_url_config = config
        return self

    def set_get_webrtc_token_config(self, config: SdkConfig):
        """
        Sets method-level configuration for get_webrtc_token.

        :param SdkConfig config: Configuration dictionary to override service-level defaults.
        :return: The service instance for method chaining.
        """
        self._get_webrtc_token_config = config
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

    def set_delete_config(self, config: SdkConfig):
        """
        Sets method-level configuration for delete.

        :param SdkConfig config: Configuration dictionary to override service-level defaults.
        :return: The service instance for method chaining.
        """
        self._delete_config = config
        return self

    def set_get_summary_config(self, config: SdkConfig):
        """
        Sets method-level configuration for get_summary.

        :param SdkConfig config: Configuration dictionary to override service-level defaults.
        :return: The service instance for method chaining.
        """
        self._get_summary_config = config
        return self

    def set_get_sip_messages_config(self, config: SdkConfig):
        """
        Sets method-level configuration for get_sip_messages.

        :param SdkConfig config: Configuration dictionary to override service-level defaults.
        :return: The service instance for method chaining.
        """
        self._get_sip_messages_config = config
        return self

    def set_send_message_config(self, config: SdkConfig):
        """
        Sets method-level configuration for send_message.

        :param SdkConfig config: Configuration dictionary to override service-level defaults.
        :return: The service instance for method chaining.
        """
        self._send_message_config = config
        return self

    def set_send_message_stream_config(self, config: SdkConfig):
        """
        Sets method-level configuration for send_message_stream.

        :param SdkConfig config: Configuration dictionary to override service-level defaults.
        :return: The service instance for method chaining.
        """
        self._send_message_stream_config = config
        return self

    def set_get_turn_config(self, config: SdkConfig):
        """
        Sets method-level configuration for get_turn.

        :param SdkConfig config: Configuration dictionary to override service-level defaults.
        :return: The service instance for method chaining.
        """
        self._get_turn_config = config
        return self

    def set_stop_turn_config(self, config: SdkConfig):
        """
        Sets method-level configuration for stop_turn.

        :param SdkConfig config: Configuration dictionary to override service-level defaults.
        :return: The service instance for method chaining.
        """
        self._stop_turn_config = config
        return self

    def set_stream_turn_events_config(self, config: SdkConfig):
        """
        Sets method-level configuration for stream_turn_events.

        :param SdkConfig config: Configuration dictionary to override service-level defaults.
        :return: The service instance for method chaining.
        """
        self._stream_turn_events_config = config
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
    def get_signed_url(
        self,
        *,
        agent_id: str,
        include_conversation_id: Union[bool, None] = SENTINEL,
        branch_id: Union[str, None] = SENTINEL,
        version_id: Union[str, None] = SENTINEL,
        environment: Union[str, None] = SENTINEL,
        debug_events_request: Union[bool, None] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> ConversationSignedUrlResponseModel:
        """
        Get a signed url to start a conversation with an agent with an agent that requires authorization

        Parameters
        ----------
        agent_id : str
            Agent id (agent_…) or speech engine external id (seng_), resolved to the same underlying resource.

        include_conversation_id : typing.Optional[bool]
            Whether to include a conversation_id with the response. If included, the conversation_signature cannot be used again.

        branch_id : typing.Optional[str]
            The ID of the branch to use

        version_id : typing.Optional[str]
            The ID of the version to use

        environment : typing.Optional[str]
            The environment to use for resolving environment variables (e.g. 'production', 'staging'). Defaults to 'production'.

        debug_events_request : typing.Optional[bool]
            Whether to enable debug events. Only available for users with editor access to the agent.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ConversationSignedUrlResponseModel
            Successful Response

        Examples
        --------
        from elevenlabs import ElevenLabs
        from elevenlabs.environment import ElevenLabsEnvironment

        client = ElevenLabs(
            environment=ElevenLabsEnvironment.PRODUCTION,
        )
        client.agents.conversations.get_signed_url(
            agent_id="agent_3701k3ttaq12ewp8b7qv5rfyszkz",
            include_conversation_id=True,
            branch_id="branch_id",
            version_id="version_id",
            environment="environment",
            debug_events_request=True,
        )
        """

        Validator(str).validate(agent_id, "agent_id")
        Validator(bool).is_optional().is_nullable().validate(
            include_conversation_id, "include_conversation_id"
        )
        Validator(str).is_optional().is_nullable().validate(branch_id, "branch_id")
        Validator(str).is_optional().is_nullable().validate(version_id, "version_id")
        Validator(str).is_optional().is_nullable().validate(environment, "environment")
        Validator(bool).is_optional().is_nullable().validate(
            debug_events_request, "debug_events_request"
        )

        resolved_config = self._get_resolved_config(
            self._get_signed_url_config, request_options
        )

        serialized_request = (
            Serializer(
                f"{self._resolve_base_url(resolved_config) or ElevenLabsEnvironment.DEFAULT.url}/v1/convai/conversation/get-signed-url",
                [],
                resolved_config,
            )
            .add_header("xi-api-key", self._global_headers.get("xi-api-key"))
            .add_query("agent_id", agent_id)
            .add_query("include_conversation_id", include_conversation_id)
            .add_query("branch_id", branch_id)
            .add_query("version_id", version_id)
            .add_query("environment", environment)
            .add_query("debug_events_request", debug_events_request)
            .serialize()
            .set_method("GET")
        )

        response, status, _ = self.send_request(serialized_request)
        return _typing_cast(
            ConversationSignedUrlResponseModel,
            (
                None
                if response in (b"", "")
                else (
                    ConversationSignedUrlResponseModel.model_validate(response)
                    if should_validate_response(resolved_config)
                    else construct_lenient(ConversationSignedUrlResponseModel, response)
                )
            ),
        )

    @cast_models
    def get_webrtc_token(
        self,
        *,
        agent_id: str,
        participant_name: Union[str, None] = SENTINEL,
        branch_id: Union[str, None] = SENTINEL,
        version_id: Union[str, None] = SENTINEL,
        environment: Union[str, None] = SENTINEL,
        debug_events_request: Union[bool, None] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> TokenResponseModel:
        """
        Get a WebRTC session token for real-time communication.

        Parameters
        ----------
        agent_id : str
            Agent id (agent_…) or speech engine external id (seng_), resolved to the same underlying resource.

        participant_name : typing.Optional[str]
            Optional custom participant name. If not provided, user ID will be used

        branch_id : typing.Optional[str]
            The ID of the branch to use

        version_id : typing.Optional[str]
            The ID of the version to use

        environment : typing.Optional[str]
            The environment to use for resolving environment variables (e.g. 'production', 'staging'). Defaults to 'production'.

        debug_events_request : typing.Optional[bool]
            Whether to enable debug events. Only available for users with editor access to the agent.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        TokenResponseModel
            Successful Response

        Examples
        --------
        from elevenlabs import ElevenLabs
        from elevenlabs.environment import ElevenLabsEnvironment

        client = ElevenLabs(
            environment=ElevenLabsEnvironment.PRODUCTION,
        )
        client.agents.conversations.get_webrtc_token(
            agent_id="agent_3701k3ttaq12ewp8b7qv5rfyszkz",
            participant_name="participant_name",
            branch_id="branch_id",
            version_id="version_id",
            environment="environment",
            debug_events_request=False,
        )
        """

        Validator(str).validate(agent_id, "agent_id")
        Validator(str).is_optional().is_nullable().validate(
            participant_name, "participant_name"
        )
        Validator(str).is_optional().is_nullable().validate(branch_id, "branch_id")
        Validator(str).is_optional().is_nullable().validate(version_id, "version_id")
        Validator(str).is_optional().is_nullable().validate(environment, "environment")
        Validator(bool).is_optional().is_nullable().validate(
            debug_events_request, "debug_events_request"
        )

        resolved_config = self._get_resolved_config(
            self._get_webrtc_token_config, request_options
        )

        serialized_request = (
            Serializer(
                f"{self._resolve_base_url(resolved_config) or ElevenLabsEnvironment.DEFAULT.url}/v1/convai/conversation/token",
                [],
                resolved_config,
            )
            .add_header("xi-api-key", self._global_headers.get("xi-api-key"))
            .add_query("agent_id", agent_id)
            .add_query("participant_name", participant_name)
            .add_query("branch_id", branch_id)
            .add_query("version_id", version_id)
            .add_query("environment", environment)
            .add_query("debug_events_request", debug_events_request)
            .serialize()
            .set_method("GET")
        )

        response, status, _ = self.send_request(serialized_request)
        return _typing_cast(
            TokenResponseModel,
            (
                None
                if response in (b"", "")
                else (
                    TokenResponseModel.model_validate(response)
                    if should_validate_response(resolved_config)
                    else construct_lenient(TokenResponseModel, response)
                )
            ),
        )

    @cast_models
    def list(
        self,
        *,
        cursor: Union[str, None] = SENTINEL,
        agent_id: Union[str, None] = SENTINEL,
        visited_agent_ids: Union[List[str], None] = SENTINEL,
        visited_agent_branch_ids: Union[List[str], None] = SENTINEL,
        triggered_procedure_ids: Union[List[str], None] = SENTINEL,
        call_successful: Union[EvaluationResultFilter, None] = SENTINEL,
        call_start_before_unix: Union[int, None] = SENTINEL,
        call_start_after_unix: Union[int, None] = SENTINEL,
        call_duration_min_secs: Union[int, None] = SENTINEL,
        call_duration_max_secs: Union[int, None] = SENTINEL,
        rating_max: Union[int, None] = SENTINEL,
        rating_min: Union[int, None] = SENTINEL,
        has_feedback_comment: Union[bool, None] = SENTINEL,
        user_id: Union[str, None] = SENTINEL,
        evaluation_params: Union[List[str], None] = SENTINEL,
        data_collection_params: Union[List[str], None] = SENTINEL,
        dynamic_variable_params: Union[List[str], None] = SENTINEL,
        data_collection_filter: Union[str, None] = SENTINEL,
        dynamic_variable_filter: Union[str, None] = SENTINEL,
        data_collection_ids: Union[List[str], None] = SENTINEL,
        evaluation_criteria_ids: Union[List[str], None] = SENTINEL,
        tool_names: Union[List[str], None] = SENTINEL,
        tool_names_successful: Union[List[str], None] = SENTINEL,
        tool_names_errored: Union[List[str], None] = SENTINEL,
        tool_ids: Union[List[str], None] = SENTINEL,
        tool_ids_successful: Union[List[str], None] = SENTINEL,
        tool_ids_errored: Union[List[str], None] = SENTINEL,
        include_invalid_tool_calls: Union[bool, None] = SENTINEL,
        main_languages: Union[List[str], None] = SENTINEL,
        phone_number_ids: Union[List[str], None] = SENTINEL,
        whatsapp_phone_number_ids: Union[List[str], None] = SENTINEL,
        page_size: Union[int, None] = SENTINEL,
        summary_mode: Union[ListSummaryMode, None] = SENTINEL,
        search: Union[str, None] = SENTINEL,
        conversation_initiation_source: Union[
            ConversationInitiationSource, None
        ] = SENTINEL,
        text_only: Union[bool, None] = SENTINEL,
        conversation_product_type: Union[ConversationProduct, None] = SENTINEL,
        branch_id: Union[str, None] = SENTINEL,
        version_id: Union[str, None] = SENTINEL,
        parent_conversation_id: Union[str, None] = SENTINEL,
        topic_ids: Union[List[str], None] = SENTINEL,
        exclude_statuses: Union[List[ListExcludeStatuses], None] = SENTINEL,
        tag_ids: Union[List[str], None] = SENTINEL,
        workflow_node_entered_id: Union[str, None] = SENTINEL,
        termination_reasons: Union[List[str], None] = SENTINEL,
        guardrail_types: Union[List[GuardrailType], None] = SENTINEL,
        custom_guardrail_names: Union[List[str], None] = SENTINEL,
        sort_direction: Union[SortDirection, None] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> GetConversationsPageResponseModel:
        """
        Get all conversations of agents that user owns. With option to restrict to a specific agent.

        Parameters
        ----------
        cursor : typing.Optional[str]
            Used for fetching next page. Cursor is returned in the response.

        agent_id : typing.Optional[str]
            Agent id (agent_…) or speech engine external id (seng_), resolved to the same underlying resource.

        visited_agent_ids : typing.Optional[typing.Sequence[str]]
            Filter conversations where any of these agents participated. Can not exceed 50 values.

        visited_agent_branch_ids : typing.Optional[typing.Sequence[str]]
            Filter conversations where any of these agent branches participated. Can not exceed 50 values.

        triggered_procedure_ids : typing.Optional[typing.Sequence[str]]
            Filter conversations where any of these procedures were triggered. Can not exceed 50 values.

        call_successful : typing.Optional[EvaluationResultFilter]
            The result of the success evaluation

        call_start_before_unix : typing.Optional[int]
            Unix timestamp (in seconds) to filter conversations up to this start date.

        call_start_after_unix : typing.Optional[int]
            Unix timestamp (in seconds) to filter conversations after to this start date.

        call_duration_min_secs : typing.Optional[int]
            Minimum call duration in seconds.

        call_duration_max_secs : typing.Optional[int]
            Maximum call duration in seconds.

        rating_max : typing.Optional[int]
            Maximum overall rating (1-5).

        rating_min : typing.Optional[int]
            Minimum overall rating (1-5).

        has_feedback_comment : typing.Optional[bool]
            Filter conversations with user feedback comments.

        user_id : typing.Optional[str]
            Filter conversations by the user ID who initiated them.

        evaluation_params : typing.Optional[typing.Sequence[str]]
            Evaluation filters. Repeat param. Format: criteria_id:result where result is one of success|failure|unknown. Example: eval=value_framing:success

        data_collection_params : typing.Optional[typing.Sequence[str]]
            Data collection filters. Repeat param. Format: id:op:value where op is one of eq|neq|gt|gte|lt|lte|in. For in, pipe-delimit values. An empty value matches conversations where the field was not collected (id:eq:), and neq with an empty value matches where it was (id:neq:). eq is exact equality. gt|gte|lt|lte require a numeric value.

        dynamic_variable_params : typing.Optional[typing.Sequence[str]]
            Dynamic variable filters. Repeat param. Format: name:op:value where op is one of eq|neq|gt|gte|lt|lte|in. For in, pipe-delimit values. An empty value matches conversations where the variable was not set (name:eq:), and neq with an empty value matches where it was (name:neq:). eq is exact equality. gt|gte|lt|lte require a numeric value. Names containing ':' cannot be expressed.

        data_collection_filter : typing.Optional[str]
            A single data collection filter, for callers that can only send one scalar value per query param. Same format as data_collection_params (id:op:value); combined with it when both are given.

        dynamic_variable_filter : typing.Optional[str]
            A single dynamic variable filter, for callers that can only send one scalar value per query param. Same format as dynamic_variable_params (name:op:value); combined with it when both are given.

        data_collection_ids : typing.Optional[typing.Sequence[str]]
            Data collection field IDs to include in each conversation summary. Repeat param. When omitted, data_collection_results is not returned.

        evaluation_criteria_ids : typing.Optional[typing.Sequence[str]]
            Evaluation criteria IDs to include in each conversation summary. Repeat param. When omitted, evaluation_criteria_results is not returned.

        tool_names : typing.Optional[typing.Sequence[str]]
            Filter conversations by tool names used during the call.

        tool_names_successful : typing.Optional[typing.Sequence[str]]
            Filter conversations by tool names that had successful calls.

        tool_names_errored : typing.Optional[typing.Sequence[str]]
            Filter conversations by tool names that had errored calls.

        tool_ids : typing.Optional[typing.Sequence[str]]
            Filter conversations by IDs of tools used during the call. Use '__system_<tool_name>' for system tools. Unlike tool_names, distinguishes between tools that share a name.

        tool_ids_successful : typing.Optional[typing.Sequence[str]]
            Filter conversations by IDs of tools that had successful calls.

        tool_ids_errored : typing.Optional[typing.Sequence[str]]
            Filter conversations by IDs of tools that had errored calls.

        include_invalid_tool_calls : typing.Optional[bool]
            Also match tool calls that never ran.

        main_languages : typing.Optional[typing.Sequence[str]]
            Filter conversations by detected main language (language code).

        phone_number_ids : typing.Optional[typing.Sequence[str]]
            Filter conversations by agent phone number IDs.

        whatsapp_phone_number_ids : typing.Optional[typing.Sequence[str]]
            Filter conversations by agent WhatsApp number IDs.

        page_size : typing.Optional[int]
            How many conversations to return at maximum. Can not exceed 100, defaults to 30.

        summary_mode : typing.Optional[ListSummaryMode]
            Whether to include transcript summaries in the response.

        search : typing.Optional[str]
            Full-text or fuzzy search over transcript messages

        conversation_initiation_source : typing.Optional[ConversationInitiationSource]

        text_only : typing.Optional[bool]

        conversation_product_type : typing.Optional[ConversationProduct]
            Restrict results to a single conversation product surface.

        branch_id : typing.Optional[str]
            Filter conversations by branch ID.

        version_id : typing.Optional[str]
            Filter conversations by version ID.

        parent_conversation_id : typing.Optional[str]
            Filter conversations by parent conversation ID for subagent conversations.

        topic_ids : typing.Optional[typing.Sequence[str]]
            Filter conversations by topic IDs assigned during topic discovery.

        exclude_statuses : typing.Optional[typing.Sequence[ListExcludeStatuses]]
            Exclude conversations with the given statuses. Useful for hiding in-progress / processing conversations from list views.

        tag_ids : typing.Optional[typing.Sequence[str]]
            Filter conversations by conversation tag IDs assigned via the conversation-tags endpoints.

        workflow_node_entered_id : typing.Optional[str]
            Filter conversations to only those that entered the given node.

        termination_reasons : typing.Optional[typing.Sequence[str]]
            Filter conversations by their stored termination_reason (metadata.termination_reason). Repeat param to match any of several.

        guardrail_types : typing.Optional[typing.Sequence[GuardrailType]]
            Filter to conversations where a guardrail of any of these types triggered (metadata.triggered_guardrails.guardrail_type). Repeat param to match any of several.

        custom_guardrail_names : typing.Optional[typing.Sequence[str]]
            Filter to conversations where a custom guardrail with any of these names triggered (metadata.triggered_guardrails.guardrail_name). Only custom guardrails carry a name. Repeat param to match any of several.

        sort_direction : typing.Optional[SortDirection]
            The direction to sort conversations by call start time. Defaults to descending (newest first).

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetConversationsPageResponseModel
            Successful Response

        Examples
        --------
        from elevenlabs import ElevenLabs
        from elevenlabs.environment import ElevenLabsEnvironment
        from elevenlabs.types import EvaluationResultFilter, ListSummaryMode, ConversationInitiationSource, ConversationProduct, SortDirection

        client = ElevenLabs(
            environment=ElevenLabsEnvironment.PRODUCTION,
        )
        client.agents.conversations.list(
            cursor="cursor",
            agent_id="agent_id",
            visited_agent_ids=[
                "visited_agent_ids"
            ],
            visited_agent_branch_ids=[
                "visited_agent_branch_ids"
            ],
            triggered_procedure_ids=[
                "triggered_procedure_ids"
            ],
            call_successful="success",
            call_start_before_unix=0,
            call_start_after_unix=4,
            call_duration_min_secs=8,
            call_duration_max_secs=5,
            rating_max=2,
            rating_min=2,
            has_feedback_comment=True,
            user_id="user_id",
            evaluation_params=[
                "evaluation_params"
            ],
            data_collection_params=[
                "data_collection_params"
            ],
            dynamic_variable_params=[
                "dynamic_variable_params"
            ],
            data_collection_filter="data_collection_filter",
            dynamic_variable_filter="dynamic_variable_filter",
            data_collection_ids=[
                "data_collection_ids"
            ],
            evaluation_criteria_ids=[
                "evaluation_criteria_ids"
            ],
            tool_names=[
                "tool_names"
            ],
            tool_names_successful=[
                "tool_names_successful"
            ],
            tool_names_errored=[
                "tool_names_errored"
            ],
            tool_ids=[
                "tool_ids"
            ],
            tool_ids_successful=[
                "tool_ids_successful"
            ],
            tool_ids_errored=[
                "tool_ids_errored"
            ],
            include_invalid_tool_calls=True,
            main_languages=[
                "main_languages"
            ],
            phone_number_ids=[
                "phone_number_ids"
            ],
            whatsapp_phone_number_ids=[
                "whatsapp_phone_number_ids"
            ],
            page_size=30,
            summary_mode="exclude",
            search="search",
            conversation_initiation_source="unknown",
            text_only=True,
            conversation_product_type="agents",
            branch_id="branch_id",
            version_id="version_id",
            parent_conversation_id="parent_conversation_id",
            topic_ids=[
                "topic_ids"
            ],
            exclude_statuses=[
                "initiated"
            ],
            tag_ids=[
                "tag_ids"
            ],
            workflow_node_entered_id="workflow_node_entered_id",
            termination_reasons=[
                "termination_reasons"
            ],
            guardrail_types=[
                "custom"
            ],
            custom_guardrail_names=[
                "custom_guardrail_names"
            ],
            sort_direction="asc",
        )
        """

        Validator(str).is_optional().is_nullable().validate(cursor, "cursor")
        Validator(str).is_optional().is_nullable().validate(agent_id, "agent_id")
        Validator(str).is_array().is_optional().is_nullable().validate(
            visited_agent_ids, "visited_agent_ids"
        )
        Validator(str).is_array().is_optional().is_nullable().validate(
            visited_agent_branch_ids, "visited_agent_branch_ids"
        )
        Validator(str).is_array().is_optional().is_nullable().validate(
            triggered_procedure_ids, "triggered_procedure_ids"
        )
        Validator(EvaluationResultFilter).is_optional().is_nullable().validate(
            call_successful, "call_successful"
        )
        Validator(int).is_optional().is_nullable().validate(
            call_start_before_unix, "call_start_before_unix"
        )
        Validator(int).is_optional().is_nullable().validate(
            call_start_after_unix, "call_start_after_unix"
        )
        Validator(int).is_optional().is_nullable().validate(
            call_duration_min_secs, "call_duration_min_secs"
        )
        Validator(int).is_optional().is_nullable().validate(
            call_duration_max_secs, "call_duration_max_secs"
        )
        Validator(int).is_optional().is_nullable().validate(rating_max, "rating_max")
        Validator(int).is_optional().is_nullable().validate(rating_min, "rating_min")
        Validator(bool).is_optional().is_nullable().validate(
            has_feedback_comment, "has_feedback_comment"
        )
        Validator(str).is_optional().is_nullable().validate(user_id, "user_id")
        Validator(str).is_array().is_optional().is_nullable().validate(
            evaluation_params, "evaluation_params"
        )
        Validator(str).is_array().is_optional().is_nullable().validate(
            data_collection_params, "data_collection_params"
        )
        Validator(str).is_array().is_optional().is_nullable().validate(
            dynamic_variable_params, "dynamic_variable_params"
        )
        Validator(str).is_optional().is_nullable().validate(
            data_collection_filter, "data_collection_filter"
        )
        Validator(str).is_optional().is_nullable().validate(
            dynamic_variable_filter, "dynamic_variable_filter"
        )
        Validator(str).is_array().is_optional().is_nullable().validate(
            data_collection_ids, "data_collection_ids"
        )
        Validator(str).is_array().is_optional().is_nullable().validate(
            evaluation_criteria_ids, "evaluation_criteria_ids"
        )
        Validator(str).is_array().is_optional().is_nullable().validate(
            tool_names, "tool_names"
        )
        Validator(str).is_array().is_optional().is_nullable().validate(
            tool_names_successful, "tool_names_successful"
        )
        Validator(str).is_array().is_optional().is_nullable().validate(
            tool_names_errored, "tool_names_errored"
        )
        Validator(str).is_array().is_optional().is_nullable().validate(
            tool_ids, "tool_ids"
        )
        Validator(str).is_array().is_optional().is_nullable().validate(
            tool_ids_successful, "tool_ids_successful"
        )
        Validator(str).is_array().is_optional().is_nullable().validate(
            tool_ids_errored, "tool_ids_errored"
        )
        Validator(bool).is_optional().is_nullable().validate(
            include_invalid_tool_calls, "include_invalid_tool_calls"
        )
        Validator(str).is_array().is_optional().is_nullable().validate(
            main_languages, "main_languages"
        )
        Validator(str).is_array().is_optional().is_nullable().validate(
            phone_number_ids, "phone_number_ids"
        )
        Validator(str).is_array().is_optional().is_nullable().validate(
            whatsapp_phone_number_ids, "whatsapp_phone_number_ids"
        )
        Validator(int).is_optional().is_nullable().validate(page_size, "page_size")
        Validator(ListSummaryMode).is_optional().is_nullable().validate(
            summary_mode, "summary_mode"
        )
        Validator(str).is_optional().is_nullable().validate(search, "search")
        Validator(ConversationInitiationSource).is_optional().is_nullable().validate(
            conversation_initiation_source, "conversation_initiation_source"
        )
        Validator(bool).is_optional().is_nullable().validate(text_only, "text_only")
        Validator(ConversationProduct).is_optional().is_nullable().validate(
            conversation_product_type, "conversation_product_type"
        )
        Validator(str).is_optional().is_nullable().validate(branch_id, "branch_id")
        Validator(str).is_optional().is_nullable().validate(version_id, "version_id")
        Validator(str).is_optional().is_nullable().validate(
            parent_conversation_id, "parent_conversation_id"
        )
        Validator(str).is_array().is_optional().is_nullable().validate(
            topic_ids, "topic_ids"
        )
        Validator(ListExcludeStatuses).is_array().is_optional().is_nullable().validate(
            exclude_statuses, "exclude_statuses"
        )
        Validator(str).is_array().is_optional().is_nullable().validate(
            tag_ids, "tag_ids"
        )
        Validator(str).is_optional().is_nullable().validate(
            workflow_node_entered_id, "workflow_node_entered_id"
        )
        Validator(str).is_array().is_optional().is_nullable().validate(
            termination_reasons, "termination_reasons"
        )
        Validator(GuardrailType).is_array().is_optional().is_nullable().validate(
            guardrail_types, "guardrail_types"
        )
        Validator(str).is_array().is_optional().is_nullable().validate(
            custom_guardrail_names, "custom_guardrail_names"
        )
        Validator(SortDirection).is_optional().is_nullable().validate(
            sort_direction, "sort_direction"
        )

        resolved_config = self._get_resolved_config(self._list_config, request_options)

        serialized_request = (
            Serializer(
                f"{self._resolve_base_url(resolved_config) or ElevenLabsEnvironment.DEFAULT.url}/v1/convai/conversations",
                [],
                resolved_config,
            )
            .add_header("xi-api-key", self._global_headers.get("xi-api-key"))
            .add_query("cursor", cursor)
            .add_query("agent_id", agent_id)
            .add_query("visited_agent_ids", visited_agent_ids)
            .add_query("visited_agent_branch_ids", visited_agent_branch_ids)
            .add_query("triggered_procedure_ids", triggered_procedure_ids)
            .add_query("call_successful", call_successful)
            .add_query("call_start_before_unix", call_start_before_unix)
            .add_query("call_start_after_unix", call_start_after_unix)
            .add_query("call_duration_min_secs", call_duration_min_secs)
            .add_query("call_duration_max_secs", call_duration_max_secs)
            .add_query("rating_max", rating_max)
            .add_query("rating_min", rating_min)
            .add_query("has_feedback_comment", has_feedback_comment)
            .add_query("user_id", user_id)
            .add_query("evaluation_params", evaluation_params)
            .add_query("data_collection_params", data_collection_params)
            .add_query("dynamic_variable_params", dynamic_variable_params)
            .add_query("data_collection_filter", data_collection_filter)
            .add_query("dynamic_variable_filter", dynamic_variable_filter)
            .add_query("data_collection_ids", data_collection_ids)
            .add_query("evaluation_criteria_ids", evaluation_criteria_ids)
            .add_query("tool_names", tool_names)
            .add_query("tool_names_successful", tool_names_successful)
            .add_query("tool_names_errored", tool_names_errored)
            .add_query("tool_ids", tool_ids)
            .add_query("tool_ids_successful", tool_ids_successful)
            .add_query("tool_ids_errored", tool_ids_errored)
            .add_query("include_invalid_tool_calls", include_invalid_tool_calls)
            .add_query("main_languages", main_languages)
            .add_query("phone_number_ids", phone_number_ids)
            .add_query("whatsapp_phone_number_ids", whatsapp_phone_number_ids)
            .add_query("page_size", page_size)
            .add_query("summary_mode", summary_mode)
            .add_query("search", search)
            .add_query("conversation_initiation_source", conversation_initiation_source)
            .add_query("text_only", text_only)
            .add_query("conversation_product_type", conversation_product_type)
            .add_query("branch_id", branch_id)
            .add_query("version_id", version_id)
            .add_query("parent_conversation_id", parent_conversation_id)
            .add_query("topic_ids", topic_ids)
            .add_query("exclude_statuses", exclude_statuses)
            .add_query("tag_ids", tag_ids)
            .add_query("workflow_node_entered_id", workflow_node_entered_id)
            .add_query("termination_reasons", termination_reasons)
            .add_query("guardrail_types", guardrail_types)
            .add_query("custom_guardrail_names", custom_guardrail_names)
            .add_query("sort_direction", sort_direction)
            .serialize()
            .set_method("GET")
        )

        response, status, _ = self.send_request(serialized_request)
        return _typing_cast(
            GetConversationsPageResponseModel,
            (
                None
                if response in (b"", "")
                else (
                    GetConversationsPageResponseModel.model_validate(response)
                    if should_validate_response(resolved_config)
                    else construct_lenient(GetConversationsPageResponseModel, response)
                )
            ),
        )

    @cast_models
    def create(
        self,
        *,
        agent: AgentMessagesPersistedAgent,
        environment: Union[str, None] = SENTINEL,
        user_id: Union[str, None] = SENTINEL,
        dynamic_variables: Optional[dict] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> CreateAgentConversationResponse:
        """
        Create a text conversation with an agent. This does not run the agent, and the agent sends no first message. This endpoint is in alpha and may change.

        Parameters
        ----------
        agent : AgentMessagesPersistedAgent

        environment : typing.Optional[str]
            The environment to use for resolving environment variables (e.g. 'production', 'staging'). Defaults to the branch's environment, then 'production'.

        user_id : typing.Optional[str]
            ID of the end user participating in this conversation (for agent owner's user identification)

        dynamic_variables : typing.Optional[typing.Dict[str, typing.Optional[typing.Any]]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CreateAgentConversationResponse
            Successful Response

        Examples
        --------
        from elevenlabs import ElevenLabs
        from elevenlabs.environment import ElevenLabsEnvironment

        client = ElevenLabs(
            environment=ElevenLabsEnvironment.PRODUCTION,
        )
        client.agents.conversations.create(
            agent={
                "type": "persisted",
                "agent_id": "agent_id"
            },
        )
        """

        resolved_config = self._get_resolved_config(
            self._create_config, request_options
        )

        request_body = build_request_model(
            CreateAgentConversationRequest,
            agent=agent,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "environment": environment,
                        "user_id": user_id,
                        "dynamic_variables": dynamic_variables,
                    }.items()
                    if v is not SENTINEL
                }
            ),
        )
        Validator(CreateAgentConversationRequest).validate(request_body, "request_body")
        serialized_request = (
            Serializer(
                f"{self._resolve_base_url(resolved_config) or ElevenLabsEnvironment.DEFAULT.url}/v1/convai/conversations",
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
            CreateAgentConversationResponse,
            (
                None
                if response in (b"", "")
                else (
                    CreateAgentConversationResponse.model_validate(response)
                    if should_validate_response(resolved_config)
                    else construct_lenient(CreateAgentConversationResponse, response)
                )
            ),
        )

    @cast_models
    def resolve(
        self,
        *,
        agent_id: str,
        reference: str,
        request_options: Optional[RequestOptions] = None,
    ) -> GetConversationResponseModel:
        """
        Resolve a conversation URL (a Slack message URL or a Zendesk ticket URL) to the deterministic conversation ID for the given agent, then confirm the conversation exists.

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
        GetConversationResponseModel
            Successful Response

        Examples
        --------
        from elevenlabs import ElevenLabs
        from elevenlabs.environment import ElevenLabsEnvironment

        client = ElevenLabs(
            environment=ElevenLabsEnvironment.PRODUCTION,
        )
        client.agents.conversations.resolve(
            agent_id="agent_3701k3ttaq12ewp8b7qv5rfyszkz",
            reference="https://your-domain.zendesk.com/agent/tickets/12345",
        )
        """

        Validator(str).validate(agent_id, "agent_id")
        Validator(str).validate(reference, "reference")

        resolved_config = self._get_resolved_config(
            self._resolve_config, request_options
        )

        serialized_request = (
            Serializer(
                f"{self._resolve_base_url(resolved_config) or ElevenLabsEnvironment.DEFAULT.url}/v1/convai/conversations/resolve",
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
            GetConversationResponseModel,
            (
                None
                if response in (b"", "")
                else (
                    GetConversationResponseModel.model_validate(response)
                    if should_validate_response(resolved_config)
                    else construct_lenient(GetConversationResponseModel, response)
                )
            ),
        )

    @cast_models
    def get(
        self,
        conversation_id: str,
        *,
        format: Union[GetFormat, None] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> GetConversationResponseModel:
        """
        Get the details of a particular conversation

        Parameters
        ----------
        conversation_id : str
            The id of the conversation you're taking the action on.

        format : typing.Optional[GetFormat]
            Response format. Defaults to 'json'. Set to 'opentelemetry' for an OTLP-compatible trace payload using the same structure as the post-call webhook.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetConversationResponseModel
            Successful Response

        Examples
        --------
        from elevenlabs import ElevenLabs
        from elevenlabs.environment import ElevenLabsEnvironment
        from elevenlabs.types import GetFormat

        client = ElevenLabs(
            environment=ElevenLabsEnvironment.PRODUCTION,
        )
        client.agents.conversations.get(
            conversation_id="21m00Tcm4TlvDq8ikWAM",
            format="json",
        )
        """

        Validator(str).validate(conversation_id, "conversation_id")
        Validator(GetFormat).is_optional().is_nullable().validate(format, "format")

        resolved_config = self._get_resolved_config(self._get_config, request_options)

        serialized_request = (
            Serializer(
                f"{self._resolve_base_url(resolved_config) or ElevenLabsEnvironment.DEFAULT.url}/v1/convai/conversations/{{conversation_id}}",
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
            GetConversationResponseModel,
            (
                None
                if response in (b"", "")
                else (
                    GetConversationResponseModel.model_validate(response)
                    if should_validate_response(resolved_config)
                    else construct_lenient(GetConversationResponseModel, response)
                )
            ),
        )

    @cast_models
    def delete(
        self, conversation_id: str, *, request_options: Optional[RequestOptions] = None
    ) -> Any:
        """
        Delete a particular conversation

        Parameters
        ----------
        conversation_id : str
            The id of the conversation you're taking the action on.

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
        client.agents.conversations.delete(
            conversation_id="21m00Tcm4TlvDq8ikWAM",
        )
        """

        Validator(str).validate(conversation_id, "conversation_id")

        resolved_config = self._get_resolved_config(
            self._delete_config, request_options
        )

        serialized_request = (
            Serializer(
                f"{self._resolve_base_url(resolved_config) or ElevenLabsEnvironment.DEFAULT.url}/v1/convai/conversations/{{conversation_id}}",
                [],
                resolved_config,
            )
            .add_header("xi-api-key", self._global_headers.get("xi-api-key"))
            .add_path("conversation_id", conversation_id)
            .serialize()
            .set_method("DELETE")
        )

        response, status, _ = self.send_request(serialized_request)
        return _typing_cast(Any, response)

    @cast_models
    def get_summary(
        self,
        conversation_id: str,
        *,
        max_messages: Union[int, None] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> GetConversationSummaryResponseModel:
        """
        Get a lightweight summary of a conversation: its title, the generated transcript summary, whether the call was successful, and — only when the conversation is short — the plain chat messages. Tool calls, tool results, and contextual updates are omitted so the response stays small. Use this instead of the full conversation endpoint when you only need the gist (e.g. an agent reading many conversations); use GET /v1/convai/conversations/{conversation_id} when you need the full transcript with tool calls and contextual updates.

        Parameters
        ----------
        conversation_id : str
            The id of the conversation you're taking the action on.

        max_messages : typing.Optional[int]
            Maximum number of chat message turns to include inline. When the conversation has more than this, the messages are omitted and messages_omitted is set.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetConversationSummaryResponseModel
            Successful Response

        Examples
        --------
        from elevenlabs import ElevenLabs
        from elevenlabs.environment import ElevenLabsEnvironment

        client = ElevenLabs(
            environment=ElevenLabsEnvironment.PRODUCTION,
        )
        client.agents.conversations.get_summary(
            conversation_id="21m00Tcm4TlvDq8ikWAM",
            max_messages=40,
        )
        """

        Validator(str).validate(conversation_id, "conversation_id")
        Validator(int).is_optional().is_nullable().validate(
            max_messages, "max_messages"
        )

        resolved_config = self._get_resolved_config(
            self._get_summary_config, request_options
        )

        serialized_request = (
            Serializer(
                f"{self._resolve_base_url(resolved_config) or ElevenLabsEnvironment.DEFAULT.url}/v1/convai/conversations/{{conversation_id}}/summary",
                [],
                resolved_config,
            )
            .add_header("xi-api-key", self._global_headers.get("xi-api-key"))
            .add_path("conversation_id", conversation_id)
            .add_query("max_messages", max_messages)
            .serialize()
            .set_method("GET")
        )

        response, status, _ = self.send_request(serialized_request)
        return _typing_cast(
            GetConversationSummaryResponseModel,
            (
                None
                if response in (b"", "")
                else (
                    GetConversationSummaryResponseModel.model_validate(response)
                    if should_validate_response(resolved_config)
                    else construct_lenient(
                        GetConversationSummaryResponseModel, response
                    )
                )
            ),
        )

    @cast_models
    def get_sip_messages(
        self,
        conversation_id: str,
        *,
        page_size: Union[int, None] = SENTINEL,
        cursor: Union[str, None] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> GetSipLogMessagesResponse:
        """
        Get SIP messages associated with a conversation's phone call

        Parameters
        ----------
        conversation_id : str
            The id of the conversation you're taking the action on.

        page_size : typing.Optional[int]

        cursor : typing.Optional[str]
            Used for fetching next page. Cursor is returned in the response.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetSipLogMessagesResponse
            Successful Response

        Examples
        --------
        from elevenlabs import ElevenLabs
        from elevenlabs.environment import ElevenLabsEnvironment

        client = ElevenLabs(
            environment=ElevenLabsEnvironment.PRODUCTION,
        )
        client.agents.conversations.get_sip_messages(
            conversation_id="21m00Tcm4TlvDq8ikWAM",
            page_size=20,
            cursor="cursor",
        )
        """

        Validator(str).validate(conversation_id, "conversation_id")
        Validator(int).is_optional().is_nullable().validate(page_size, "page_size")
        Validator(str).is_optional().is_nullable().validate(cursor, "cursor")

        resolved_config = self._get_resolved_config(
            self._get_sip_messages_config, request_options
        )

        serialized_request = (
            Serializer(
                f"{self._resolve_base_url(resolved_config) or ElevenLabsEnvironment.DEFAULT.url}/v1/convai/conversations/{{conversation_id}}/sip-messages",
                [],
                resolved_config,
            )
            .add_header("xi-api-key", self._global_headers.get("xi-api-key"))
            .add_path("conversation_id", conversation_id)
            .add_query("page_size", page_size)
            .add_query("cursor", cursor)
            .serialize()
            .set_method("GET")
        )

        response, status, _ = self.send_request(serialized_request)
        return _typing_cast(
            GetSipLogMessagesResponse,
            (
                None
                if response in (b"", "")
                else (
                    GetSipLogMessagesResponse.model_validate(response)
                    if should_validate_response(resolved_config)
                    else construct_lenient(GetSipLogMessagesResponse, response)
                )
            ),
        )

    @cast_models
    def send_message(
        self,
        conversation_id: str,
        *,
        input: List[SendConversationMessageRequestInputItem],
        background: Optional[bool] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> Union[ConversationTurn, ConversationTurn]:
        """
        Send input to a conversation, and wait until the agent finishes or waits on client tool results. With `background` set to true, the endpoint returns 202 when the server admits the turn. Then stream the turn's events with `Last-Event-ID` set to the `stream_cursor`. This endpoint is in alpha and may change.

        Parameters
        ----------
        conversation_id : str
            The Conversation ID

        input : typing.Sequence[SendConversationMessageRequestInputItem]
            Either one `user_message`, which starts a new turn, or `client_tool_result` items, which answer the `required_actions` of the waiting turn and continue it. Calls that they leave out stay pending. Client tools wait with no timeout. While calls are pending, a `user_message` is rejected. A `user_message` can come with `contextual_update` items, at most one per `context_id`. `client_tool_result` items that answer every pending call can come with `end` updates.

        background : typing.Optional[bool]
            If true, return a 202 handle after the turn is admitted instead of waiting for generation to finish.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Union[ConversationTurn, ConversationTurn]
            Successful Response

        Examples
        --------
        from elevenlabs import ElevenLabs
        from elevenlabs.environment import ElevenLabsEnvironment

        client = ElevenLabs(
            environment=ElevenLabsEnvironment.PRODUCTION,
        )
        client.agents.conversations.send_message(
            conversation_id="conversation_id",
            input=[
                {
                    "type": "user_message",
                    "content": [
                        {
                            "type": "text",
                            "text": "text"
                        }
                    ]
                }
            ],
        )
        """

        Validator(str).validate(conversation_id, "conversation_id")

        resolved_config = self._get_resolved_config(
            self._send_message_config, request_options
        )

        request_body = build_request_model(
            SendConversationMessageRequest,
            input=input,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {"background": background}.items()
                    if v is not SENTINEL
                }
            ),
        )
        Validator(SendConversationMessageRequest).validate(request_body, "request_body")
        serialized_request = (
            Serializer(
                f"{self._resolve_base_url(resolved_config) or ElevenLabsEnvironment.DEFAULT.url}/v1/convai/conversations/{{conversation_id}}/messages",
                [],
                resolved_config,
            )
            .add_header("xi-api-key", self._global_headers.get("xi-api-key"))
            .add_path("conversation_id", conversation_id)
            .serialize()
            .set_method("POST")
            .set_body(request_body)
        )

        response, status, _ = self.send_request(serialized_request)
        if status in {200, 202} and response in (b"", ""):
            return _typing_cast(Union[ConversationTurn, ConversationTurn], None)
        if status == 200:
            return _typing_cast(
                Union[ConversationTurn, ConversationTurn],
                (
                    None
                    if response in (b"", "")
                    else (
                        ConversationTurn.model_validate(response)
                        if should_validate_response(resolved_config)
                        else construct_lenient(ConversationTurn, response)
                    )
                ),
            )
        if status == 202:
            return _typing_cast(
                Union[ConversationTurn, ConversationTurn],
                (
                    None
                    if response in (b"", "")
                    else (
                        ConversationTurn.model_validate(response)
                        if should_validate_response(resolved_config)
                        else construct_lenient(ConversationTurn, response)
                    )
                ),
            )
        raise ApiError("Error on deserializing the response.", status, response)

    @cast_models
    def send_message_stream(
        self,
        conversation_id: str,
        *,
        input: List[SendConversationMessageStreamRequestInputItem],
        request_options: Optional[RequestOptions] = None,
    ) -> Generator[StreamEnvelope, None, None]:
        """
        Send input to a conversation, and stream the events of the request as server-sent events. The last event is `stream_ended`, which has the outcome of the turn. This endpoint is in alpha and may change.

        Parameters
        ----------
        conversation_id : str
            The Conversation ID

        input : typing.Sequence[SendConversationMessageStreamRequestInputItem]
            Either one `user_message`, which starts a new turn, or `client_tool_result` items, which answer the `required_actions` of the waiting turn and continue it. Calls that they leave out stay pending. Client tools wait with no timeout. While calls are pending, a `user_message` is rejected. A `user_message` can come with `contextual_update` items, at most one per `context_id`. `client_tool_result` items that answer every pending call can come with `end` updates.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Iterator[StreamEnvelope]
            Server-sent events. Each event has the stream cursor as its `id`, the event type as its `event`, and a stream envelope as its `data`.

        Examples
        --------
        from elevenlabs import ElevenLabs
        from elevenlabs.environment import ElevenLabsEnvironment

        client = ElevenLabs(
            environment=ElevenLabsEnvironment.PRODUCTION,
        )
        response = client.agents.conversations.send_message_stream(
            conversation_id="conversation_id",
            input=[
                {
                    "type": "user_message",
                    "content": [
                        {
                            "type": "text",
                            "text": "text"
                        }
                    ]
                }
            ],
        )
        for chunk in response:
            print(chunk)
        """

        Validator(str).validate(conversation_id, "conversation_id")

        resolved_config = self._get_resolved_config(
            self._send_message_stream_config, request_options
        )

        request_body = build_request_model(
            SendConversationMessageStreamRequest, input=input
        )
        Validator(SendConversationMessageStreamRequest).validate(
            request_body, "request_body"
        )
        serialized_request = (
            Serializer(
                f"{self._resolve_base_url(resolved_config) or ElevenLabsEnvironment.DEFAULT.url}/v1/convai/conversations/{{conversation_id}}/messages/stream",
                [],
                resolved_config,
            )
            .add_header("xi-api-key", self._global_headers.get("xi-api-key"))
            .add_path("conversation_id", conversation_id)
            .serialize()
            .set_method("POST")
            .set_body(request_body)
        )

        for response, status, _ in self.stream_request(serialized_request):
            yield (
                StreamEnvelope.model_validate(response)
                if should_validate_response(resolved_config)
                else construct_lenient(StreamEnvelope, response)
            )

    @cast_models
    def get_turn(
        self,
        conversation_id: str,
        turn_id: str,
        *,
        request_options: Optional[RequestOptions] = None,
    ) -> ConversationTurn:
        """
        Get the status and output of a turn. The status comes from the stored transcript, so a turn that failed after the agent started can show as completed. Only the `stream_ended` event has the real outcome. This endpoint is in alpha and may change.

        Parameters
        ----------
        conversation_id : str
            The Conversation ID

        turn_id : str
            The Turn ID

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ConversationTurn
            Successful Response

        Examples
        --------
        from elevenlabs import ElevenLabs
        from elevenlabs.environment import ElevenLabsEnvironment

        client = ElevenLabs(
            environment=ElevenLabsEnvironment.PRODUCTION,
        )
        client.agents.conversations.get_turn(
            conversation_id="conversation_id",
            turn_id="321856",
        )
        """

        Validator(str).validate(conversation_id, "conversation_id")
        Validator(str).validate(turn_id, "turn_id")

        resolved_config = self._get_resolved_config(
            self._get_turn_config, request_options
        )

        serialized_request = (
            Serializer(
                f"{self._resolve_base_url(resolved_config) or ElevenLabsEnvironment.DEFAULT.url}/v1/convai/conversations/{{conversation_id}}/turns/{{turn_id}}",
                [],
                resolved_config,
            )
            .add_header("xi-api-key", self._global_headers.get("xi-api-key"))
            .add_path("conversation_id", conversation_id)
            .add_path("turn_id", turn_id)
            .serialize()
            .set_method("GET")
        )

        response, status, _ = self.send_request(serialized_request)
        return _typing_cast(
            ConversationTurn,
            (
                None
                if response in (b"", "")
                else (
                    ConversationTurn.model_validate(response)
                    if should_validate_response(resolved_config)
                    else construct_lenient(ConversationTurn, response)
                )
            ),
        )

    @cast_models
    def stop_turn(
        self,
        conversation_id: str,
        *,
        request: Optional[StopConversationTurnRequest] = None,
        request_options: Optional[RequestOptions] = None,
    ) -> Union[ConversationTurn, ConversationTurn]:
        """
        Stop the latest turn of a conversation, and wait until it ends. The turn then has the `interrupted` status, or its own status if it ended before the stop. If the turn does not end in time, the endpoint returns 202 and `in_progress`. This endpoint is in alpha and may change.

        Parameters
        ----------
        conversation_id : str
            The Conversation ID

        request : typing.Optional[StopConversationTurnRequest]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Union[ConversationTurn, ConversationTurn]
            Successful Response

        Examples
        --------
        from elevenlabs import ElevenLabs
        from elevenlabs.environment import ElevenLabsEnvironment
        from elevenlabs.types import StopConversationTurnRequest

        client = ElevenLabs(
            environment=ElevenLabsEnvironment.PRODUCTION,
        )
        client.agents.conversations.stop_turn(
            conversation_id="conversation_id",
            request=StopConversationTurnRequest(

            ),
        )
        """

        Validator(str).validate(conversation_id, "conversation_id")

        resolved_config = self._get_resolved_config(
            self._stop_turn_config, request_options
        )

        request_body = request
        Validator(StopConversationTurnRequest).is_optional().is_nullable().validate(
            request_body, "request_body"
        )
        serialized_request = (
            Serializer(
                f"{self._resolve_base_url(resolved_config) or ElevenLabsEnvironment.DEFAULT.url}/v1/convai/conversations/{{conversation_id}}/stop",
                [],
                resolved_config,
            )
            .add_header("xi-api-key", self._global_headers.get("xi-api-key"))
            .add_path("conversation_id", conversation_id)
            .serialize()
            .set_method("POST")
            .set_body(request_body)
        )

        response, status, _ = self.send_request(serialized_request)
        if status in {200, 202} and response in (b"", ""):
            return _typing_cast(Union[ConversationTurn, ConversationTurn], None)
        if status == 200:
            return _typing_cast(
                Union[ConversationTurn, ConversationTurn],
                (
                    None
                    if response in (b"", "")
                    else (
                        ConversationTurn.model_validate(response)
                        if should_validate_response(resolved_config)
                        else construct_lenient(ConversationTurn, response)
                    )
                ),
            )
        if status == 202:
            return _typing_cast(
                Union[ConversationTurn, ConversationTurn],
                (
                    None
                    if response in (b"", "")
                    else (
                        ConversationTurn.model_validate(response)
                        if should_validate_response(resolved_config)
                        else construct_lenient(ConversationTurn, response)
                    )
                ),
            )
        raise ApiError("Error on deserializing the response.", status, response)

    @cast_models
    def stream_turn_events(
        self,
        conversation_id: str,
        turn_id: str,
        *,
        last_event_id: Union[str, None] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> Generator[StreamEnvelope, None, None]:
        """
        Stream the events of a turn as server-sent events. Send `Last-Event-ID` to resume after an event. The server keeps events for about an hour. This endpoint is in alpha and may change.

        Parameters
        ----------
        conversation_id : str
            The Conversation ID

        turn_id : str
            The Turn ID

        last_event_id : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Iterator[StreamEnvelope]
            Server-sent events. Each event has the stream cursor as its `id`, the event type as its `event`, and a stream envelope as its `data`.

        Examples
        --------
        from elevenlabs import ElevenLabs
        from elevenlabs.environment import ElevenLabsEnvironment

        client = ElevenLabs(
            environment=ElevenLabsEnvironment.PRODUCTION,
        )
        response = client.agents.conversations.stream_turn_events(
            conversation_id="conversation_id",
            turn_id="81050569316",
            last_event_id="Last-Event-ID",
        )
        for chunk in response:
            print(chunk)
        """

        Validator(str).validate(conversation_id, "conversation_id")
        Validator(str).validate(turn_id, "turn_id")
        Validator(str).is_optional().is_nullable().validate(
            last_event_id, "last_event_id"
        )

        resolved_config = self._get_resolved_config(
            self._stream_turn_events_config, request_options
        )

        serialized_request = (
            Serializer(
                f"{self._resolve_base_url(resolved_config) or ElevenLabsEnvironment.DEFAULT.url}/v1/convai/conversations/{{conversation_id}}/turns/{{turn_id}}/events",
                [],
                resolved_config,
            )
            .add_header("xi-api-key", self._global_headers.get("xi-api-key"))
            .add_header("Last-Event-ID", last_event_id)
            .add_path("conversation_id", conversation_id)
            .add_path("turn_id", turn_id)
            .serialize()
            .set_method("GET")
        )

        for response, status, _ in self.stream_request(serialized_request):
            yield (
                StreamEnvelope.model_validate(response)
                if should_validate_response(resolved_config)
                else construct_lenient(StreamEnvelope, response)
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

    def get_signed_url(
        self,
        *,
        agent_id: str,
        include_conversation_id: Union[bool, None] = SENTINEL,
        branch_id: Union[str, None] = SENTINEL,
        version_id: Union[str, None] = SENTINEL,
        environment: Union[str, None] = SENTINEL,
        debug_events_request: Union[bool, None] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[ConversationSignedUrlResponseModel]:
        data = ConversationsClient.get_signed_url(
            self._client,
            agent_id=agent_id,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "include_conversation_id": include_conversation_id,
                        "branch_id": branch_id,
                        "version_id": version_id,
                        "environment": environment,
                        "debug_events_request": debug_events_request,
                    }.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)

    def get_webrtc_token(
        self,
        *,
        agent_id: str,
        participant_name: Union[str, None] = SENTINEL,
        branch_id: Union[str, None] = SENTINEL,
        version_id: Union[str, None] = SENTINEL,
        environment: Union[str, None] = SENTINEL,
        debug_events_request: Union[bool, None] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[TokenResponseModel]:
        data = ConversationsClient.get_webrtc_token(
            self._client,
            agent_id=agent_id,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "participant_name": participant_name,
                        "branch_id": branch_id,
                        "version_id": version_id,
                        "environment": environment,
                        "debug_events_request": debug_events_request,
                    }.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)

    def list(
        self,
        *,
        cursor: Union[str, None] = SENTINEL,
        agent_id: Union[str, None] = SENTINEL,
        visited_agent_ids: Union[List[str], None] = SENTINEL,
        visited_agent_branch_ids: Union[List[str], None] = SENTINEL,
        triggered_procedure_ids: Union[List[str], None] = SENTINEL,
        call_successful: Union[EvaluationResultFilter, None] = SENTINEL,
        call_start_before_unix: Union[int, None] = SENTINEL,
        call_start_after_unix: Union[int, None] = SENTINEL,
        call_duration_min_secs: Union[int, None] = SENTINEL,
        call_duration_max_secs: Union[int, None] = SENTINEL,
        rating_max: Union[int, None] = SENTINEL,
        rating_min: Union[int, None] = SENTINEL,
        has_feedback_comment: Union[bool, None] = SENTINEL,
        user_id: Union[str, None] = SENTINEL,
        evaluation_params: Union[List[str], None] = SENTINEL,
        data_collection_params: Union[List[str], None] = SENTINEL,
        dynamic_variable_params: Union[List[str], None] = SENTINEL,
        data_collection_filter: Union[str, None] = SENTINEL,
        dynamic_variable_filter: Union[str, None] = SENTINEL,
        data_collection_ids: Union[List[str], None] = SENTINEL,
        evaluation_criteria_ids: Union[List[str], None] = SENTINEL,
        tool_names: Union[List[str], None] = SENTINEL,
        tool_names_successful: Union[List[str], None] = SENTINEL,
        tool_names_errored: Union[List[str], None] = SENTINEL,
        tool_ids: Union[List[str], None] = SENTINEL,
        tool_ids_successful: Union[List[str], None] = SENTINEL,
        tool_ids_errored: Union[List[str], None] = SENTINEL,
        include_invalid_tool_calls: Union[bool, None] = SENTINEL,
        main_languages: Union[List[str], None] = SENTINEL,
        phone_number_ids: Union[List[str], None] = SENTINEL,
        whatsapp_phone_number_ids: Union[List[str], None] = SENTINEL,
        page_size: Union[int, None] = SENTINEL,
        summary_mode: Union[ListSummaryMode, None] = SENTINEL,
        search: Union[str, None] = SENTINEL,
        conversation_initiation_source: Union[
            ConversationInitiationSource, None
        ] = SENTINEL,
        text_only: Union[bool, None] = SENTINEL,
        conversation_product_type: Union[ConversationProduct, None] = SENTINEL,
        branch_id: Union[str, None] = SENTINEL,
        version_id: Union[str, None] = SENTINEL,
        parent_conversation_id: Union[str, None] = SENTINEL,
        topic_ids: Union[List[str], None] = SENTINEL,
        exclude_statuses: Union[List[ListExcludeStatuses], None] = SENTINEL,
        tag_ids: Union[List[str], None] = SENTINEL,
        workflow_node_entered_id: Union[str, None] = SENTINEL,
        termination_reasons: Union[List[str], None] = SENTINEL,
        guardrail_types: Union[List[GuardrailType], None] = SENTINEL,
        custom_guardrail_names: Union[List[str], None] = SENTINEL,
        sort_direction: Union[SortDirection, None] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[GetConversationsPageResponseModel]:
        data = ConversationsClient.list(
            self._client,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "cursor": cursor,
                        "agent_id": agent_id,
                        "visited_agent_ids": visited_agent_ids,
                        "visited_agent_branch_ids": visited_agent_branch_ids,
                        "triggered_procedure_ids": triggered_procedure_ids,
                        "call_successful": call_successful,
                        "call_start_before_unix": call_start_before_unix,
                        "call_start_after_unix": call_start_after_unix,
                        "call_duration_min_secs": call_duration_min_secs,
                        "call_duration_max_secs": call_duration_max_secs,
                        "rating_max": rating_max,
                        "rating_min": rating_min,
                        "has_feedback_comment": has_feedback_comment,
                        "user_id": user_id,
                        "evaluation_params": evaluation_params,
                        "data_collection_params": data_collection_params,
                        "dynamic_variable_params": dynamic_variable_params,
                        "data_collection_filter": data_collection_filter,
                        "dynamic_variable_filter": dynamic_variable_filter,
                        "data_collection_ids": data_collection_ids,
                        "evaluation_criteria_ids": evaluation_criteria_ids,
                        "tool_names": tool_names,
                        "tool_names_successful": tool_names_successful,
                        "tool_names_errored": tool_names_errored,
                        "tool_ids": tool_ids,
                        "tool_ids_successful": tool_ids_successful,
                        "tool_ids_errored": tool_ids_errored,
                        "include_invalid_tool_calls": include_invalid_tool_calls,
                        "main_languages": main_languages,
                        "phone_number_ids": phone_number_ids,
                        "whatsapp_phone_number_ids": whatsapp_phone_number_ids,
                        "page_size": page_size,
                        "summary_mode": summary_mode,
                        "search": search,
                        "conversation_initiation_source": conversation_initiation_source,
                        "text_only": text_only,
                        "conversation_product_type": conversation_product_type,
                        "branch_id": branch_id,
                        "version_id": version_id,
                        "parent_conversation_id": parent_conversation_id,
                        "topic_ids": topic_ids,
                        "exclude_statuses": exclude_statuses,
                        "tag_ids": tag_ids,
                        "workflow_node_entered_id": workflow_node_entered_id,
                        "termination_reasons": termination_reasons,
                        "guardrail_types": guardrail_types,
                        "custom_guardrail_names": custom_guardrail_names,
                        "sort_direction": sort_direction,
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
        agent: AgentMessagesPersistedAgent,
        environment: Union[str, None] = SENTINEL,
        user_id: Union[str, None] = SENTINEL,
        dynamic_variables: Optional[dict] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[CreateAgentConversationResponse]:
        data = ConversationsClient.create(
            self._client,
            agent=agent,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "environment": environment,
                        "user_id": user_id,
                        "dynamic_variables": dynamic_variables,
                    }.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)

    def resolve(
        self,
        *,
        agent_id: str,
        reference: str,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[GetConversationResponseModel]:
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
        format: Union[GetFormat, None] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[GetConversationResponseModel]:
        data = ConversationsClient.get(
            self._client,
            conversation_id,
            **dict[str, Any](
                {k: v for k, v in {"format": format}.items() if v is not SENTINEL}
            ),
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)

    def delete(
        self, conversation_id: str, *, request_options: Optional[RequestOptions] = None
    ) -> HttpResponse[Any]:
        data = ConversationsClient.delete(
            self._client, conversation_id, request_options=request_options
        )
        return HttpResponse(data=data, response=self._client._last_response)

    def get_summary(
        self,
        conversation_id: str,
        *,
        max_messages: Union[int, None] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[GetConversationSummaryResponseModel]:
        data = ConversationsClient.get_summary(
            self._client,
            conversation_id,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {"max_messages": max_messages}.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)

    def get_sip_messages(
        self,
        conversation_id: str,
        *,
        page_size: Union[int, None] = SENTINEL,
        cursor: Union[str, None] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[GetSipLogMessagesResponse]:
        data = ConversationsClient.get_sip_messages(
            self._client,
            conversation_id,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {"page_size": page_size, "cursor": cursor}.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)

    def send_message(
        self,
        conversation_id: str,
        *,
        input: List[SendConversationMessageRequestInputItem],
        background: Optional[bool] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[Union[ConversationTurn, ConversationTurn]]:
        data = ConversationsClient.send_message(
            self._client,
            conversation_id,
            input=input,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {"background": background}.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)

    def send_message_stream(
        self,
        conversation_id: str,
        *,
        input: List[SendConversationMessageStreamRequestInputItem],
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[Generator[StreamEnvelope, None, None]]:
        _call_client = self._client._for_one_call()
        data = ConversationsClient.send_message_stream(
            _call_client, conversation_id, input=input, request_options=request_options
        )
        return HttpResponse(
            data=data, response_source=lambda: _call_client._last_response
        )

    def get_turn(
        self,
        conversation_id: str,
        turn_id: str,
        *,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[ConversationTurn]:
        data = ConversationsClient.get_turn(
            self._client, conversation_id, turn_id, request_options=request_options
        )
        return HttpResponse(data=data, response=self._client._last_response)

    def stop_turn(
        self,
        conversation_id: str,
        *,
        request: Optional[StopConversationTurnRequest] = None,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[Union[ConversationTurn, ConversationTurn]]:
        data = ConversationsClient.stop_turn(
            self._client,
            conversation_id,
            request=request,
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)

    def stream_turn_events(
        self,
        conversation_id: str,
        turn_id: str,
        *,
        last_event_id: Union[str, None] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[Generator[StreamEnvelope, None, None]]:
        _call_client = self._client._for_one_call()
        data = ConversationsClient.stream_turn_events(
            _call_client,
            conversation_id,
            turn_id,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {"last_event_id": last_event_id}.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )
        return HttpResponse(
            data=data, response_source=lambda: _call_client._last_response
        )


class AsyncConversationsClient(ConversationsClient):
    """
    Async wrapper for ConversationsClient. Mirrors the sync client's endpoints (awaitable) and, for a
    resource with sub-resources, its lazy child accessors (returning the async child clients).
    """

    @property
    def audio(self) -> "_AsyncAudioClient":
        """Lazily construct and return the async audio sub-resource client."""
        if self._audio is None:
            from .audio.client import AsyncAudioClient

            _child = AsyncAudioClient(base_url=self.base_url)
            _child._default_headers = self._default_headers.copy()
            _child._global_headers = self._global_headers
            _child._timeout = self._timeout
            _child._service_config = self._service_config
            _child._update_request_handler()
            self._audio = _child
        return self._audio

    @property
    def files(self) -> "_AsyncFilesClient":
        """Lazily construct and return the async files sub-resource client."""
        if self._files is None:
            from .files.client import AsyncFilesClient

            _child = AsyncFilesClient(base_url=self.base_url)
            _child._default_headers = self._default_headers.copy()
            _child._global_headers = self._global_headers
            _child._timeout = self._timeout
            _child._service_config = self._service_config
            _child._update_request_handler()
            self._files = _child
        return self._files

    @property
    def feedback(self) -> "_AsyncFeedbackClient":
        """Lazily construct and return the async feedback sub-resource client."""
        if self._feedback is None:
            from .feedback.client import AsyncFeedbackClient

            _child = AsyncFeedbackClient(base_url=self.base_url)
            _child._default_headers = self._default_headers.copy()
            _child._global_headers = self._global_headers
            _child._timeout = self._timeout
            _child._service_config = self._service_config
            _child._update_request_handler()
            self._feedback = _child
        return self._feedback

    @property
    def messages(self) -> "_AsyncMessagesClient":
        """Lazily construct and return the async messages sub-resource client."""
        if self._messages is None:
            from .messages.client import AsyncMessagesClient

            _child = AsyncMessagesClient(base_url=self.base_url)
            _child._default_headers = self._default_headers.copy()
            _child._global_headers = self._global_headers
            _child._timeout = self._timeout
            _child._service_config = self._service_config
            _child._update_request_handler()
            self._messages = _child
        return self._messages

    @property
    def tags(self) -> "_AsyncTagsClient":
        """Lazily construct and return the async tags sub-resource client."""
        if self._tags is None:
            from .tags.client import AsyncTagsClient

            _child = AsyncTagsClient(base_url=self.base_url)
            _child._default_headers = self._default_headers.copy()
            _child._global_headers = self._global_headers
            _child._timeout = self._timeout
            _child._service_config = self._service_config
            _child._update_request_handler()
            self._tags = _child
        return self._tags

    @property
    def topics(self) -> "_AsyncTopicsClient":
        """Lazily construct and return the async topics sub-resource client."""
        if self._topics is None:
            from .topics.client import AsyncTopicsClient

            _child = AsyncTopicsClient(base_url=self.base_url)
            _child._default_headers = self._default_headers.copy()
            _child._global_headers = self._global_headers
            _child._timeout = self._timeout
            _child._service_config = self._service_config
            _child._update_request_handler()
            self._topics = _child
        return self._topics

    @property
    def analysis(self) -> "_AsyncAnalysisClient":
        """Lazily construct and return the async analysis sub-resource client."""
        if self._analysis is None:
            from .analysis.client import AsyncAnalysisClient

            _child = AsyncAnalysisClient(base_url=self.base_url)
            _child._default_headers = self._default_headers.copy()
            _child._global_headers = self._global_headers
            _child._timeout = self._timeout
            _child._service_config = self._service_config
            _child._update_request_handler()
            self._analysis = _child
        return self._analysis

    @property
    def with_raw_response(self) -> "AsyncRawConversationsClient":  # type: ignore[override]
        """
        Returns an async raw-response client whose methods mirror this resource but return
        ``HttpResponse[T]`` (parsed body plus the raw status code and headers).
        """
        return AsyncRawConversationsClient(self)

    def get_signed_url(  # type: ignore[override]
        self,
        *,
        agent_id: str,
        include_conversation_id: Union[bool, None] = SENTINEL,
        branch_id: Union[str, None] = SENTINEL,
        version_id: Union[str, None] = SENTINEL,
        environment: Union[str, None] = SENTINEL,
        debug_events_request: Union[bool, None] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> Awaitable[ConversationSignedUrlResponseModel]:
        """
        Get a signed url to start a conversation with an agent with an agent that requires authorization

        Parameters
        ----------
        agent_id : str
            Agent id (agent_…) or speech engine external id (seng_), resolved to the same underlying resource.

        include_conversation_id : typing.Optional[bool]
            Whether to include a conversation_id with the response. If included, the conversation_signature cannot be used again.

        branch_id : typing.Optional[str]
            The ID of the branch to use

        version_id : typing.Optional[str]
            The ID of the version to use

        environment : typing.Optional[str]
            The environment to use for resolving environment variables (e.g. 'production', 'staging'). Defaults to 'production'.

        debug_events_request : typing.Optional[bool]
            Whether to enable debug events. Only available for users with editor access to the agent.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ConversationSignedUrlResponseModel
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
            await client.agents.conversations.get_signed_url(
                agent_id="agent_3701k3ttaq12ewp8b7qv5rfyszkz",
                include_conversation_id=True,
                branch_id="branch_id",
                version_id="version_id",
                environment="environment",
                debug_events_request=True,
            )


        asyncio.run(main())
        """
        return to_async(super().get_signed_url)(
            agent_id=agent_id,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "include_conversation_id": include_conversation_id,
                        "branch_id": branch_id,
                        "version_id": version_id,
                        "environment": environment,
                        "debug_events_request": debug_events_request,
                    }.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )

    def get_webrtc_token(  # type: ignore[override]
        self,
        *,
        agent_id: str,
        participant_name: Union[str, None] = SENTINEL,
        branch_id: Union[str, None] = SENTINEL,
        version_id: Union[str, None] = SENTINEL,
        environment: Union[str, None] = SENTINEL,
        debug_events_request: Union[bool, None] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> Awaitable[TokenResponseModel]:
        """
        Get a WebRTC session token for real-time communication.

        Parameters
        ----------
        agent_id : str
            Agent id (agent_…) or speech engine external id (seng_), resolved to the same underlying resource.

        participant_name : typing.Optional[str]
            Optional custom participant name. If not provided, user ID will be used

        branch_id : typing.Optional[str]
            The ID of the branch to use

        version_id : typing.Optional[str]
            The ID of the version to use

        environment : typing.Optional[str]
            The environment to use for resolving environment variables (e.g. 'production', 'staging'). Defaults to 'production'.

        debug_events_request : typing.Optional[bool]
            Whether to enable debug events. Only available for users with editor access to the agent.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        TokenResponseModel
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
            await client.agents.conversations.get_webrtc_token(
                agent_id="agent_3701k3ttaq12ewp8b7qv5rfyszkz",
                participant_name="participant_name",
                branch_id="branch_id",
                version_id="version_id",
                environment="environment",
                debug_events_request=False,
            )


        asyncio.run(main())
        """
        return to_async(super().get_webrtc_token)(
            agent_id=agent_id,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "participant_name": participant_name,
                        "branch_id": branch_id,
                        "version_id": version_id,
                        "environment": environment,
                        "debug_events_request": debug_events_request,
                    }.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )

    def list(  # type: ignore[override]
        self,
        *,
        cursor: Union[str, None] = SENTINEL,
        agent_id: Union[str, None] = SENTINEL,
        visited_agent_ids: Union[List[str], None] = SENTINEL,
        visited_agent_branch_ids: Union[List[str], None] = SENTINEL,
        triggered_procedure_ids: Union[List[str], None] = SENTINEL,
        call_successful: Union[EvaluationResultFilter, None] = SENTINEL,
        call_start_before_unix: Union[int, None] = SENTINEL,
        call_start_after_unix: Union[int, None] = SENTINEL,
        call_duration_min_secs: Union[int, None] = SENTINEL,
        call_duration_max_secs: Union[int, None] = SENTINEL,
        rating_max: Union[int, None] = SENTINEL,
        rating_min: Union[int, None] = SENTINEL,
        has_feedback_comment: Union[bool, None] = SENTINEL,
        user_id: Union[str, None] = SENTINEL,
        evaluation_params: Union[List[str], None] = SENTINEL,
        data_collection_params: Union[List[str], None] = SENTINEL,
        dynamic_variable_params: Union[List[str], None] = SENTINEL,
        data_collection_filter: Union[str, None] = SENTINEL,
        dynamic_variable_filter: Union[str, None] = SENTINEL,
        data_collection_ids: Union[List[str], None] = SENTINEL,
        evaluation_criteria_ids: Union[List[str], None] = SENTINEL,
        tool_names: Union[List[str], None] = SENTINEL,
        tool_names_successful: Union[List[str], None] = SENTINEL,
        tool_names_errored: Union[List[str], None] = SENTINEL,
        tool_ids: Union[List[str], None] = SENTINEL,
        tool_ids_successful: Union[List[str], None] = SENTINEL,
        tool_ids_errored: Union[List[str], None] = SENTINEL,
        include_invalid_tool_calls: Union[bool, None] = SENTINEL,
        main_languages: Union[List[str], None] = SENTINEL,
        phone_number_ids: Union[List[str], None] = SENTINEL,
        whatsapp_phone_number_ids: Union[List[str], None] = SENTINEL,
        page_size: Union[int, None] = SENTINEL,
        summary_mode: Union[ListSummaryMode, None] = SENTINEL,
        search: Union[str, None] = SENTINEL,
        conversation_initiation_source: Union[
            ConversationInitiationSource, None
        ] = SENTINEL,
        text_only: Union[bool, None] = SENTINEL,
        conversation_product_type: Union[ConversationProduct, None] = SENTINEL,
        branch_id: Union[str, None] = SENTINEL,
        version_id: Union[str, None] = SENTINEL,
        parent_conversation_id: Union[str, None] = SENTINEL,
        topic_ids: Union[List[str], None] = SENTINEL,
        exclude_statuses: Union[List[ListExcludeStatuses], None] = SENTINEL,
        tag_ids: Union[List[str], None] = SENTINEL,
        workflow_node_entered_id: Union[str, None] = SENTINEL,
        termination_reasons: Union[List[str], None] = SENTINEL,
        guardrail_types: Union[List[GuardrailType], None] = SENTINEL,
        custom_guardrail_names: Union[List[str], None] = SENTINEL,
        sort_direction: Union[SortDirection, None] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> Awaitable[GetConversationsPageResponseModel]:
        """
        Get all conversations of agents that user owns. With option to restrict to a specific agent.

        Parameters
        ----------
        cursor : typing.Optional[str]
            Used for fetching next page. Cursor is returned in the response.

        agent_id : typing.Optional[str]
            Agent id (agent_…) or speech engine external id (seng_), resolved to the same underlying resource.

        visited_agent_ids : typing.Optional[typing.Sequence[str]]
            Filter conversations where any of these agents participated. Can not exceed 50 values.

        visited_agent_branch_ids : typing.Optional[typing.Sequence[str]]
            Filter conversations where any of these agent branches participated. Can not exceed 50 values.

        triggered_procedure_ids : typing.Optional[typing.Sequence[str]]
            Filter conversations where any of these procedures were triggered. Can not exceed 50 values.

        call_successful : typing.Optional[EvaluationResultFilter]
            The result of the success evaluation

        call_start_before_unix : typing.Optional[int]
            Unix timestamp (in seconds) to filter conversations up to this start date.

        call_start_after_unix : typing.Optional[int]
            Unix timestamp (in seconds) to filter conversations after to this start date.

        call_duration_min_secs : typing.Optional[int]
            Minimum call duration in seconds.

        call_duration_max_secs : typing.Optional[int]
            Maximum call duration in seconds.

        rating_max : typing.Optional[int]
            Maximum overall rating (1-5).

        rating_min : typing.Optional[int]
            Minimum overall rating (1-5).

        has_feedback_comment : typing.Optional[bool]
            Filter conversations with user feedback comments.

        user_id : typing.Optional[str]
            Filter conversations by the user ID who initiated them.

        evaluation_params : typing.Optional[typing.Sequence[str]]
            Evaluation filters. Repeat param. Format: criteria_id:result where result is one of success|failure|unknown. Example: eval=value_framing:success

        data_collection_params : typing.Optional[typing.Sequence[str]]
            Data collection filters. Repeat param. Format: id:op:value where op is one of eq|neq|gt|gte|lt|lte|in. For in, pipe-delimit values. An empty value matches conversations where the field was not collected (id:eq:), and neq with an empty value matches where it was (id:neq:). eq is exact equality. gt|gte|lt|lte require a numeric value.

        dynamic_variable_params : typing.Optional[typing.Sequence[str]]
            Dynamic variable filters. Repeat param. Format: name:op:value where op is one of eq|neq|gt|gte|lt|lte|in. For in, pipe-delimit values. An empty value matches conversations where the variable was not set (name:eq:), and neq with an empty value matches where it was (name:neq:). eq is exact equality. gt|gte|lt|lte require a numeric value. Names containing ':' cannot be expressed.

        data_collection_filter : typing.Optional[str]
            A single data collection filter, for callers that can only send one scalar value per query param. Same format as data_collection_params (id:op:value); combined with it when both are given.

        dynamic_variable_filter : typing.Optional[str]
            A single dynamic variable filter, for callers that can only send one scalar value per query param. Same format as dynamic_variable_params (name:op:value); combined with it when both are given.

        data_collection_ids : typing.Optional[typing.Sequence[str]]
            Data collection field IDs to include in each conversation summary. Repeat param. When omitted, data_collection_results is not returned.

        evaluation_criteria_ids : typing.Optional[typing.Sequence[str]]
            Evaluation criteria IDs to include in each conversation summary. Repeat param. When omitted, evaluation_criteria_results is not returned.

        tool_names : typing.Optional[typing.Sequence[str]]
            Filter conversations by tool names used during the call.

        tool_names_successful : typing.Optional[typing.Sequence[str]]
            Filter conversations by tool names that had successful calls.

        tool_names_errored : typing.Optional[typing.Sequence[str]]
            Filter conversations by tool names that had errored calls.

        tool_ids : typing.Optional[typing.Sequence[str]]
            Filter conversations by IDs of tools used during the call. Use '__system_<tool_name>' for system tools. Unlike tool_names, distinguishes between tools that share a name.

        tool_ids_successful : typing.Optional[typing.Sequence[str]]
            Filter conversations by IDs of tools that had successful calls.

        tool_ids_errored : typing.Optional[typing.Sequence[str]]
            Filter conversations by IDs of tools that had errored calls.

        include_invalid_tool_calls : typing.Optional[bool]
            Also match tool calls that never ran.

        main_languages : typing.Optional[typing.Sequence[str]]
            Filter conversations by detected main language (language code).

        phone_number_ids : typing.Optional[typing.Sequence[str]]
            Filter conversations by agent phone number IDs.

        whatsapp_phone_number_ids : typing.Optional[typing.Sequence[str]]
            Filter conversations by agent WhatsApp number IDs.

        page_size : typing.Optional[int]
            How many conversations to return at maximum. Can not exceed 100, defaults to 30.

        summary_mode : typing.Optional[ListSummaryMode]
            Whether to include transcript summaries in the response.

        search : typing.Optional[str]
            Full-text or fuzzy search over transcript messages

        conversation_initiation_source : typing.Optional[ConversationInitiationSource]

        text_only : typing.Optional[bool]

        conversation_product_type : typing.Optional[ConversationProduct]
            Restrict results to a single conversation product surface.

        branch_id : typing.Optional[str]
            Filter conversations by branch ID.

        version_id : typing.Optional[str]
            Filter conversations by version ID.

        parent_conversation_id : typing.Optional[str]
            Filter conversations by parent conversation ID for subagent conversations.

        topic_ids : typing.Optional[typing.Sequence[str]]
            Filter conversations by topic IDs assigned during topic discovery.

        exclude_statuses : typing.Optional[typing.Sequence[ListExcludeStatuses]]
            Exclude conversations with the given statuses. Useful for hiding in-progress / processing conversations from list views.

        tag_ids : typing.Optional[typing.Sequence[str]]
            Filter conversations by conversation tag IDs assigned via the conversation-tags endpoints.

        workflow_node_entered_id : typing.Optional[str]
            Filter conversations to only those that entered the given node.

        termination_reasons : typing.Optional[typing.Sequence[str]]
            Filter conversations by their stored termination_reason (metadata.termination_reason). Repeat param to match any of several.

        guardrail_types : typing.Optional[typing.Sequence[GuardrailType]]
            Filter to conversations where a guardrail of any of these types triggered (metadata.triggered_guardrails.guardrail_type). Repeat param to match any of several.

        custom_guardrail_names : typing.Optional[typing.Sequence[str]]
            Filter to conversations where a custom guardrail with any of these names triggered (metadata.triggered_guardrails.guardrail_name). Only custom guardrails carry a name. Repeat param to match any of several.

        sort_direction : typing.Optional[SortDirection]
            The direction to sort conversations by call start time. Defaults to descending (newest first).

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetConversationsPageResponseModel
            Successful Response

        Examples
        --------
        import asyncio

        from elevenlabs import AsyncElevenLabs
        from elevenlabs.environment import ElevenLabsEnvironment
        from elevenlabs.types import EvaluationResultFilter, ListSummaryMode, ConversationInitiationSource, ConversationProduct, SortDirection

        client = AsyncElevenLabs(
            environment=ElevenLabsEnvironment.PRODUCTION,
        )


        async def main() -> None:
            await client.agents.conversations.list(
                cursor="cursor",
                agent_id="agent_id",
                visited_agent_ids=[
                    "visited_agent_ids"
                ],
                visited_agent_branch_ids=[
                    "visited_agent_branch_ids"
                ],
                triggered_procedure_ids=[
                    "triggered_procedure_ids"
                ],
                call_successful="success",
                call_start_before_unix=0,
                call_start_after_unix=4,
                call_duration_min_secs=8,
                call_duration_max_secs=5,
                rating_max=2,
                rating_min=2,
                has_feedback_comment=True,
                user_id="user_id",
                evaluation_params=[
                    "evaluation_params"
                ],
                data_collection_params=[
                    "data_collection_params"
                ],
                dynamic_variable_params=[
                    "dynamic_variable_params"
                ],
                data_collection_filter="data_collection_filter",
                dynamic_variable_filter="dynamic_variable_filter",
                data_collection_ids=[
                    "data_collection_ids"
                ],
                evaluation_criteria_ids=[
                    "evaluation_criteria_ids"
                ],
                tool_names=[
                    "tool_names"
                ],
                tool_names_successful=[
                    "tool_names_successful"
                ],
                tool_names_errored=[
                    "tool_names_errored"
                ],
                tool_ids=[
                    "tool_ids"
                ],
                tool_ids_successful=[
                    "tool_ids_successful"
                ],
                tool_ids_errored=[
                    "tool_ids_errored"
                ],
                include_invalid_tool_calls=True,
                main_languages=[
                    "main_languages"
                ],
                phone_number_ids=[
                    "phone_number_ids"
                ],
                whatsapp_phone_number_ids=[
                    "whatsapp_phone_number_ids"
                ],
                page_size=30,
                summary_mode="exclude",
                search="search",
                conversation_initiation_source="unknown",
                text_only=True,
                conversation_product_type="agents",
                branch_id="branch_id",
                version_id="version_id",
                parent_conversation_id="parent_conversation_id",
                topic_ids=[
                    "topic_ids"
                ],
                exclude_statuses=[
                    "initiated"
                ],
                tag_ids=[
                    "tag_ids"
                ],
                workflow_node_entered_id="workflow_node_entered_id",
                termination_reasons=[
                    "termination_reasons"
                ],
                guardrail_types=[
                    "custom"
                ],
                custom_guardrail_names=[
                    "custom_guardrail_names"
                ],
                sort_direction="asc",
            )


        asyncio.run(main())
        """
        return to_async(super().list)(
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "cursor": cursor,
                        "agent_id": agent_id,
                        "visited_agent_ids": visited_agent_ids,
                        "visited_agent_branch_ids": visited_agent_branch_ids,
                        "triggered_procedure_ids": triggered_procedure_ids,
                        "call_successful": call_successful,
                        "call_start_before_unix": call_start_before_unix,
                        "call_start_after_unix": call_start_after_unix,
                        "call_duration_min_secs": call_duration_min_secs,
                        "call_duration_max_secs": call_duration_max_secs,
                        "rating_max": rating_max,
                        "rating_min": rating_min,
                        "has_feedback_comment": has_feedback_comment,
                        "user_id": user_id,
                        "evaluation_params": evaluation_params,
                        "data_collection_params": data_collection_params,
                        "dynamic_variable_params": dynamic_variable_params,
                        "data_collection_filter": data_collection_filter,
                        "dynamic_variable_filter": dynamic_variable_filter,
                        "data_collection_ids": data_collection_ids,
                        "evaluation_criteria_ids": evaluation_criteria_ids,
                        "tool_names": tool_names,
                        "tool_names_successful": tool_names_successful,
                        "tool_names_errored": tool_names_errored,
                        "tool_ids": tool_ids,
                        "tool_ids_successful": tool_ids_successful,
                        "tool_ids_errored": tool_ids_errored,
                        "include_invalid_tool_calls": include_invalid_tool_calls,
                        "main_languages": main_languages,
                        "phone_number_ids": phone_number_ids,
                        "whatsapp_phone_number_ids": whatsapp_phone_number_ids,
                        "page_size": page_size,
                        "summary_mode": summary_mode,
                        "search": search,
                        "conversation_initiation_source": conversation_initiation_source,
                        "text_only": text_only,
                        "conversation_product_type": conversation_product_type,
                        "branch_id": branch_id,
                        "version_id": version_id,
                        "parent_conversation_id": parent_conversation_id,
                        "topic_ids": topic_ids,
                        "exclude_statuses": exclude_statuses,
                        "tag_ids": tag_ids,
                        "workflow_node_entered_id": workflow_node_entered_id,
                        "termination_reasons": termination_reasons,
                        "guardrail_types": guardrail_types,
                        "custom_guardrail_names": custom_guardrail_names,
                        "sort_direction": sort_direction,
                    }.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )

    def create(  # type: ignore[override]
        self,
        *,
        agent: AgentMessagesPersistedAgent,
        environment: Union[str, None] = SENTINEL,
        user_id: Union[str, None] = SENTINEL,
        dynamic_variables: Optional[dict] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> Awaitable[CreateAgentConversationResponse]:
        """
        Create a text conversation with an agent. This does not run the agent, and the agent sends no first message. This endpoint is in alpha and may change.

        Parameters
        ----------
        agent : AgentMessagesPersistedAgent

        environment : typing.Optional[str]
            The environment to use for resolving environment variables (e.g. 'production', 'staging'). Defaults to the branch's environment, then 'production'.

        user_id : typing.Optional[str]
            ID of the end user participating in this conversation (for agent owner's user identification)

        dynamic_variables : typing.Optional[typing.Dict[str, typing.Optional[typing.Any]]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CreateAgentConversationResponse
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
            await client.agents.conversations.create(
                agent={
                    "type": "persisted",
                    "agent_id": "agent_id"
                },
            )


        asyncio.run(main())
        """
        return to_async(super().create)(
            agent=agent,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "environment": environment,
                        "user_id": user_id,
                        "dynamic_variables": dynamic_variables,
                    }.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )

    def resolve(  # type: ignore[override]
        self,
        *,
        agent_id: str,
        reference: str,
        request_options: Optional[RequestOptions] = None,
    ) -> Awaitable[GetConversationResponseModel]:
        """
        Resolve a conversation URL (a Slack message URL or a Zendesk ticket URL) to the deterministic conversation ID for the given agent, then confirm the conversation exists.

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
        GetConversationResponseModel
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
            await client.agents.conversations.resolve(
                agent_id="agent_3701k3ttaq12ewp8b7qv5rfyszkz",
                reference="https://your-domain.zendesk.com/agent/tickets/12345",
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
        format: Union[GetFormat, None] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> Awaitable[GetConversationResponseModel]:
        """
        Get the details of a particular conversation

        Parameters
        ----------
        conversation_id : str
            The id of the conversation you're taking the action on.

        format : typing.Optional[GetFormat]
            Response format. Defaults to 'json'. Set to 'opentelemetry' for an OTLP-compatible trace payload using the same structure as the post-call webhook.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetConversationResponseModel
            Successful Response

        Examples
        --------
        import asyncio

        from elevenlabs import AsyncElevenLabs
        from elevenlabs.environment import ElevenLabsEnvironment
        from elevenlabs.types import GetFormat

        client = AsyncElevenLabs(
            environment=ElevenLabsEnvironment.PRODUCTION,
        )


        async def main() -> None:
            await client.agents.conversations.get(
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

    def delete(  # type: ignore[override]
        self, conversation_id: str, *, request_options: Optional[RequestOptions] = None
    ) -> Awaitable[Any]:
        """
        Delete a particular conversation

        Parameters
        ----------
        conversation_id : str
            The id of the conversation you're taking the action on.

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
            await client.agents.conversations.delete(
                conversation_id="21m00Tcm4TlvDq8ikWAM",
            )


        asyncio.run(main())
        """
        return to_async(super().delete)(
            conversation_id, request_options=request_options
        )

    def get_summary(  # type: ignore[override]
        self,
        conversation_id: str,
        *,
        max_messages: Union[int, None] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> Awaitable[GetConversationSummaryResponseModel]:
        """
        Get a lightweight summary of a conversation: its title, the generated transcript summary, whether the call was successful, and — only when the conversation is short — the plain chat messages. Tool calls, tool results, and contextual updates are omitted so the response stays small. Use this instead of the full conversation endpoint when you only need the gist (e.g. an agent reading many conversations); use GET /v1/convai/conversations/{conversation_id} when you need the full transcript with tool calls and contextual updates.

        Parameters
        ----------
        conversation_id : str
            The id of the conversation you're taking the action on.

        max_messages : typing.Optional[int]
            Maximum number of chat message turns to include inline. When the conversation has more than this, the messages are omitted and messages_omitted is set.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetConversationSummaryResponseModel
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
            await client.agents.conversations.get_summary(
                conversation_id="21m00Tcm4TlvDq8ikWAM",
                max_messages=40,
            )


        asyncio.run(main())
        """
        return to_async(super().get_summary)(
            conversation_id,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {"max_messages": max_messages}.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )

    def get_sip_messages(  # type: ignore[override]
        self,
        conversation_id: str,
        *,
        page_size: Union[int, None] = SENTINEL,
        cursor: Union[str, None] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> Awaitable[GetSipLogMessagesResponse]:
        """
        Get SIP messages associated with a conversation's phone call

        Parameters
        ----------
        conversation_id : str
            The id of the conversation you're taking the action on.

        page_size : typing.Optional[int]

        cursor : typing.Optional[str]
            Used for fetching next page. Cursor is returned in the response.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetSipLogMessagesResponse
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
            await client.agents.conversations.get_sip_messages(
                conversation_id="21m00Tcm4TlvDq8ikWAM",
                page_size=20,
                cursor="cursor",
            )


        asyncio.run(main())
        """
        return to_async(super().get_sip_messages)(
            conversation_id,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {"page_size": page_size, "cursor": cursor}.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )

    def send_message(  # type: ignore[override]
        self,
        conversation_id: str,
        *,
        input: List[SendConversationMessageRequestInputItem],
        background: Optional[bool] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> Awaitable[Union[ConversationTurn, ConversationTurn]]:
        """
        Send input to a conversation, and wait until the agent finishes or waits on client tool results. With `background` set to true, the endpoint returns 202 when the server admits the turn. Then stream the turn's events with `Last-Event-ID` set to the `stream_cursor`. This endpoint is in alpha and may change.

        Parameters
        ----------
        conversation_id : str
            The Conversation ID

        input : typing.Sequence[SendConversationMessageRequestInputItem]
            Either one `user_message`, which starts a new turn, or `client_tool_result` items, which answer the `required_actions` of the waiting turn and continue it. Calls that they leave out stay pending. Client tools wait with no timeout. While calls are pending, a `user_message` is rejected. A `user_message` can come with `contextual_update` items, at most one per `context_id`. `client_tool_result` items that answer every pending call can come with `end` updates.

        background : typing.Optional[bool]
            If true, return a 202 handle after the turn is admitted instead of waiting for generation to finish.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Union[ConversationTurn, ConversationTurn]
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
            await client.agents.conversations.send_message(
                conversation_id="conversation_id",
                input=[
                    {
                        "type": "user_message",
                        "content": [
                            {
                                "type": "text",
                                "text": "text"
                            }
                        ]
                    }
                ],
            )


        asyncio.run(main())
        """
        return to_async(super().send_message)(
            conversation_id,
            input=input,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {"background": background}.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )

    def send_message_stream(  # type: ignore[override]
        self,
        conversation_id: str,
        *,
        input: List[SendConversationMessageStreamRequestInputItem],
        request_options: Optional[RequestOptions] = None,
    ) -> AsyncGenerator[StreamEnvelope, None]:
        """
        Send input to a conversation, and stream the events of the request as server-sent events. The last event is `stream_ended`, which has the outcome of the turn. This endpoint is in alpha and may change.

        Parameters
        ----------
        conversation_id : str
            The Conversation ID

        input : typing.Sequence[SendConversationMessageStreamRequestInputItem]
            Either one `user_message`, which starts a new turn, or `client_tool_result` items, which answer the `required_actions` of the waiting turn and continue it. Calls that they leave out stay pending. Client tools wait with no timeout. While calls are pending, a `user_message` is rejected. A `user_message` can come with `contextual_update` items, at most one per `context_id`. `client_tool_result` items that answer every pending call can come with `end` updates.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.AsyncIterator[StreamEnvelope]
            Server-sent events. Each event has the stream cursor as its `id`, the event type as its `event`, and a stream envelope as its `data`.

        Examples
        --------
        import asyncio

        from elevenlabs import AsyncElevenLabs
        from elevenlabs.environment import ElevenLabsEnvironment

        client = AsyncElevenLabs(
            environment=ElevenLabsEnvironment.PRODUCTION,
        )


        async def main() -> None:
            async for chunk in client.agents.conversations.send_message_stream(
                conversation_id="conversation_id",
                input=[
                    {
                        "type": "user_message",
                        "content": [
                            {
                                "type": "text",
                                "text": "text"
                            }
                        ]
                    }
                ],
            ):
                print(chunk)


        asyncio.run(main())
        """
        sync_generator = super().send_message_stream(
            conversation_id, input=input, request_options=request_options
        )

        async def async_generator():
            exhausted = object()
            closing = threading.Event()

            def pull():
                try:
                    return next(sync_generator, exhausted)
                finally:
                    if closing.is_set():
                        sync_generator.close()

            try:
                while True:
                    item = await asyncio.to_thread(pull)
                    if item is exhausted:
                        return
                    yield item
            finally:
                closing.set()
                try:
                    sync_generator.close()
                except ValueError as error:
                    if "already executing" not in str(error):
                        raise

        return async_generator()

    def get_turn(  # type: ignore[override]
        self,
        conversation_id: str,
        turn_id: str,
        *,
        request_options: Optional[RequestOptions] = None,
    ) -> Awaitable[ConversationTurn]:
        """
        Get the status and output of a turn. The status comes from the stored transcript, so a turn that failed after the agent started can show as completed. Only the `stream_ended` event has the real outcome. This endpoint is in alpha and may change.

        Parameters
        ----------
        conversation_id : str
            The Conversation ID

        turn_id : str
            The Turn ID

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ConversationTurn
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
            await client.agents.conversations.get_turn(
                conversation_id="conversation_id",
                turn_id="321856",
            )


        asyncio.run(main())
        """
        return to_async(super().get_turn)(
            conversation_id, turn_id, request_options=request_options
        )

    def stop_turn(  # type: ignore[override]
        self,
        conversation_id: str,
        *,
        request: Optional[StopConversationTurnRequest] = None,
        request_options: Optional[RequestOptions] = None,
    ) -> Awaitable[Union[ConversationTurn, ConversationTurn]]:
        """
        Stop the latest turn of a conversation, and wait until it ends. The turn then has the `interrupted` status, or its own status if it ended before the stop. If the turn does not end in time, the endpoint returns 202 and `in_progress`. This endpoint is in alpha and may change.

        Parameters
        ----------
        conversation_id : str
            The Conversation ID

        request : typing.Optional[StopConversationTurnRequest]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Union[ConversationTurn, ConversationTurn]
            Successful Response

        Examples
        --------
        import asyncio

        from elevenlabs import AsyncElevenLabs
        from elevenlabs.environment import ElevenLabsEnvironment
        from elevenlabs.types import StopConversationTurnRequest

        client = AsyncElevenLabs(
            environment=ElevenLabsEnvironment.PRODUCTION,
        )


        async def main() -> None:
            await client.agents.conversations.stop_turn(
                conversation_id="conversation_id",
                request=StopConversationTurnRequest(

                ),
            )


        asyncio.run(main())
        """
        return to_async(super().stop_turn)(
            conversation_id, request=request, request_options=request_options
        )

    def stream_turn_events(  # type: ignore[override]
        self,
        conversation_id: str,
        turn_id: str,
        *,
        last_event_id: Union[str, None] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> AsyncGenerator[StreamEnvelope, None]:
        """
        Stream the events of a turn as server-sent events. Send `Last-Event-ID` to resume after an event. The server keeps events for about an hour. This endpoint is in alpha and may change.

        Parameters
        ----------
        conversation_id : str
            The Conversation ID

        turn_id : str
            The Turn ID

        last_event_id : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.AsyncIterator[StreamEnvelope]
            Server-sent events. Each event has the stream cursor as its `id`, the event type as its `event`, and a stream envelope as its `data`.

        Examples
        --------
        import asyncio

        from elevenlabs import AsyncElevenLabs
        from elevenlabs.environment import ElevenLabsEnvironment

        client = AsyncElevenLabs(
            environment=ElevenLabsEnvironment.PRODUCTION,
        )


        async def main() -> None:
            async for chunk in client.agents.conversations.stream_turn_events(
                conversation_id="conversation_id",
                turn_id="81050569316",
                last_event_id="Last-Event-ID",
            ):
                print(chunk)


        asyncio.run(main())
        """
        sync_generator = super().stream_turn_events(
            conversation_id,
            turn_id,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {"last_event_id": last_event_id}.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )

        async def async_generator():
            exhausted = object()
            closing = threading.Event()

            def pull():
                try:
                    return next(sync_generator, exhausted)
                finally:
                    if closing.is_set():
                        sync_generator.close()

            try:
                while True:
                    item = await asyncio.to_thread(pull)
                    if item is exhausted:
                        return
                    yield item
            finally:
                closing.set()
                try:
                    sync_generator.close()
                except ValueError as error:
                    if "already executing" not in str(error):
                        raise

        return async_generator()


class AsyncRawConversationsClient:
    """
    Async raw-response client for AsyncConversationsClient.
    """

    def __init__(self, client: AsyncConversationsClient):
        self._client = client
        self._client_wrapper = client._client_wrapper

    async def get_signed_url(
        self,
        *,
        agent_id: str,
        include_conversation_id: Union[bool, None] = SENTINEL,
        branch_id: Union[str, None] = SENTINEL,
        version_id: Union[str, None] = SENTINEL,
        environment: Union[str, None] = SENTINEL,
        debug_events_request: Union[bool, None] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[ConversationSignedUrlResponseModel]:
        data = await AsyncConversationsClient.get_signed_url(
            self._client,
            agent_id=agent_id,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "include_conversation_id": include_conversation_id,
                        "branch_id": branch_id,
                        "version_id": version_id,
                        "environment": environment,
                        "debug_events_request": debug_events_request,
                    }.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)

    async def get_webrtc_token(
        self,
        *,
        agent_id: str,
        participant_name: Union[str, None] = SENTINEL,
        branch_id: Union[str, None] = SENTINEL,
        version_id: Union[str, None] = SENTINEL,
        environment: Union[str, None] = SENTINEL,
        debug_events_request: Union[bool, None] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[TokenResponseModel]:
        data = await AsyncConversationsClient.get_webrtc_token(
            self._client,
            agent_id=agent_id,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "participant_name": participant_name,
                        "branch_id": branch_id,
                        "version_id": version_id,
                        "environment": environment,
                        "debug_events_request": debug_events_request,
                    }.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)

    async def list(
        self,
        *,
        cursor: Union[str, None] = SENTINEL,
        agent_id: Union[str, None] = SENTINEL,
        visited_agent_ids: Union[List[str], None] = SENTINEL,
        visited_agent_branch_ids: Union[List[str], None] = SENTINEL,
        triggered_procedure_ids: Union[List[str], None] = SENTINEL,
        call_successful: Union[EvaluationResultFilter, None] = SENTINEL,
        call_start_before_unix: Union[int, None] = SENTINEL,
        call_start_after_unix: Union[int, None] = SENTINEL,
        call_duration_min_secs: Union[int, None] = SENTINEL,
        call_duration_max_secs: Union[int, None] = SENTINEL,
        rating_max: Union[int, None] = SENTINEL,
        rating_min: Union[int, None] = SENTINEL,
        has_feedback_comment: Union[bool, None] = SENTINEL,
        user_id: Union[str, None] = SENTINEL,
        evaluation_params: Union[List[str], None] = SENTINEL,
        data_collection_params: Union[List[str], None] = SENTINEL,
        dynamic_variable_params: Union[List[str], None] = SENTINEL,
        data_collection_filter: Union[str, None] = SENTINEL,
        dynamic_variable_filter: Union[str, None] = SENTINEL,
        data_collection_ids: Union[List[str], None] = SENTINEL,
        evaluation_criteria_ids: Union[List[str], None] = SENTINEL,
        tool_names: Union[List[str], None] = SENTINEL,
        tool_names_successful: Union[List[str], None] = SENTINEL,
        tool_names_errored: Union[List[str], None] = SENTINEL,
        tool_ids: Union[List[str], None] = SENTINEL,
        tool_ids_successful: Union[List[str], None] = SENTINEL,
        tool_ids_errored: Union[List[str], None] = SENTINEL,
        include_invalid_tool_calls: Union[bool, None] = SENTINEL,
        main_languages: Union[List[str], None] = SENTINEL,
        phone_number_ids: Union[List[str], None] = SENTINEL,
        whatsapp_phone_number_ids: Union[List[str], None] = SENTINEL,
        page_size: Union[int, None] = SENTINEL,
        summary_mode: Union[ListSummaryMode, None] = SENTINEL,
        search: Union[str, None] = SENTINEL,
        conversation_initiation_source: Union[
            ConversationInitiationSource, None
        ] = SENTINEL,
        text_only: Union[bool, None] = SENTINEL,
        conversation_product_type: Union[ConversationProduct, None] = SENTINEL,
        branch_id: Union[str, None] = SENTINEL,
        version_id: Union[str, None] = SENTINEL,
        parent_conversation_id: Union[str, None] = SENTINEL,
        topic_ids: Union[List[str], None] = SENTINEL,
        exclude_statuses: Union[List[ListExcludeStatuses], None] = SENTINEL,
        tag_ids: Union[List[str], None] = SENTINEL,
        workflow_node_entered_id: Union[str, None] = SENTINEL,
        termination_reasons: Union[List[str], None] = SENTINEL,
        guardrail_types: Union[List[GuardrailType], None] = SENTINEL,
        custom_guardrail_names: Union[List[str], None] = SENTINEL,
        sort_direction: Union[SortDirection, None] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[GetConversationsPageResponseModel]:
        data = await AsyncConversationsClient.list(
            self._client,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "cursor": cursor,
                        "agent_id": agent_id,
                        "visited_agent_ids": visited_agent_ids,
                        "visited_agent_branch_ids": visited_agent_branch_ids,
                        "triggered_procedure_ids": triggered_procedure_ids,
                        "call_successful": call_successful,
                        "call_start_before_unix": call_start_before_unix,
                        "call_start_after_unix": call_start_after_unix,
                        "call_duration_min_secs": call_duration_min_secs,
                        "call_duration_max_secs": call_duration_max_secs,
                        "rating_max": rating_max,
                        "rating_min": rating_min,
                        "has_feedback_comment": has_feedback_comment,
                        "user_id": user_id,
                        "evaluation_params": evaluation_params,
                        "data_collection_params": data_collection_params,
                        "dynamic_variable_params": dynamic_variable_params,
                        "data_collection_filter": data_collection_filter,
                        "dynamic_variable_filter": dynamic_variable_filter,
                        "data_collection_ids": data_collection_ids,
                        "evaluation_criteria_ids": evaluation_criteria_ids,
                        "tool_names": tool_names,
                        "tool_names_successful": tool_names_successful,
                        "tool_names_errored": tool_names_errored,
                        "tool_ids": tool_ids,
                        "tool_ids_successful": tool_ids_successful,
                        "tool_ids_errored": tool_ids_errored,
                        "include_invalid_tool_calls": include_invalid_tool_calls,
                        "main_languages": main_languages,
                        "phone_number_ids": phone_number_ids,
                        "whatsapp_phone_number_ids": whatsapp_phone_number_ids,
                        "page_size": page_size,
                        "summary_mode": summary_mode,
                        "search": search,
                        "conversation_initiation_source": conversation_initiation_source,
                        "text_only": text_only,
                        "conversation_product_type": conversation_product_type,
                        "branch_id": branch_id,
                        "version_id": version_id,
                        "parent_conversation_id": parent_conversation_id,
                        "topic_ids": topic_ids,
                        "exclude_statuses": exclude_statuses,
                        "tag_ids": tag_ids,
                        "workflow_node_entered_id": workflow_node_entered_id,
                        "termination_reasons": termination_reasons,
                        "guardrail_types": guardrail_types,
                        "custom_guardrail_names": custom_guardrail_names,
                        "sort_direction": sort_direction,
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
        agent: AgentMessagesPersistedAgent,
        environment: Union[str, None] = SENTINEL,
        user_id: Union[str, None] = SENTINEL,
        dynamic_variables: Optional[dict] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[CreateAgentConversationResponse]:
        data = await AsyncConversationsClient.create(
            self._client,
            agent=agent,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "environment": environment,
                        "user_id": user_id,
                        "dynamic_variables": dynamic_variables,
                    }.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)

    async def resolve(
        self,
        *,
        agent_id: str,
        reference: str,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[GetConversationResponseModel]:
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
        format: Union[GetFormat, None] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[GetConversationResponseModel]:
        data = await AsyncConversationsClient.get(
            self._client,
            conversation_id,
            **dict[str, Any](
                {k: v for k, v in {"format": format}.items() if v is not SENTINEL}
            ),
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)

    async def delete(
        self, conversation_id: str, *, request_options: Optional[RequestOptions] = None
    ) -> HttpResponse[Any]:
        data = await AsyncConversationsClient.delete(
            self._client, conversation_id, request_options=request_options
        )
        return HttpResponse(data=data, response=self._client._last_response)

    async def get_summary(
        self,
        conversation_id: str,
        *,
        max_messages: Union[int, None] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[GetConversationSummaryResponseModel]:
        data = await AsyncConversationsClient.get_summary(
            self._client,
            conversation_id,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {"max_messages": max_messages}.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)

    async def get_sip_messages(
        self,
        conversation_id: str,
        *,
        page_size: Union[int, None] = SENTINEL,
        cursor: Union[str, None] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[GetSipLogMessagesResponse]:
        data = await AsyncConversationsClient.get_sip_messages(
            self._client,
            conversation_id,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {"page_size": page_size, "cursor": cursor}.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)

    async def send_message(
        self,
        conversation_id: str,
        *,
        input: List[SendConversationMessageRequestInputItem],
        background: Optional[bool] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[Union[ConversationTurn, ConversationTurn]]:
        data = await AsyncConversationsClient.send_message(
            self._client,
            conversation_id,
            input=input,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {"background": background}.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)

    def send_message_stream(
        self,
        conversation_id: str,
        *,
        input: List[SendConversationMessageStreamRequestInputItem],
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[AsyncGenerator[StreamEnvelope, None]]:
        _call_client = self._client._for_one_call()
        data = AsyncConversationsClient.send_message_stream(
            _call_client, conversation_id, input=input, request_options=request_options
        )
        return HttpResponse(
            data=data, response_source=lambda: _call_client._last_response
        )

    async def get_turn(
        self,
        conversation_id: str,
        turn_id: str,
        *,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[ConversationTurn]:
        data = await AsyncConversationsClient.get_turn(
            self._client, conversation_id, turn_id, request_options=request_options
        )
        return HttpResponse(data=data, response=self._client._last_response)

    async def stop_turn(
        self,
        conversation_id: str,
        *,
        request: Optional[StopConversationTurnRequest] = None,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[Union[ConversationTurn, ConversationTurn]]:
        data = await AsyncConversationsClient.stop_turn(
            self._client,
            conversation_id,
            request=request,
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)

    def stream_turn_events(
        self,
        conversation_id: str,
        turn_id: str,
        *,
        last_event_id: Union[str, None] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[AsyncGenerator[StreamEnvelope, None]]:
        _call_client = self._client._for_one_call()
        data = AsyncConversationsClient.stream_turn_events(
            _call_client,
            conversation_id,
            turn_id,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {"last_event_id": last_event_id}.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )
        return HttpResponse(
            data=data, response_source=lambda: _call_client._last_response
        )
