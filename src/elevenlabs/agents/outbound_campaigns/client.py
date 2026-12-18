from typing import Any, Optional, cast as _typing_cast, List, Union
from ...services.utils.validator import Validator
from ...services.utils.base_service import BaseService
from ...types.utils.sentinel import SENTINEL
from ...types.utils.cast_models import cast_models
from ...types.utils.base_model import construct_lenient
from ...types.utils.base_model import build_request_model
from ...types import (
    CampaignFollowUpRequestsResponse,
    CampaignPageResponse,
    CampaignProgressResponse,
    CampaignResponse,
    CampaignStatus,
    CampaignVariant,
    HttpValidationError,
    Mode,
    OutboundChannel,
    PauseAllCampaignsResponse,
    PolicyConfigInput,
    StopAllCampaignsResponse,
    SubmitCampaignRecipient,
    SubmitCampaignRequest,
    SubmitCampaignRequestChannelConfig,
    SubmitCampaignResponse,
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
    from .config.client import (
        ConfigClient as _ConfigClient,
        AsyncConfigClient as _AsyncConfigClient,
    )
    from .leads.client import (
        LeadsClient as _LeadsClient,
        AsyncLeadsClient as _AsyncLeadsClient,
    )
    from .calls.client import (
        CallsClient as _CallsClient,
        AsyncCallsClient as _AsyncCallsClient,
    )
    from .attention.client import (
        AttentionClient as _AttentionClient,
        AsyncAttentionClient as _AsyncAttentionClient,
    )


class OutboundCampaignsClient(BaseService):
    """
    Fern-style resource client for OutboundCampaignsClient.
    Exposes this resource's endpoints and, when the resource has sub-resources, lazy
    accessors to its child clients (`client.<parent>.<child>.method(...)`).
    Inherits authentication, base-url and request handling from BaseService.
    """

    def __init__(self, *args, **kwargs):
        """Initialize the resource client, its child clients and method-level configs."""
        super().__init__(*args, **kwargs)
        self._raw_client = self.with_raw_response
        self._config: Any = None
        self._leads: Any = None
        self._calls: Any = None
        self._attention: Any = None
        self._list_config: SdkConfig = {}
        self._pause_all_config: SdkConfig = {}
        self._stop_all_config: SdkConfig = {}
        self._create_config: SdkConfig = {}
        self._get_config: SdkConfig = {}
        self._get_progress_config: SdkConfig = {}
        self._get_follow_up_requests_config: SdkConfig = {}
        self._pause_config: SdkConfig = {}
        self._resume_config: SdkConfig = {}
        self._stop_config: SdkConfig = {}

    @property
    def config(self) -> "_ConfigClient":
        """Lazily construct and return the config sub-resource client."""
        if self._config is None:
            from .config.client import ConfigClient

            _child = ConfigClient(base_url=self.base_url)
            _child._default_headers = self._default_headers.copy()
            _child._global_headers = self._global_headers
            _child._timeout = self._timeout
            _child._service_config = self._service_config
            _child._update_request_handler()
            self._config = _child
        return self._config

    @property
    def leads(self) -> "_LeadsClient":
        """Lazily construct and return the leads sub-resource client."""
        if self._leads is None:
            from .leads.client import LeadsClient

            _child = LeadsClient(base_url=self.base_url)
            _child._default_headers = self._default_headers.copy()
            _child._global_headers = self._global_headers
            _child._timeout = self._timeout
            _child._service_config = self._service_config
            _child._update_request_handler()
            self._leads = _child
        return self._leads

    @property
    def calls(self) -> "_CallsClient":
        """Lazily construct and return the calls sub-resource client."""
        if self._calls is None:
            from .calls.client import CallsClient

            _child = CallsClient(base_url=self.base_url)
            _child._default_headers = self._default_headers.copy()
            _child._global_headers = self._global_headers
            _child._timeout = self._timeout
            _child._service_config = self._service_config
            _child._update_request_handler()
            self._calls = _child
        return self._calls

    @property
    def attention(self) -> "_AttentionClient":
        """Lazily construct and return the attention sub-resource client."""
        if self._attention is None:
            from .attention.client import AttentionClient

            _child = AttentionClient(base_url=self.base_url)
            _child._default_headers = self._default_headers.copy()
            _child._global_headers = self._global_headers
            _child._timeout = self._timeout
            _child._service_config = self._service_config
            _child._update_request_handler()
            self._attention = _child
        return self._attention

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
        if self._config is not None:
            self._config.set_base_url(base_url)
        if self._leads is not None:
            self._leads.set_base_url(base_url)
        if self._calls is not None:
            self._calls.set_base_url(base_url)
        if self._attention is not None:
            self._attention.set_base_url(base_url)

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
        if self._config is not None:
            self._config.set_config(config)
        if self._leads is not None:
            self._leads.set_config(config)
        if self._calls is not None:
            self._calls.set_config(config)
        if self._attention is not None:
            self._attention.set_config(config)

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
        if self._config is not None:
            self._config.set_timeout(timeout)
        if self._leads is not None:
            self._leads.set_timeout(timeout)
        if self._calls is not None:
            self._calls.set_timeout(timeout)
        if self._attention is not None:
            self._attention.set_timeout(timeout)

        return self

    def set_list_config(self, config: SdkConfig):
        """
        Sets method-level configuration for list.

        :param SdkConfig config: Configuration dictionary to override service-level defaults.
        :return: The service instance for method chaining.
        """
        self._list_config = config
        return self

    def set_pause_all_config(self, config: SdkConfig):
        """
        Sets method-level configuration for pause_all.

        :param SdkConfig config: Configuration dictionary to override service-level defaults.
        :return: The service instance for method chaining.
        """
        self._pause_all_config = config
        return self

    def set_stop_all_config(self, config: SdkConfig):
        """
        Sets method-level configuration for stop_all.

        :param SdkConfig config: Configuration dictionary to override service-level defaults.
        :return: The service instance for method chaining.
        """
        self._stop_all_config = config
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

    def set_get_progress_config(self, config: SdkConfig):
        """
        Sets method-level configuration for get_progress.

        :param SdkConfig config: Configuration dictionary to override service-level defaults.
        :return: The service instance for method chaining.
        """
        self._get_progress_config = config
        return self

    def set_get_follow_up_requests_config(self, config: SdkConfig):
        """
        Sets method-level configuration for get_follow_up_requests.

        :param SdkConfig config: Configuration dictionary to override service-level defaults.
        :return: The service instance for method chaining.
        """
        self._get_follow_up_requests_config = config
        return self

    def set_pause_config(self, config: SdkConfig):
        """
        Sets method-level configuration for pause.

        :param SdkConfig config: Configuration dictionary to override service-level defaults.
        :return: The service instance for method chaining.
        """
        self._pause_config = config
        return self

    def set_resume_config(self, config: SdkConfig):
        """
        Sets method-level configuration for resume.

        :param SdkConfig config: Configuration dictionary to override service-level defaults.
        :return: The service instance for method chaining.
        """
        self._resume_config = config
        return self

    def set_stop_config(self, config: SdkConfig):
        """
        Sets method-level configuration for stop.

        :param SdkConfig config: Configuration dictionary to override service-level defaults.
        :return: The service instance for method chaining.
        """
        self._stop_config = config
        return self

    @property
    def with_raw_response(self) -> "RawOutboundCampaignsClient":
        """
        Returns a raw-response client whose methods mirror this resource but return
        ``HttpResponse[T]`` (parsed body plus the raw status code and headers) instead of
        the bare deserialized body.
        """
        return RawOutboundCampaignsClient(self)

    @cast_models
    def list(
        self,
        *,
        page_size: Union[int, None] = SENTINEL,
        status: Union[List[CampaignStatus], None] = SENTINEL,
        agent_id: Union[str, None] = SENTINEL,
        channel: Union[OutboundChannel, None] = SENTINEL,
        mode: Union[Mode, None] = SENTINEL,
        search: Union[str, None] = SENTINEL,
        cursor: Union[str, None] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> CampaignPageResponse:
        """
        List the workspace's outbound campaigns, newest first.

        Parameters
        ----------
        page_size : typing.Optional[int]
            How many items to return at most.

        status : typing.Optional[typing.Sequence[CampaignStatus]]
            Only campaigns in one of these statuses.

        agent_id : typing.Optional[str]
            Only campaigns run by this agent.

        channel : typing.Optional[OutboundChannel]
            Only campaigns on this channel.

        mode : typing.Optional[Mode]
            Only voice or only message campaigns.

        search : typing.Optional[str]
            Only campaigns whose name contains this text, or whose ID is exactly this text.

        cursor : typing.Optional[str]
            Used for fetching next page. Cursor is returned in the response.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CampaignPageResponse
            Successful Response

        Examples
        --------
        from elevenlabs import ElevenLabs
        from elevenlabs.environment import ElevenLabsEnvironment
        from elevenlabs.types import OutboundChannel, Mode

        client = ElevenLabs(
            environment=ElevenLabsEnvironment.PRODUCTION,
        )
        client.agents.outbound_campaigns.list(
            page_size=100,
            status=[
                "draft"
            ],
            agent_id="agent_id",
            channel="phone",
            mode="voice",
            search="search",
            cursor="cursor",
        )
        """

        Validator(int).is_optional().is_nullable().validate(page_size, "page_size")
        Validator(CampaignStatus).is_array().is_optional().is_nullable().validate(
            status, "status"
        )
        Validator(str).is_optional().is_nullable().validate(agent_id, "agent_id")
        Validator(OutboundChannel).is_optional().is_nullable().validate(
            channel, "channel"
        )
        Validator(Mode).is_optional().is_nullable().validate(mode, "mode")
        Validator(str).is_optional().is_nullable().validate(search, "search")
        Validator(str).is_optional().is_nullable().validate(cursor, "cursor")

        resolved_config = self._get_resolved_config(self._list_config, request_options)

        serialized_request = (
            Serializer(
                f"{self._resolve_base_url(resolved_config) or ElevenLabsEnvironment.DEFAULT.url}/v1/convai/outbound-campaigns/campaigns",
                [],
                resolved_config,
            )
            .add_header("xi-api-key", self._global_headers.get("xi-api-key"))
            .add_query("page_size", page_size)
            .add_query("status", status)
            .add_query("agent_id", agent_id)
            .add_query("channel", channel)
            .add_query("mode", mode)
            .add_query("search", search)
            .add_query("cursor", cursor)
            .serialize()
            .set_method("GET")
        )

        response, _response_status, _ = self.send_request(serialized_request)
        return _typing_cast(
            CampaignPageResponse,
            (
                None
                if response in (b"", "")
                else (
                    CampaignPageResponse.model_validate(response)
                    if should_validate_response(resolved_config)
                    else construct_lenient(CampaignPageResponse, response)
                )
            ),
        )

    @cast_models
    def pause_all(
        self, *, request_options: Optional[RequestOptions] = None
    ) -> PauseAllCampaignsResponse:
        """
        Pause every running outbound campaign in the workspace. Paused campaigns place no new calls until resumed.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PauseAllCampaignsResponse
            Successful Response

        Examples
        --------
        from elevenlabs import ElevenLabs
        from elevenlabs.environment import ElevenLabsEnvironment

        client = ElevenLabs(
            environment=ElevenLabsEnvironment.PRODUCTION,
        )
        client.agents.outbound_campaigns.pause_all()
        """

        resolved_config = self._get_resolved_config(
            self._pause_all_config, request_options
        )

        serialized_request = (
            Serializer(
                f"{self._resolve_base_url(resolved_config) or ElevenLabsEnvironment.DEFAULT.url}/v1/convai/outbound-campaigns/campaigns/pause-all",
                [],
                resolved_config,
            )
            .add_header("xi-api-key", self._global_headers.get("xi-api-key"))
            .serialize()
            .set_method("POST")
        )

        response, status, _ = self.send_request(serialized_request)
        return _typing_cast(
            PauseAllCampaignsResponse,
            (
                None
                if response in (b"", "")
                else (
                    PauseAllCampaignsResponse.model_validate(response)
                    if should_validate_response(resolved_config)
                    else construct_lenient(PauseAllCampaignsResponse, response)
                )
            ),
        )

    @cast_models
    def stop_all(
        self, *, request_options: Optional[RequestOptions] = None
    ) -> StopAllCampaignsResponse:
        """
        Stop every outbound campaign in the workspace that hasn't finished. Returns `202` while calls already placed are still finishing.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        StopAllCampaignsResponse
            Successful Response

        Examples
        --------
        from elevenlabs import ElevenLabs
        from elevenlabs.environment import ElevenLabsEnvironment

        client = ElevenLabs(
            environment=ElevenLabsEnvironment.PRODUCTION,
        )
        client.agents.outbound_campaigns.stop_all()
        """

        resolved_config = self._get_resolved_config(
            self._stop_all_config, request_options
        )

        serialized_request = (
            Serializer(
                f"{self._resolve_base_url(resolved_config) or ElevenLabsEnvironment.DEFAULT.url}/v1/convai/outbound-campaigns/campaigns/stop-all",
                [],
                resolved_config,
            )
            .add_header("xi-api-key", self._global_headers.get("xi-api-key"))
            .serialize()
            .set_method("POST")
        )

        response, status, _ = self.send_request(serialized_request)
        return _typing_cast(
            StopAllCampaignsResponse,
            (
                None
                if response in (b"", "")
                else (
                    StopAllCampaignsResponse.model_validate(response)
                    if should_validate_response(resolved_config)
                    else construct_lenient(StopAllCampaignsResponse, response)
                )
            ),
        )

    @cast_models
    def create(
        self,
        *,
        call_name: str,
        agent_id: str,
        recipients: List[SubmitCampaignRecipient],
        channel_config: SubmitCampaignRequestChannelConfig,
        scheduled_time_unix: Union[int, None] = SENTINEL,
        timezone: Union[str, None] = SENTINEL,
        branch_id: Union[str, None] = SENTINEL,
        environment: Union[str, None] = SENTINEL,
        target_concurrency_limit: Union[int, None] = SENTINEL,
        idempotency_key: Union[str, None] = SENTINEL,
        policy: Optional[PolicyConfigInput] = SENTINEL,
        variant: Optional[CampaignVariant] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> SubmitCampaignResponse:
        """
        Create an outbound campaign that calls or messages each recipient with the agent, within the policy's calling windows, retrying and following up as it allows. Returns `201` for a new campaign. A repeated request, matched by `idempotency_key` or else by its body, returns the existing campaign with `created` false.

        Parameters
        ----------
        call_name : str
            The campaign's name.

        agent_id : str
            The agent that places the calls.

        recipients : typing.Sequence[SubmitCampaignRecipient]
            Who to call. Each recipient becomes a lead of the campaign.

        channel_config : SubmitCampaignRequestChannelConfig

        scheduled_time_unix : typing.Optional[int]
            When to start calling; omit to start now. Calls still wait for the next calling window.

        timezone : typing.Optional[str]
            IANA timezone to read the calling windows in, overriding the policy's.

        branch_id : typing.Optional[str]
            The agent branch to call with.

        environment : typing.Optional[str]
            The environment to resolve the agent's environment variables in.

        target_concurrency_limit : typing.Optional[int]
            The most calls to place at once.

        idempotency_key : typing.Optional[str]
            Makes the request safe to retry: a repeat with the same key returns the campaign it created.

        policy : typing.Optional[PolicyConfigInput]
            Policy to snapshot onto the campaign. When set, it wins over the workspace default and any per-agent override; when omitted, the workspace configuration must exist and supplies the policy.

        variant : typing.Optional[CampaignVariant]
            `simple` runs one attempt per recipient with always-on calling windows and nothing collected, and cannot be combined with `policy`. `advanced` uses `policy` or the workspace configuration, and is the default for voice campaigns.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SubmitCampaignResponse
            Successful Response

        Examples
        --------
        from elevenlabs import ElevenLabs
        from elevenlabs.environment import ElevenLabsEnvironment

        client = ElevenLabs(
            environment=ElevenLabsEnvironment.PRODUCTION,
        )
        client.agents.outbound_campaigns.create(
            call_name="call_name",
            agent_id="agent_id",
            recipients=[
                {}
            ],
            policy={
                "timezone": "UTC"
            },
            channel_config={
                "agent_phone_number_id": "agent_phone_number_id"
            },
        )
        """

        resolved_config = self._get_resolved_config(
            self._create_config, request_options
        )

        request_body = build_request_model(
            SubmitCampaignRequest,
            call_name=call_name,
            agent_id=agent_id,
            recipients=recipients,
            channel_config=channel_config,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "scheduled_time_unix": scheduled_time_unix,
                        "timezone": timezone,
                        "branch_id": branch_id,
                        "environment": environment,
                        "target_concurrency_limit": target_concurrency_limit,
                        "idempotency_key": idempotency_key,
                        "policy": policy,
                        "variant": variant,
                    }.items()
                    if v is not SENTINEL
                }
            ),
        )
        Validator(SubmitCampaignRequest).validate(request_body, "request_body")
        serialized_request = (
            Serializer(
                f"{self._resolve_base_url(resolved_config) or ElevenLabsEnvironment.DEFAULT.url}/v1/convai/outbound-campaigns/campaigns/submit",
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
            SubmitCampaignResponse,
            (
                None
                if response in (b"", "")
                else (
                    SubmitCampaignResponse.model_validate(response)
                    if should_validate_response(resolved_config)
                    else construct_lenient(SubmitCampaignResponse, response)
                )
            ),
        )

    @cast_models
    def get(
        self, campaign_id: str, *, request_options: Optional[RequestOptions] = None
    ) -> CampaignResponse:
        """
        Get an outbound campaign and its lead counts.

        Parameters
        ----------
        campaign_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CampaignResponse
            Successful Response

        Examples
        --------
        from elevenlabs import ElevenLabs
        from elevenlabs.environment import ElevenLabsEnvironment

        client = ElevenLabs(
            environment=ElevenLabsEnvironment.PRODUCTION,
        )
        client.agents.outbound_campaigns.get(
            campaign_id="campaign_id",
        )
        """

        Validator(str).validate(campaign_id, "campaign_id")

        resolved_config = self._get_resolved_config(self._get_config, request_options)

        serialized_request = (
            Serializer(
                f"{self._resolve_base_url(resolved_config) or ElevenLabsEnvironment.DEFAULT.url}/v1/convai/outbound-campaigns/campaigns/{{campaign_id}}",
                [],
                resolved_config,
            )
            .add_header("xi-api-key", self._global_headers.get("xi-api-key"))
            .add_path("campaign_id", campaign_id)
            .serialize()
            .set_method("GET")
        )

        response, status, _ = self.send_request(serialized_request)
        return _typing_cast(
            CampaignResponse,
            (
                None
                if response in (b"", "")
                else (
                    CampaignResponse.model_validate(response)
                    if should_validate_response(resolved_config)
                    else construct_lenient(CampaignResponse, response)
                )
            ),
        )

    @cast_models
    def get_progress(
        self, campaign_id: str, *, request_options: Optional[RequestOptions] = None
    ) -> CampaignProgressResponse:
        """
        Get where an outbound campaign's leads and calls stand, and when its next call is due.

        Parameters
        ----------
        campaign_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CampaignProgressResponse
            Successful Response

        Examples
        --------
        from elevenlabs import ElevenLabs
        from elevenlabs.environment import ElevenLabsEnvironment

        client = ElevenLabs(
            environment=ElevenLabsEnvironment.PRODUCTION,
        )
        client.agents.outbound_campaigns.get_progress(
            campaign_id="campaign_id",
        )
        """

        Validator(str).validate(campaign_id, "campaign_id")

        resolved_config = self._get_resolved_config(
            self._get_progress_config, request_options
        )

        serialized_request = (
            Serializer(
                f"{self._resolve_base_url(resolved_config) or ElevenLabsEnvironment.DEFAULT.url}/v1/convai/outbound-campaigns/campaigns/{{campaign_id}}/progress",
                [],
                resolved_config,
            )
            .add_header("xi-api-key", self._global_headers.get("xi-api-key"))
            .add_path("campaign_id", campaign_id)
            .serialize()
            .set_method("GET")
        )

        response, status, _ = self.send_request(serialized_request)
        return _typing_cast(
            CampaignProgressResponse,
            (
                None
                if response in (b"", "")
                else (
                    CampaignProgressResponse.model_validate(response)
                    if should_validate_response(resolved_config)
                    else construct_lenient(CampaignProgressResponse, response)
                )
            ),
        )

    @cast_models
    def get_follow_up_requests(
        self, campaign_id: str, *, request_options: Optional[RequestOptions] = None
    ) -> CampaignFollowUpRequestsResponse:
        """
        Count the callbacks and redirects contacts asked for during an outbound campaign's calls.

        Parameters
        ----------
        campaign_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CampaignFollowUpRequestsResponse
            Successful Response

        Examples
        --------
        from elevenlabs import ElevenLabs
        from elevenlabs.environment import ElevenLabsEnvironment

        client = ElevenLabs(
            environment=ElevenLabsEnvironment.PRODUCTION,
        )
        client.agents.outbound_campaigns.get_follow_up_requests(
            campaign_id="campaign_id",
        )
        """

        Validator(str).validate(campaign_id, "campaign_id")

        resolved_config = self._get_resolved_config(
            self._get_follow_up_requests_config, request_options
        )

        serialized_request = (
            Serializer(
                f"{self._resolve_base_url(resolved_config) or ElevenLabsEnvironment.DEFAULT.url}/v1/convai/outbound-campaigns/campaigns/{{campaign_id}}/follow-up-requests",
                [],
                resolved_config,
            )
            .add_header("xi-api-key", self._global_headers.get("xi-api-key"))
            .add_path("campaign_id", campaign_id)
            .serialize()
            .set_method("GET")
        )

        response, status, _ = self.send_request(serialized_request)
        return _typing_cast(
            CampaignFollowUpRequestsResponse,
            (
                None
                if response in (b"", "")
                else (
                    CampaignFollowUpRequestsResponse.model_validate(response)
                    if should_validate_response(resolved_config)
                    else construct_lenient(CampaignFollowUpRequestsResponse, response)
                )
            ),
        )

    @cast_models
    def pause(
        self, campaign_id: str, *, request_options: Optional[RequestOptions] = None
    ) -> CampaignResponse:
        """
        Pause an outbound campaign. It places no new calls until resumed; calls already placed carry on.

        Parameters
        ----------
        campaign_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CampaignResponse
            Successful Response

        Examples
        --------
        from elevenlabs import ElevenLabs
        from elevenlabs.environment import ElevenLabsEnvironment

        client = ElevenLabs(
            environment=ElevenLabsEnvironment.PRODUCTION,
        )
        client.agents.outbound_campaigns.pause(
            campaign_id="campaign_id",
        )
        """

        Validator(str).validate(campaign_id, "campaign_id")

        resolved_config = self._get_resolved_config(self._pause_config, request_options)

        serialized_request = (
            Serializer(
                f"{self._resolve_base_url(resolved_config) or ElevenLabsEnvironment.DEFAULT.url}/v1/convai/outbound-campaigns/campaigns/{{campaign_id}}/pause",
                [],
                resolved_config,
            )
            .add_header("xi-api-key", self._global_headers.get("xi-api-key"))
            .add_path("campaign_id", campaign_id)
            .serialize()
            .set_method("POST")
        )

        response, status, _ = self.send_request(serialized_request)
        return _typing_cast(
            CampaignResponse,
            (
                None
                if response in (b"", "")
                else (
                    CampaignResponse.model_validate(response)
                    if should_validate_response(resolved_config)
                    else construct_lenient(CampaignResponse, response)
                )
            ),
        )

    @cast_models
    def resume(
        self, campaign_id: str, *, request_options: Optional[RequestOptions] = None
    ) -> CampaignResponse:
        """
        Resume a paused outbound campaign, including calls an attention item held back.

        Parameters
        ----------
        campaign_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CampaignResponse
            Successful Response

        Examples
        --------
        from elevenlabs import ElevenLabs
        from elevenlabs.environment import ElevenLabsEnvironment

        client = ElevenLabs(
            environment=ElevenLabsEnvironment.PRODUCTION,
        )
        client.agents.outbound_campaigns.resume(
            campaign_id="campaign_id",
        )
        """

        Validator(str).validate(campaign_id, "campaign_id")

        resolved_config = self._get_resolved_config(
            self._resume_config, request_options
        )

        serialized_request = (
            Serializer(
                f"{self._resolve_base_url(resolved_config) or ElevenLabsEnvironment.DEFAULT.url}/v1/convai/outbound-campaigns/campaigns/{{campaign_id}}/resume",
                [],
                resolved_config,
            )
            .add_header("xi-api-key", self._global_headers.get("xi-api-key"))
            .add_path("campaign_id", campaign_id)
            .serialize()
            .set_method("POST")
        )

        response, status, _ = self.send_request(serialized_request)
        return _typing_cast(
            CampaignResponse,
            (
                None
                if response in (b"", "")
                else (
                    CampaignResponse.model_validate(response)
                    if should_validate_response(resolved_config)
                    else construct_lenient(CampaignResponse, response)
                )
            ),
        )

    @cast_models
    def stop(
        self, campaign_id: str, *, request_options: Optional[RequestOptions] = None
    ) -> CampaignResponse:
        """
        Stop an outbound campaign for good: queued calls are cancelled and no lead is called again. Returns `202` with the campaign `stopping` while calls already placed are still finishing.

        Parameters
        ----------
        campaign_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CampaignResponse
            Successful Response

        Examples
        --------
        from elevenlabs import ElevenLabs
        from elevenlabs.environment import ElevenLabsEnvironment

        client = ElevenLabs(
            environment=ElevenLabsEnvironment.PRODUCTION,
        )
        client.agents.outbound_campaigns.stop(
            campaign_id="campaign_id",
        )
        """

        Validator(str).validate(campaign_id, "campaign_id")

        resolved_config = self._get_resolved_config(self._stop_config, request_options)

        serialized_request = (
            Serializer(
                f"{self._resolve_base_url(resolved_config) or ElevenLabsEnvironment.DEFAULT.url}/v1/convai/outbound-campaigns/campaigns/{{campaign_id}}/stop",
                [],
                resolved_config,
            )
            .add_header("xi-api-key", self._global_headers.get("xi-api-key"))
            .add_path("campaign_id", campaign_id)
            .serialize()
            .set_method("POST")
        )

        response, status, _ = self.send_request(serialized_request)
        return _typing_cast(
            CampaignResponse,
            (
                None
                if response in (b"", "")
                else (
                    CampaignResponse.model_validate(response)
                    if should_validate_response(resolved_config)
                    else construct_lenient(CampaignResponse, response)
                )
            ),
        )


class RawOutboundCampaignsClient:
    """
    Raw-response client for OutboundCampaignsClient.

    Each method delegates to the matching :class:`OutboundCampaignsClient` method and wraps the result in
    an ``HttpResponse[T]`` so callers can read ``.data`` alongside ``.status_code`` and
    ``.headers``.
    """

    def __init__(self, client: OutboundCampaignsClient):
        self._client = client
        self._client_wrapper = client._client_wrapper

    def list(
        self,
        *,
        page_size: Union[int, None] = SENTINEL,
        status: Union[List[CampaignStatus], None] = SENTINEL,
        agent_id: Union[str, None] = SENTINEL,
        channel: Union[OutboundChannel, None] = SENTINEL,
        mode: Union[Mode, None] = SENTINEL,
        search: Union[str, None] = SENTINEL,
        cursor: Union[str, None] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[CampaignPageResponse]:
        data = OutboundCampaignsClient.list(
            self._client,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "page_size": page_size,
                        "status": status,
                        "agent_id": agent_id,
                        "channel": channel,
                        "mode": mode,
                        "search": search,
                        "cursor": cursor,
                    }.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)

    def pause_all(
        self, *, request_options: Optional[RequestOptions] = None
    ) -> HttpResponse[PauseAllCampaignsResponse]:
        data = OutboundCampaignsClient.pause_all(
            self._client, request_options=request_options
        )
        return HttpResponse(data=data, response=self._client._last_response)

    def stop_all(
        self, *, request_options: Optional[RequestOptions] = None
    ) -> HttpResponse[StopAllCampaignsResponse]:
        data = OutboundCampaignsClient.stop_all(
            self._client, request_options=request_options
        )
        return HttpResponse(data=data, response=self._client._last_response)

    def create(
        self,
        *,
        call_name: str,
        agent_id: str,
        recipients: List[SubmitCampaignRecipient],
        channel_config: SubmitCampaignRequestChannelConfig,
        scheduled_time_unix: Union[int, None] = SENTINEL,
        timezone: Union[str, None] = SENTINEL,
        branch_id: Union[str, None] = SENTINEL,
        environment: Union[str, None] = SENTINEL,
        target_concurrency_limit: Union[int, None] = SENTINEL,
        idempotency_key: Union[str, None] = SENTINEL,
        policy: Optional[PolicyConfigInput] = SENTINEL,
        variant: Optional[CampaignVariant] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[SubmitCampaignResponse]:
        data = OutboundCampaignsClient.create(
            self._client,
            call_name=call_name,
            agent_id=agent_id,
            recipients=recipients,
            channel_config=channel_config,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "scheduled_time_unix": scheduled_time_unix,
                        "timezone": timezone,
                        "branch_id": branch_id,
                        "environment": environment,
                        "target_concurrency_limit": target_concurrency_limit,
                        "idempotency_key": idempotency_key,
                        "policy": policy,
                        "variant": variant,
                    }.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)

    def get(
        self, campaign_id: str, *, request_options: Optional[RequestOptions] = None
    ) -> HttpResponse[CampaignResponse]:
        data = OutboundCampaignsClient.get(
            self._client, campaign_id, request_options=request_options
        )
        return HttpResponse(data=data, response=self._client._last_response)

    def get_progress(
        self, campaign_id: str, *, request_options: Optional[RequestOptions] = None
    ) -> HttpResponse[CampaignProgressResponse]:
        data = OutboundCampaignsClient.get_progress(
            self._client, campaign_id, request_options=request_options
        )
        return HttpResponse(data=data, response=self._client._last_response)

    def get_follow_up_requests(
        self, campaign_id: str, *, request_options: Optional[RequestOptions] = None
    ) -> HttpResponse[CampaignFollowUpRequestsResponse]:
        data = OutboundCampaignsClient.get_follow_up_requests(
            self._client, campaign_id, request_options=request_options
        )
        return HttpResponse(data=data, response=self._client._last_response)

    def pause(
        self, campaign_id: str, *, request_options: Optional[RequestOptions] = None
    ) -> HttpResponse[CampaignResponse]:
        data = OutboundCampaignsClient.pause(
            self._client, campaign_id, request_options=request_options
        )
        return HttpResponse(data=data, response=self._client._last_response)

    def resume(
        self, campaign_id: str, *, request_options: Optional[RequestOptions] = None
    ) -> HttpResponse[CampaignResponse]:
        data = OutboundCampaignsClient.resume(
            self._client, campaign_id, request_options=request_options
        )
        return HttpResponse(data=data, response=self._client._last_response)

    def stop(
        self, campaign_id: str, *, request_options: Optional[RequestOptions] = None
    ) -> HttpResponse[CampaignResponse]:
        data = OutboundCampaignsClient.stop(
            self._client, campaign_id, request_options=request_options
        )
        return HttpResponse(data=data, response=self._client._last_response)


class AsyncOutboundCampaignsClient(OutboundCampaignsClient):
    """
    Async wrapper for OutboundCampaignsClient. Mirrors the sync client's endpoints (awaitable) and, for a
    resource with sub-resources, its lazy child accessors (returning the async child clients).
    """

    @property
    def config(self) -> "_AsyncConfigClient":
        """Lazily construct and return the async config sub-resource client."""
        if self._config is None:
            from .config.client import AsyncConfigClient

            _child = AsyncConfigClient(base_url=self.base_url)
            _child._default_headers = self._default_headers.copy()
            _child._global_headers = self._global_headers
            _child._timeout = self._timeout
            _child._service_config = self._service_config
            _child._update_request_handler()
            self._config = _child
        return self._config

    @property
    def leads(self) -> "_AsyncLeadsClient":
        """Lazily construct and return the async leads sub-resource client."""
        if self._leads is None:
            from .leads.client import AsyncLeadsClient

            _child = AsyncLeadsClient(base_url=self.base_url)
            _child._default_headers = self._default_headers.copy()
            _child._global_headers = self._global_headers
            _child._timeout = self._timeout
            _child._service_config = self._service_config
            _child._update_request_handler()
            self._leads = _child
        return self._leads

    @property
    def calls(self) -> "_AsyncCallsClient":
        """Lazily construct and return the async calls sub-resource client."""
        if self._calls is None:
            from .calls.client import AsyncCallsClient

            _child = AsyncCallsClient(base_url=self.base_url)
            _child._default_headers = self._default_headers.copy()
            _child._global_headers = self._global_headers
            _child._timeout = self._timeout
            _child._service_config = self._service_config
            _child._update_request_handler()
            self._calls = _child
        return self._calls

    @property
    def attention(self) -> "_AsyncAttentionClient":
        """Lazily construct and return the async attention sub-resource client."""
        if self._attention is None:
            from .attention.client import AsyncAttentionClient

            _child = AsyncAttentionClient(base_url=self.base_url)
            _child._default_headers = self._default_headers.copy()
            _child._global_headers = self._global_headers
            _child._timeout = self._timeout
            _child._service_config = self._service_config
            _child._update_request_handler()
            self._attention = _child
        return self._attention

    @property
    def with_raw_response(self) -> "AsyncRawOutboundCampaignsClient":  # type: ignore[override]
        """
        Returns an async raw-response client whose methods mirror this resource but return
        ``HttpResponse[T]`` (parsed body plus the raw status code and headers).
        """
        return AsyncRawOutboundCampaignsClient(self)

    def list(  # type: ignore[override]
        self,
        *,
        page_size: Union[int, None] = SENTINEL,
        status: Union[List[CampaignStatus], None] = SENTINEL,
        agent_id: Union[str, None] = SENTINEL,
        channel: Union[OutboundChannel, None] = SENTINEL,
        mode: Union[Mode, None] = SENTINEL,
        search: Union[str, None] = SENTINEL,
        cursor: Union[str, None] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> Awaitable[CampaignPageResponse]:
        """
        List the workspace's outbound campaigns, newest first.

        Parameters
        ----------
        page_size : typing.Optional[int]
            How many items to return at most.

        status : typing.Optional[typing.Sequence[CampaignStatus]]
            Only campaigns in one of these statuses.

        agent_id : typing.Optional[str]
            Only campaigns run by this agent.

        channel : typing.Optional[OutboundChannel]
            Only campaigns on this channel.

        mode : typing.Optional[Mode]
            Only voice or only message campaigns.

        search : typing.Optional[str]
            Only campaigns whose name contains this text, or whose ID is exactly this text.

        cursor : typing.Optional[str]
            Used for fetching next page. Cursor is returned in the response.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CampaignPageResponse
            Successful Response

        Examples
        --------
        import asyncio

        from elevenlabs import AsyncElevenLabs
        from elevenlabs.environment import ElevenLabsEnvironment
        from elevenlabs.types import OutboundChannel, Mode

        client = AsyncElevenLabs(
            environment=ElevenLabsEnvironment.PRODUCTION,
        )


        async def main() -> None:
            await client.agents.outbound_campaigns.list(
                page_size=100,
                status=[
                    "draft"
                ],
                agent_id="agent_id",
                channel="phone",
                mode="voice",
                search="search",
                cursor="cursor",
            )


        asyncio.run(main())
        """
        return to_async(super().list)(
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "page_size": page_size,
                        "status": status,
                        "agent_id": agent_id,
                        "channel": channel,
                        "mode": mode,
                        "search": search,
                        "cursor": cursor,
                    }.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )

    def pause_all(  # type: ignore[override]
        self, *, request_options: Optional[RequestOptions] = None
    ) -> Awaitable[PauseAllCampaignsResponse]:
        """
        Pause every running outbound campaign in the workspace. Paused campaigns place no new calls until resumed.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PauseAllCampaignsResponse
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
            await client.agents.outbound_campaigns.pause_all()


        asyncio.run(main())
        """
        return to_async(super().pause_all)(request_options=request_options)

    def stop_all(  # type: ignore[override]
        self, *, request_options: Optional[RequestOptions] = None
    ) -> Awaitable[StopAllCampaignsResponse]:
        """
        Stop every outbound campaign in the workspace that hasn't finished. Returns `202` while calls already placed are still finishing.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        StopAllCampaignsResponse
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
            await client.agents.outbound_campaigns.stop_all()


        asyncio.run(main())
        """
        return to_async(super().stop_all)(request_options=request_options)

    def create(  # type: ignore[override]
        self,
        *,
        call_name: str,
        agent_id: str,
        recipients: List[SubmitCampaignRecipient],
        channel_config: SubmitCampaignRequestChannelConfig,
        scheduled_time_unix: Union[int, None] = SENTINEL,
        timezone: Union[str, None] = SENTINEL,
        branch_id: Union[str, None] = SENTINEL,
        environment: Union[str, None] = SENTINEL,
        target_concurrency_limit: Union[int, None] = SENTINEL,
        idempotency_key: Union[str, None] = SENTINEL,
        policy: Optional[PolicyConfigInput] = SENTINEL,
        variant: Optional[CampaignVariant] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> Awaitable[SubmitCampaignResponse]:
        """
        Create an outbound campaign that calls or messages each recipient with the agent, within the policy's calling windows, retrying and following up as it allows. Returns `201` for a new campaign. A repeated request, matched by `idempotency_key` or else by its body, returns the existing campaign with `created` false.

        Parameters
        ----------
        call_name : str
            The campaign's name.

        agent_id : str
            The agent that places the calls.

        recipients : typing.Sequence[SubmitCampaignRecipient]
            Who to call. Each recipient becomes a lead of the campaign.

        channel_config : SubmitCampaignRequestChannelConfig

        scheduled_time_unix : typing.Optional[int]
            When to start calling; omit to start now. Calls still wait for the next calling window.

        timezone : typing.Optional[str]
            IANA timezone to read the calling windows in, overriding the policy's.

        branch_id : typing.Optional[str]
            The agent branch to call with.

        environment : typing.Optional[str]
            The environment to resolve the agent's environment variables in.

        target_concurrency_limit : typing.Optional[int]
            The most calls to place at once.

        idempotency_key : typing.Optional[str]
            Makes the request safe to retry: a repeat with the same key returns the campaign it created.

        policy : typing.Optional[PolicyConfigInput]
            Policy to snapshot onto the campaign. When set, it wins over the workspace default and any per-agent override; when omitted, the workspace configuration must exist and supplies the policy.

        variant : typing.Optional[CampaignVariant]
            `simple` runs one attempt per recipient with always-on calling windows and nothing collected, and cannot be combined with `policy`. `advanced` uses `policy` or the workspace configuration, and is the default for voice campaigns.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SubmitCampaignResponse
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
            await client.agents.outbound_campaigns.create(
                call_name="call_name",
                agent_id="agent_id",
                recipients=[
                    {}
                ],
                policy={
                    "timezone": "UTC"
                },
                channel_config={
                    "agent_phone_number_id": "agent_phone_number_id"
                },
            )


        asyncio.run(main())
        """
        return to_async(super().create)(
            call_name=call_name,
            agent_id=agent_id,
            recipients=recipients,
            channel_config=channel_config,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "scheduled_time_unix": scheduled_time_unix,
                        "timezone": timezone,
                        "branch_id": branch_id,
                        "environment": environment,
                        "target_concurrency_limit": target_concurrency_limit,
                        "idempotency_key": idempotency_key,
                        "policy": policy,
                        "variant": variant,
                    }.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )

    def get(  # type: ignore[override]
        self, campaign_id: str, *, request_options: Optional[RequestOptions] = None
    ) -> Awaitable[CampaignResponse]:
        """
        Get an outbound campaign and its lead counts.

        Parameters
        ----------
        campaign_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CampaignResponse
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
            await client.agents.outbound_campaigns.get(
                campaign_id="campaign_id",
            )


        asyncio.run(main())
        """
        return to_async(super().get)(campaign_id, request_options=request_options)

    def get_progress(  # type: ignore[override]
        self, campaign_id: str, *, request_options: Optional[RequestOptions] = None
    ) -> Awaitable[CampaignProgressResponse]:
        """
        Get where an outbound campaign's leads and calls stand, and when its next call is due.

        Parameters
        ----------
        campaign_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CampaignProgressResponse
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
            await client.agents.outbound_campaigns.get_progress(
                campaign_id="campaign_id",
            )


        asyncio.run(main())
        """
        return to_async(super().get_progress)(
            campaign_id, request_options=request_options
        )

    def get_follow_up_requests(  # type: ignore[override]
        self, campaign_id: str, *, request_options: Optional[RequestOptions] = None
    ) -> Awaitable[CampaignFollowUpRequestsResponse]:
        """
        Count the callbacks and redirects contacts asked for during an outbound campaign's calls.

        Parameters
        ----------
        campaign_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CampaignFollowUpRequestsResponse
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
            await client.agents.outbound_campaigns.get_follow_up_requests(
                campaign_id="campaign_id",
            )


        asyncio.run(main())
        """
        return to_async(super().get_follow_up_requests)(
            campaign_id, request_options=request_options
        )

    def pause(  # type: ignore[override]
        self, campaign_id: str, *, request_options: Optional[RequestOptions] = None
    ) -> Awaitable[CampaignResponse]:
        """
        Pause an outbound campaign. It places no new calls until resumed; calls already placed carry on.

        Parameters
        ----------
        campaign_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CampaignResponse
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
            await client.agents.outbound_campaigns.pause(
                campaign_id="campaign_id",
            )


        asyncio.run(main())
        """
        return to_async(super().pause)(campaign_id, request_options=request_options)

    def resume(  # type: ignore[override]
        self, campaign_id: str, *, request_options: Optional[RequestOptions] = None
    ) -> Awaitable[CampaignResponse]:
        """
        Resume a paused outbound campaign, including calls an attention item held back.

        Parameters
        ----------
        campaign_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CampaignResponse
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
            await client.agents.outbound_campaigns.resume(
                campaign_id="campaign_id",
            )


        asyncio.run(main())
        """
        return to_async(super().resume)(campaign_id, request_options=request_options)

    def stop(  # type: ignore[override]
        self, campaign_id: str, *, request_options: Optional[RequestOptions] = None
    ) -> Awaitable[CampaignResponse]:
        """
        Stop an outbound campaign for good: queued calls are cancelled and no lead is called again. Returns `202` with the campaign `stopping` while calls already placed are still finishing.

        Parameters
        ----------
        campaign_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CampaignResponse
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
            await client.agents.outbound_campaigns.stop(
                campaign_id="campaign_id",
            )


        asyncio.run(main())
        """
        return to_async(super().stop)(campaign_id, request_options=request_options)


class AsyncRawOutboundCampaignsClient:
    """
    Async raw-response client for AsyncOutboundCampaignsClient.
    """

    def __init__(self, client: AsyncOutboundCampaignsClient):
        self._client = client
        self._client_wrapper = client._client_wrapper

    async def list(
        self,
        *,
        page_size: Union[int, None] = SENTINEL,
        status: Union[List[CampaignStatus], None] = SENTINEL,
        agent_id: Union[str, None] = SENTINEL,
        channel: Union[OutboundChannel, None] = SENTINEL,
        mode: Union[Mode, None] = SENTINEL,
        search: Union[str, None] = SENTINEL,
        cursor: Union[str, None] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[CampaignPageResponse]:
        data = await AsyncOutboundCampaignsClient.list(
            self._client,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "page_size": page_size,
                        "status": status,
                        "agent_id": agent_id,
                        "channel": channel,
                        "mode": mode,
                        "search": search,
                        "cursor": cursor,
                    }.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)

    async def pause_all(
        self, *, request_options: Optional[RequestOptions] = None
    ) -> HttpResponse[PauseAllCampaignsResponse]:
        data = await AsyncOutboundCampaignsClient.pause_all(
            self._client, request_options=request_options
        )
        return HttpResponse(data=data, response=self._client._last_response)

    async def stop_all(
        self, *, request_options: Optional[RequestOptions] = None
    ) -> HttpResponse[StopAllCampaignsResponse]:
        data = await AsyncOutboundCampaignsClient.stop_all(
            self._client, request_options=request_options
        )
        return HttpResponse(data=data, response=self._client._last_response)

    async def create(
        self,
        *,
        call_name: str,
        agent_id: str,
        recipients: List[SubmitCampaignRecipient],
        channel_config: SubmitCampaignRequestChannelConfig,
        scheduled_time_unix: Union[int, None] = SENTINEL,
        timezone: Union[str, None] = SENTINEL,
        branch_id: Union[str, None] = SENTINEL,
        environment: Union[str, None] = SENTINEL,
        target_concurrency_limit: Union[int, None] = SENTINEL,
        idempotency_key: Union[str, None] = SENTINEL,
        policy: Optional[PolicyConfigInput] = SENTINEL,
        variant: Optional[CampaignVariant] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[SubmitCampaignResponse]:
        data = await AsyncOutboundCampaignsClient.create(
            self._client,
            call_name=call_name,
            agent_id=agent_id,
            recipients=recipients,
            channel_config=channel_config,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "scheduled_time_unix": scheduled_time_unix,
                        "timezone": timezone,
                        "branch_id": branch_id,
                        "environment": environment,
                        "target_concurrency_limit": target_concurrency_limit,
                        "idempotency_key": idempotency_key,
                        "policy": policy,
                        "variant": variant,
                    }.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)

    async def get(
        self, campaign_id: str, *, request_options: Optional[RequestOptions] = None
    ) -> HttpResponse[CampaignResponse]:
        data = await AsyncOutboundCampaignsClient.get(
            self._client, campaign_id, request_options=request_options
        )
        return HttpResponse(data=data, response=self._client._last_response)

    async def get_progress(
        self, campaign_id: str, *, request_options: Optional[RequestOptions] = None
    ) -> HttpResponse[CampaignProgressResponse]:
        data = await AsyncOutboundCampaignsClient.get_progress(
            self._client, campaign_id, request_options=request_options
        )
        return HttpResponse(data=data, response=self._client._last_response)

    async def get_follow_up_requests(
        self, campaign_id: str, *, request_options: Optional[RequestOptions] = None
    ) -> HttpResponse[CampaignFollowUpRequestsResponse]:
        data = await AsyncOutboundCampaignsClient.get_follow_up_requests(
            self._client, campaign_id, request_options=request_options
        )
        return HttpResponse(data=data, response=self._client._last_response)

    async def pause(
        self, campaign_id: str, *, request_options: Optional[RequestOptions] = None
    ) -> HttpResponse[CampaignResponse]:
        data = await AsyncOutboundCampaignsClient.pause(
            self._client, campaign_id, request_options=request_options
        )
        return HttpResponse(data=data, response=self._client._last_response)

    async def resume(
        self, campaign_id: str, *, request_options: Optional[RequestOptions] = None
    ) -> HttpResponse[CampaignResponse]:
        data = await AsyncOutboundCampaignsClient.resume(
            self._client, campaign_id, request_options=request_options
        )
        return HttpResponse(data=data, response=self._client._last_response)

    async def stop(
        self, campaign_id: str, *, request_options: Optional[RequestOptions] = None
    ) -> HttpResponse[CampaignResponse]:
        data = await AsyncOutboundCampaignsClient.stop(
            self._client, campaign_id, request_options=request_options
        )
        return HttpResponse(data=data, response=self._client._last_response)
