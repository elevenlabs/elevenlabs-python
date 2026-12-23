import websockets.sync.client as websockets_sync_client
import platform as _platform
from typing import Any, Optional, cast as _typing_cast, Dict, Iterator, List, Union
from contextlib import contextmanager
from ..services.v_1_convai_conversation_channel import V1ConvaiConversationSocketClient
from ..services.utils.validator import Validator
from ..services.utils.base_service import BaseService
from ..types.utils.sentinel import SENTINEL
from ..types.utils.cast_models import cast_models
from ..types.utils.base_model import construct_lenient
from ..types.utils.base_model import build_request_model
from ..types import (
    AdhocAgentConfigOverrideForTestRequestModel,
    AgentPlatformSettingsRequestModel,
    AgentSortBy,
    AgentWorkflowRequestModel,
    BodyCreateAgentV1ConvaiAgentsCreatePost,
    BodyDuplicateAgentV1ConvaiAgentsAgentIdDuplicatePost,
    ConversationalConfig,
    CreateAgentResponseModel,
    GetAgentResponseModel,
    GetAgentsPageResponseModel,
    GetTestSuiteInvocationResponseModel,
    HttpValidationError,
    ProcedureVersionRef,
    RagDocumentIndexesResponseModel,
    RagDocumentIndexResponseModel,
    RagIndexOverviewResponseModel,
    RunAgentTestsRequestModel,
    SingleTestRunRequestModel,
    SortDirection,
    UpdateAgentRequest,
)
from ..net.transport.websocket_compat import (
    InvalidWebSocketStatus,
    InvalidWebSocketUri,
    get_status_code,
    has_handshake_header,
    merge_handshake_headers,
    redact_url,
    websocket_url,
)
from ..net.transport.serializer import Serializer
from ..net.transport.http_response import HttpResponse
from ..net.transport.api_error import ApiError
from ..net.sdk_config import should_validate_response
from ..net.sdk_config import SdkConfig
from ..net.environment.environment import ElevenLabsEnvironment
from ..core.request_options import RequestOptions
from ..services.async_.utils.to_async import to_async
from typing import Awaitable, AsyncIterator
from contextlib import asynccontextmanager
from ..net.transport.websocket_compat import async_websocket_connect, websocket_url
from ..services.v_1_convai_conversation_channel import (
    AsyncV1ConvaiConversationSocketClient,
)
from typing import Union
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from .conversations.client import (
        ConversationsClient as _ConversationsClient,
        AsyncConversationsClient as _AsyncConversationsClient,
    )
    from .settings.client import (
        SettingsClient as _SettingsClient,
        AsyncSettingsClient as _AsyncSettingsClient,
    )
    from .dashboard.client import (
        DashboardClient as _DashboardClient,
        AsyncDashboardClient as _AsyncDashboardClient,
    )
    from .scoped.client import (
        ScopedClient as _ScopedClient,
        AsyncScopedClient as _AsyncScopedClient,
    )
    from .twilio.client import (
        TwilioClient as _TwilioClient,
        AsyncTwilioClient as _AsyncTwilioClient,
    )
    from .exotel.client import (
        ExotelClient as _ExotelClient,
        AsyncExotelClient as _AsyncExotelClient,
    )
    from .whatsapp.client import (
        WhatsappClient as _WhatsappClient,
        AsyncWhatsappClient as _AsyncWhatsappClient,
    )
    from .summaries.client import (
        SummariesClient as _SummariesClient,
        AsyncSummariesClient as _AsyncSummariesClient,
    )
    from .knowledge_base.client import (
        KnowledgeBaseClient as _KnowledgeBaseClient,
        AsyncKnowledgeBaseClient as _AsyncKnowledgeBaseClient,
    )
    from .subagents.client import (
        SubagentsClient as _SubagentsClient,
        AsyncSubagentsClient as _AsyncSubagentsClient,
    )
    from .widget.client import (
        WidgetClient as _WidgetClient,
        AsyncWidgetClient as _AsyncWidgetClient,
    )
    from .link.client import (
        LinkClient as _LinkClient,
        AsyncLinkClient as _AsyncLinkClient,
    )
    from .hold_audio.client import (
        HoldAudioClient as _HoldAudioClient,
        AsyncHoldAudioClient as _AsyncHoldAudioClient,
    )
    from .llm_usage.client import (
        LlmUsageClient as _LlmUsageClient,
        AsyncLlmUsageClient as _AsyncLlmUsageClient,
    )
    from .tests.client import (
        TestsClient as _TestsClient,
        AsyncTestsClient as _AsyncTestsClient,
    )
    from .users.client import (
        UsersClient as _UsersClient,
        AsyncUsersClient as _AsyncUsersClient,
    )
    from .issues.client import (
        IssuesClient as _IssuesClient,
        AsyncIssuesClient as _AsyncIssuesClient,
    )
    from .triage_tickets.client import (
        TriageTicketsClient as _TriageTicketsClient,
        AsyncTriageTicketsClient as _AsyncTriageTicketsClient,
    )
    from .phone_numbers.client import (
        PhoneNumbersClient as _PhoneNumbersClient,
        AsyncPhoneNumbersClient as _AsyncPhoneNumbersClient,
    )
    from .llm.client import LlmClient as _LlmClient, AsyncLlmClient as _AsyncLlmClient
    from .analytics.client import (
        AnalyticsClient as _AnalyticsClient,
        AsyncAnalyticsClient as _AsyncAnalyticsClient,
    )
    from .tools.client import (
        ToolsClient as _ToolsClient,
        AsyncToolsClient as _AsyncToolsClient,
    )
    from .mcp_servers.client import (
        McpServersClient as _McpServersClient,
        AsyncMcpServersClient as _AsyncMcpServersClient,
    )
    from .analysis_items.client import (
        AnalysisItemsClient as _AnalysisItemsClient,
        AsyncAnalysisItemsClient as _AsyncAnalysisItemsClient,
    )
    from .secrets.client import (
        SecretsClient as _SecretsClient,
        AsyncSecretsClient as _AsyncSecretsClient,
    )
    from .batch_calls.client import (
        BatchCallsClient as _BatchCallsClient,
        AsyncBatchCallsClient as _AsyncBatchCallsClient,
    )
    from .sip_trunk.client import (
        SipTrunkClient as _SipTrunkClient,
        AsyncSipTrunkClient as _AsyncSipTrunkClient,
    )
    from .whatsapp_accounts.client import (
        WhatsappAccountsClient as _WhatsappAccountsClient,
        AsyncWhatsappAccountsClient as _AsyncWhatsappAccountsClient,
    )
    from .branches.client import (
        BranchesClient as _BranchesClient,
        AsyncBranchesClient as _AsyncBranchesClient,
    )
    from .versions.client import (
        VersionsClient as _VersionsClient,
        AsyncVersionsClient as _AsyncVersionsClient,
    )
    from .deployments.client import (
        DeploymentsClient as _DeploymentsClient,
        AsyncDeploymentsClient as _AsyncDeploymentsClient,
    )
    from .drafts.client import (
        DraftsClient as _DraftsClient,
        AsyncDraftsClient as _AsyncDraftsClient,
    )
    from .procedures.client import (
        ProceduresClient as _ProceduresClient,
        AsyncProceduresClient as _AsyncProceduresClient,
    )
    from .merge_proposals.client import (
        MergeProposalsClient as _MergeProposalsClient,
        AsyncMergeProposalsClient as _AsyncMergeProposalsClient,
    )
    from .outbound_campaigns.client import (
        OutboundCampaignsClient as _OutboundCampaignsClient,
        AsyncOutboundCampaignsClient as _AsyncOutboundCampaignsClient,
    )
    from .user_memory.client import (
        UserMemoryClient as _UserMemoryClient,
        AsyncUserMemoryClient as _AsyncUserMemoryClient,
    )
    from .agents_users.client import (
        AgentsUsersClient as _AgentsUsersClient,
        AsyncAgentsUsersClient as _AsyncAgentsUsersClient,
    )
    from .realtime.client import (
        RealtimeClient as _RealtimeClient,
        AsyncRealtimeClient as _AsyncRealtimeClient,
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
        self._conversations: Any = None
        self._settings: Any = None
        self._dashboard: Any = None
        self._scoped: Any = None
        self._twilio: Any = None
        self._exotel: Any = None
        self._whatsapp: Any = None
        self._summaries: Any = None
        self._knowledge_base: Any = None
        self._subagents: Any = None
        self._widget: Any = None
        self._link: Any = None
        self._hold_audio: Any = None
        self._llm_usage: Any = None
        self._tests: Any = None
        self._users: Any = None
        self._issues: Any = None
        self._triage_tickets: Any = None
        self._phone_numbers: Any = None
        self._llm: Any = None
        self._analytics: Any = None
        self._tools: Any = None
        self._mcp_servers: Any = None
        self._analysis_items: Any = None
        self._secrets: Any = None
        self._batch_calls: Any = None
        self._sip_trunk: Any = None
        self._whatsapp_accounts: Any = None
        self._branches: Any = None
        self._versions: Any = None
        self._deployments: Any = None
        self._drafts: Any = None
        self._procedures: Any = None
        self._merge_proposals: Any = None
        self._outbound_campaigns: Any = None
        self._user_memory: Any = None
        self._agents_users: Any = None
        self._realtime: Any = None
        self._create_config: SdkConfig = {}
        self._get_config: SdkConfig = {}
        self._update_config: SdkConfig = {}
        self._delete_config: SdkConfig = {}
        self._list_config: SdkConfig = {}
        self._duplicate_config: SdkConfig = {}
        self._run_tests_config: SdkConfig = {}
        self._rag_index_overview_config: SdkConfig = {}
        self._get_document_rag_indexes_config: SdkConfig = {}
        self._delete_document_rag_index_config: SdkConfig = {}

    @property
    def conversations(self) -> "_ConversationsClient":
        """Lazily construct and return the conversations sub-resource client."""
        if self._conversations is None:
            from .conversations.client import ConversationsClient

            _child = ConversationsClient(base_url=self.base_url)
            _child._default_headers = self._default_headers.copy()
            _child._global_headers = self._global_headers
            _child._timeout = self._timeout
            _child._service_config = self._service_config
            _child._update_request_handler()
            self._conversations = _child
        return self._conversations

    @property
    def settings(self) -> "_SettingsClient":
        """Lazily construct and return the settings sub-resource client."""
        if self._settings is None:
            from .settings.client import SettingsClient

            _child = SettingsClient(base_url=self.base_url)
            _child._default_headers = self._default_headers.copy()
            _child._global_headers = self._global_headers
            _child._timeout = self._timeout
            _child._service_config = self._service_config
            _child._update_request_handler()
            self._settings = _child
        return self._settings

    @property
    def dashboard(self) -> "_DashboardClient":
        """Lazily construct and return the dashboard sub-resource client."""
        if self._dashboard is None:
            from .dashboard.client import DashboardClient

            _child = DashboardClient(base_url=self.base_url)
            _child._default_headers = self._default_headers.copy()
            _child._global_headers = self._global_headers
            _child._timeout = self._timeout
            _child._service_config = self._service_config
            _child._update_request_handler()
            self._dashboard = _child
        return self._dashboard

    @property
    def scoped(self) -> "_ScopedClient":
        """Lazily construct and return the scoped sub-resource client."""
        if self._scoped is None:
            from .scoped.client import ScopedClient

            _child = ScopedClient(base_url=self.base_url)
            _child._default_headers = self._default_headers.copy()
            _child._global_headers = self._global_headers
            _child._timeout = self._timeout
            _child._service_config = self._service_config
            _child._update_request_handler()
            self._scoped = _child
        return self._scoped

    @property
    def twilio(self) -> "_TwilioClient":
        """Lazily construct and return the twilio sub-resource client."""
        if self._twilio is None:
            from .twilio.client import TwilioClient

            _child = TwilioClient(base_url=self.base_url)
            _child._default_headers = self._default_headers.copy()
            _child._global_headers = self._global_headers
            _child._timeout = self._timeout
            _child._service_config = self._service_config
            _child._update_request_handler()
            self._twilio = _child
        return self._twilio

    @property
    def exotel(self) -> "_ExotelClient":
        """Lazily construct and return the exotel sub-resource client."""
        if self._exotel is None:
            from .exotel.client import ExotelClient

            _child = ExotelClient(base_url=self.base_url)
            _child._default_headers = self._default_headers.copy()
            _child._global_headers = self._global_headers
            _child._timeout = self._timeout
            _child._service_config = self._service_config
            _child._update_request_handler()
            self._exotel = _child
        return self._exotel

    @property
    def whatsapp(self) -> "_WhatsappClient":
        """Lazily construct and return the whatsapp sub-resource client."""
        if self._whatsapp is None:
            from .whatsapp.client import WhatsappClient

            _child = WhatsappClient(base_url=self.base_url)
            _child._default_headers = self._default_headers.copy()
            _child._global_headers = self._global_headers
            _child._timeout = self._timeout
            _child._service_config = self._service_config
            _child._update_request_handler()
            self._whatsapp = _child
        return self._whatsapp

    @property
    def summaries(self) -> "_SummariesClient":
        """Lazily construct and return the summaries sub-resource client."""
        if self._summaries is None:
            from .summaries.client import SummariesClient

            _child = SummariesClient(base_url=self.base_url)
            _child._default_headers = self._default_headers.copy()
            _child._global_headers = self._global_headers
            _child._timeout = self._timeout
            _child._service_config = self._service_config
            _child._update_request_handler()
            self._summaries = _child
        return self._summaries

    @property
    def knowledge_base(self) -> "_KnowledgeBaseClient":
        """Lazily construct and return the knowledge_base sub-resource client."""
        if self._knowledge_base is None:
            from .knowledge_base.client import KnowledgeBaseClient

            _child = KnowledgeBaseClient(base_url=self.base_url)
            _child._default_headers = self._default_headers.copy()
            _child._global_headers = self._global_headers
            _child._timeout = self._timeout
            _child._service_config = self._service_config
            _child._update_request_handler()
            self._knowledge_base = _child
        return self._knowledge_base

    @property
    def subagents(self) -> "_SubagentsClient":
        """Lazily construct and return the subagents sub-resource client."""
        if self._subagents is None:
            from .subagents.client import SubagentsClient

            _child = SubagentsClient(base_url=self.base_url)
            _child._default_headers = self._default_headers.copy()
            _child._global_headers = self._global_headers
            _child._timeout = self._timeout
            _child._service_config = self._service_config
            _child._update_request_handler()
            self._subagents = _child
        return self._subagents

    @property
    def widget(self) -> "_WidgetClient":
        """Lazily construct and return the widget sub-resource client."""
        if self._widget is None:
            from .widget.client import WidgetClient

            _child = WidgetClient(base_url=self.base_url)
            _child._default_headers = self._default_headers.copy()
            _child._global_headers = self._global_headers
            _child._timeout = self._timeout
            _child._service_config = self._service_config
            _child._update_request_handler()
            self._widget = _child
        return self._widget

    @property
    def link(self) -> "_LinkClient":
        """Lazily construct and return the link sub-resource client."""
        if self._link is None:
            from .link.client import LinkClient

            _child = LinkClient(base_url=self.base_url)
            _child._default_headers = self._default_headers.copy()
            _child._global_headers = self._global_headers
            _child._timeout = self._timeout
            _child._service_config = self._service_config
            _child._update_request_handler()
            self._link = _child
        return self._link

    @property
    def hold_audio(self) -> "_HoldAudioClient":
        """Lazily construct and return the hold_audio sub-resource client."""
        if self._hold_audio is None:
            from .hold_audio.client import HoldAudioClient

            _child = HoldAudioClient(base_url=self.base_url)
            _child._default_headers = self._default_headers.copy()
            _child._global_headers = self._global_headers
            _child._timeout = self._timeout
            _child._service_config = self._service_config
            _child._update_request_handler()
            self._hold_audio = _child
        return self._hold_audio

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
    def tests(self) -> "_TestsClient":
        """Lazily construct and return the tests sub-resource client."""
        if self._tests is None:
            from .tests.client import TestsClient

            _child = TestsClient(base_url=self.base_url)
            _child._default_headers = self._default_headers.copy()
            _child._global_headers = self._global_headers
            _child._timeout = self._timeout
            _child._service_config = self._service_config
            _child._update_request_handler()
            self._tests = _child
        return self._tests

    @property
    def users(self) -> "_UsersClient":
        """Lazily construct and return the users sub-resource client."""
        if self._users is None:
            from .users.client import UsersClient

            _child = UsersClient(base_url=self.base_url)
            _child._default_headers = self._default_headers.copy()
            _child._global_headers = self._global_headers
            _child._timeout = self._timeout
            _child._service_config = self._service_config
            _child._update_request_handler()
            self._users = _child
        return self._users

    @property
    def issues(self) -> "_IssuesClient":
        """Lazily construct and return the issues sub-resource client."""
        if self._issues is None:
            from .issues.client import IssuesClient

            _child = IssuesClient(base_url=self.base_url)
            _child._default_headers = self._default_headers.copy()
            _child._global_headers = self._global_headers
            _child._timeout = self._timeout
            _child._service_config = self._service_config
            _child._update_request_handler()
            self._issues = _child
        return self._issues

    @property
    def triage_tickets(self) -> "_TriageTicketsClient":
        """Lazily construct and return the triage_tickets sub-resource client."""
        if self._triage_tickets is None:
            from .triage_tickets.client import TriageTicketsClient

            _child = TriageTicketsClient(base_url=self.base_url)
            _child._default_headers = self._default_headers.copy()
            _child._global_headers = self._global_headers
            _child._timeout = self._timeout
            _child._service_config = self._service_config
            _child._update_request_handler()
            self._triage_tickets = _child
        return self._triage_tickets

    @property
    def phone_numbers(self) -> "_PhoneNumbersClient":
        """Lazily construct and return the phone_numbers sub-resource client."""
        if self._phone_numbers is None:
            from .phone_numbers.client import PhoneNumbersClient

            _child = PhoneNumbersClient(base_url=self.base_url)
            _child._default_headers = self._default_headers.copy()
            _child._global_headers = self._global_headers
            _child._timeout = self._timeout
            _child._service_config = self._service_config
            _child._update_request_handler()
            self._phone_numbers = _child
        return self._phone_numbers

    @property
    def llm(self) -> "_LlmClient":
        """Lazily construct and return the llm sub-resource client."""
        if self._llm is None:
            from .llm.client import LlmClient

            _child = LlmClient(base_url=self.base_url)
            _child._default_headers = self._default_headers.copy()
            _child._global_headers = self._global_headers
            _child._timeout = self._timeout
            _child._service_config = self._service_config
            _child._update_request_handler()
            self._llm = _child
        return self._llm

    @property
    def analytics(self) -> "_AnalyticsClient":
        """Lazily construct and return the analytics sub-resource client."""
        if self._analytics is None:
            from .analytics.client import AnalyticsClient

            _child = AnalyticsClient(base_url=self.base_url)
            _child._default_headers = self._default_headers.copy()
            _child._global_headers = self._global_headers
            _child._timeout = self._timeout
            _child._service_config = self._service_config
            _child._update_request_handler()
            self._analytics = _child
        return self._analytics

    @property
    def tools(self) -> "_ToolsClient":
        """Lazily construct and return the tools sub-resource client."""
        if self._tools is None:
            from .tools.client import ToolsClient

            _child = ToolsClient(base_url=self.base_url)
            _child._default_headers = self._default_headers.copy()
            _child._global_headers = self._global_headers
            _child._timeout = self._timeout
            _child._service_config = self._service_config
            _child._update_request_handler()
            self._tools = _child
        return self._tools

    @property
    def mcp_servers(self) -> "_McpServersClient":
        """Lazily construct and return the mcp_servers sub-resource client."""
        if self._mcp_servers is None:
            from .mcp_servers.client import McpServersClient

            _child = McpServersClient(base_url=self.base_url)
            _child._default_headers = self._default_headers.copy()
            _child._global_headers = self._global_headers
            _child._timeout = self._timeout
            _child._service_config = self._service_config
            _child._update_request_handler()
            self._mcp_servers = _child
        return self._mcp_servers

    @property
    def analysis_items(self) -> "_AnalysisItemsClient":
        """Lazily construct and return the analysis_items sub-resource client."""
        if self._analysis_items is None:
            from .analysis_items.client import AnalysisItemsClient

            _child = AnalysisItemsClient(base_url=self.base_url)
            _child._default_headers = self._default_headers.copy()
            _child._global_headers = self._global_headers
            _child._timeout = self._timeout
            _child._service_config = self._service_config
            _child._update_request_handler()
            self._analysis_items = _child
        return self._analysis_items

    @property
    def secrets(self) -> "_SecretsClient":
        """Lazily construct and return the secrets sub-resource client."""
        if self._secrets is None:
            from .secrets.client import SecretsClient

            _child = SecretsClient(base_url=self.base_url)
            _child._default_headers = self._default_headers.copy()
            _child._global_headers = self._global_headers
            _child._timeout = self._timeout
            _child._service_config = self._service_config
            _child._update_request_handler()
            self._secrets = _child
        return self._secrets

    @property
    def batch_calls(self) -> "_BatchCallsClient":
        """Lazily construct and return the batch_calls sub-resource client."""
        if self._batch_calls is None:
            from .batch_calls.client import BatchCallsClient

            _child = BatchCallsClient(base_url=self.base_url)
            _child._default_headers = self._default_headers.copy()
            _child._global_headers = self._global_headers
            _child._timeout = self._timeout
            _child._service_config = self._service_config
            _child._update_request_handler()
            self._batch_calls = _child
        return self._batch_calls

    @property
    def sip_trunk(self) -> "_SipTrunkClient":
        """Lazily construct and return the sip_trunk sub-resource client."""
        if self._sip_trunk is None:
            from .sip_trunk.client import SipTrunkClient

            _child = SipTrunkClient(base_url=self.base_url)
            _child._default_headers = self._default_headers.copy()
            _child._global_headers = self._global_headers
            _child._timeout = self._timeout
            _child._service_config = self._service_config
            _child._update_request_handler()
            self._sip_trunk = _child
        return self._sip_trunk

    @property
    def whatsapp_accounts(self) -> "_WhatsappAccountsClient":
        """Lazily construct and return the whatsapp_accounts sub-resource client."""
        if self._whatsapp_accounts is None:
            from .whatsapp_accounts.client import WhatsappAccountsClient

            _child = WhatsappAccountsClient(base_url=self.base_url)
            _child._default_headers = self._default_headers.copy()
            _child._global_headers = self._global_headers
            _child._timeout = self._timeout
            _child._service_config = self._service_config
            _child._update_request_handler()
            self._whatsapp_accounts = _child
        return self._whatsapp_accounts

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
    def versions(self) -> "_VersionsClient":
        """Lazily construct and return the versions sub-resource client."""
        if self._versions is None:
            from .versions.client import VersionsClient

            _child = VersionsClient(base_url=self.base_url)
            _child._default_headers = self._default_headers.copy()
            _child._global_headers = self._global_headers
            _child._timeout = self._timeout
            _child._service_config = self._service_config
            _child._update_request_handler()
            self._versions = _child
        return self._versions

    @property
    def deployments(self) -> "_DeploymentsClient":
        """Lazily construct and return the deployments sub-resource client."""
        if self._deployments is None:
            from .deployments.client import DeploymentsClient

            _child = DeploymentsClient(base_url=self.base_url)
            _child._default_headers = self._default_headers.copy()
            _child._global_headers = self._global_headers
            _child._timeout = self._timeout
            _child._service_config = self._service_config
            _child._update_request_handler()
            self._deployments = _child
        return self._deployments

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

    @property
    def procedures(self) -> "_ProceduresClient":
        """Lazily construct and return the procedures sub-resource client."""
        if self._procedures is None:
            from .procedures.client import ProceduresClient

            _child = ProceduresClient(base_url=self.base_url)
            _child._default_headers = self._default_headers.copy()
            _child._global_headers = self._global_headers
            _child._timeout = self._timeout
            _child._service_config = self._service_config
            _child._update_request_handler()
            self._procedures = _child
        return self._procedures

    @property
    def merge_proposals(self) -> "_MergeProposalsClient":
        """Lazily construct and return the merge_proposals sub-resource client."""
        if self._merge_proposals is None:
            from .merge_proposals.client import MergeProposalsClient

            _child = MergeProposalsClient(base_url=self.base_url)
            _child._default_headers = self._default_headers.copy()
            _child._global_headers = self._global_headers
            _child._timeout = self._timeout
            _child._service_config = self._service_config
            _child._update_request_handler()
            self._merge_proposals = _child
        return self._merge_proposals

    @property
    def outbound_campaigns(self) -> "_OutboundCampaignsClient":
        """Lazily construct and return the outbound_campaigns sub-resource client."""
        if self._outbound_campaigns is None:
            from .outbound_campaigns.client import OutboundCampaignsClient

            _child = OutboundCampaignsClient(base_url=self.base_url)
            _child._default_headers = self._default_headers.copy()
            _child._global_headers = self._global_headers
            _child._timeout = self._timeout
            _child._service_config = self._service_config
            _child._update_request_handler()
            self._outbound_campaigns = _child
        return self._outbound_campaigns

    @property
    def user_memory(self) -> "_UserMemoryClient":
        """Lazily construct and return the user_memory sub-resource client."""
        if self._user_memory is None:
            from .user_memory.client import UserMemoryClient

            _child = UserMemoryClient(base_url=self.base_url)
            _child._default_headers = self._default_headers.copy()
            _child._global_headers = self._global_headers
            _child._timeout = self._timeout
            _child._service_config = self._service_config
            _child._update_request_handler()
            self._user_memory = _child
        return self._user_memory

    @property
    def agents_users(self) -> "_AgentsUsersClient":
        """Lazily construct and return the agents_users sub-resource client."""
        if self._agents_users is None:
            from .agents_users.client import AgentsUsersClient

            _child = AgentsUsersClient(base_url=self.base_url)
            _child._default_headers = self._default_headers.copy()
            _child._global_headers = self._global_headers
            _child._timeout = self._timeout
            _child._service_config = self._service_config
            _child._update_request_handler()
            self._agents_users = _child
        return self._agents_users

    @property
    def realtime(self) -> "_RealtimeClient":
        """Lazily construct and return the realtime sub-resource client."""
        if self._realtime is None:
            from .realtime.client import RealtimeClient

            _child = RealtimeClient(base_url=self.base_url)
            _child._default_headers = self._default_headers.copy()
            _child._global_headers = self._global_headers
            _child._timeout = self._timeout
            _child._service_config = self._service_config
            _child._update_request_handler()
            self._realtime = _child
        return self._realtime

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
        if self._conversations is not None:
            self._conversations.set_base_url(base_url)
        if self._settings is not None:
            self._settings.set_base_url(base_url)
        if self._dashboard is not None:
            self._dashboard.set_base_url(base_url)
        if self._scoped is not None:
            self._scoped.set_base_url(base_url)
        if self._twilio is not None:
            self._twilio.set_base_url(base_url)
        if self._exotel is not None:
            self._exotel.set_base_url(base_url)
        if self._whatsapp is not None:
            self._whatsapp.set_base_url(base_url)
        if self._summaries is not None:
            self._summaries.set_base_url(base_url)
        if self._knowledge_base is not None:
            self._knowledge_base.set_base_url(base_url)
        if self._subagents is not None:
            self._subagents.set_base_url(base_url)
        if self._widget is not None:
            self._widget.set_base_url(base_url)
        if self._link is not None:
            self._link.set_base_url(base_url)
        if self._hold_audio is not None:
            self._hold_audio.set_base_url(base_url)
        if self._llm_usage is not None:
            self._llm_usage.set_base_url(base_url)
        if self._tests is not None:
            self._tests.set_base_url(base_url)
        if self._users is not None:
            self._users.set_base_url(base_url)
        if self._issues is not None:
            self._issues.set_base_url(base_url)
        if self._triage_tickets is not None:
            self._triage_tickets.set_base_url(base_url)
        if self._phone_numbers is not None:
            self._phone_numbers.set_base_url(base_url)
        if self._llm is not None:
            self._llm.set_base_url(base_url)
        if self._analytics is not None:
            self._analytics.set_base_url(base_url)
        if self._tools is not None:
            self._tools.set_base_url(base_url)
        if self._mcp_servers is not None:
            self._mcp_servers.set_base_url(base_url)
        if self._analysis_items is not None:
            self._analysis_items.set_base_url(base_url)
        if self._secrets is not None:
            self._secrets.set_base_url(base_url)
        if self._batch_calls is not None:
            self._batch_calls.set_base_url(base_url)
        if self._sip_trunk is not None:
            self._sip_trunk.set_base_url(base_url)
        if self._whatsapp_accounts is not None:
            self._whatsapp_accounts.set_base_url(base_url)
        if self._branches is not None:
            self._branches.set_base_url(base_url)
        if self._versions is not None:
            self._versions.set_base_url(base_url)
        if self._deployments is not None:
            self._deployments.set_base_url(base_url)
        if self._drafts is not None:
            self._drafts.set_base_url(base_url)
        if self._procedures is not None:
            self._procedures.set_base_url(base_url)
        if self._merge_proposals is not None:
            self._merge_proposals.set_base_url(base_url)
        if self._outbound_campaigns is not None:
            self._outbound_campaigns.set_base_url(base_url)
        if self._user_memory is not None:
            self._user_memory.set_base_url(base_url)
        if self._agents_users is not None:
            self._agents_users.set_base_url(base_url)
        if self._realtime is not None:
            self._realtime.set_base_url(base_url)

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
        if self._conversations is not None:
            self._conversations.set_config(config)
        if self._settings is not None:
            self._settings.set_config(config)
        if self._dashboard is not None:
            self._dashboard.set_config(config)
        if self._scoped is not None:
            self._scoped.set_config(config)
        if self._twilio is not None:
            self._twilio.set_config(config)
        if self._exotel is not None:
            self._exotel.set_config(config)
        if self._whatsapp is not None:
            self._whatsapp.set_config(config)
        if self._summaries is not None:
            self._summaries.set_config(config)
        if self._knowledge_base is not None:
            self._knowledge_base.set_config(config)
        if self._subagents is not None:
            self._subagents.set_config(config)
        if self._widget is not None:
            self._widget.set_config(config)
        if self._link is not None:
            self._link.set_config(config)
        if self._hold_audio is not None:
            self._hold_audio.set_config(config)
        if self._llm_usage is not None:
            self._llm_usage.set_config(config)
        if self._tests is not None:
            self._tests.set_config(config)
        if self._users is not None:
            self._users.set_config(config)
        if self._issues is not None:
            self._issues.set_config(config)
        if self._triage_tickets is not None:
            self._triage_tickets.set_config(config)
        if self._phone_numbers is not None:
            self._phone_numbers.set_config(config)
        if self._llm is not None:
            self._llm.set_config(config)
        if self._analytics is not None:
            self._analytics.set_config(config)
        if self._tools is not None:
            self._tools.set_config(config)
        if self._mcp_servers is not None:
            self._mcp_servers.set_config(config)
        if self._analysis_items is not None:
            self._analysis_items.set_config(config)
        if self._secrets is not None:
            self._secrets.set_config(config)
        if self._batch_calls is not None:
            self._batch_calls.set_config(config)
        if self._sip_trunk is not None:
            self._sip_trunk.set_config(config)
        if self._whatsapp_accounts is not None:
            self._whatsapp_accounts.set_config(config)
        if self._branches is not None:
            self._branches.set_config(config)
        if self._versions is not None:
            self._versions.set_config(config)
        if self._deployments is not None:
            self._deployments.set_config(config)
        if self._drafts is not None:
            self._drafts.set_config(config)
        if self._procedures is not None:
            self._procedures.set_config(config)
        if self._merge_proposals is not None:
            self._merge_proposals.set_config(config)
        if self._outbound_campaigns is not None:
            self._outbound_campaigns.set_config(config)
        if self._user_memory is not None:
            self._user_memory.set_config(config)
        if self._agents_users is not None:
            self._agents_users.set_config(config)
        if self._realtime is not None:
            self._realtime.set_config(config)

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
        if self._conversations is not None:
            self._conversations.set_timeout(timeout)
        if self._settings is not None:
            self._settings.set_timeout(timeout)
        if self._dashboard is not None:
            self._dashboard.set_timeout(timeout)
        if self._scoped is not None:
            self._scoped.set_timeout(timeout)
        if self._twilio is not None:
            self._twilio.set_timeout(timeout)
        if self._exotel is not None:
            self._exotel.set_timeout(timeout)
        if self._whatsapp is not None:
            self._whatsapp.set_timeout(timeout)
        if self._summaries is not None:
            self._summaries.set_timeout(timeout)
        if self._knowledge_base is not None:
            self._knowledge_base.set_timeout(timeout)
        if self._subagents is not None:
            self._subagents.set_timeout(timeout)
        if self._widget is not None:
            self._widget.set_timeout(timeout)
        if self._link is not None:
            self._link.set_timeout(timeout)
        if self._hold_audio is not None:
            self._hold_audio.set_timeout(timeout)
        if self._llm_usage is not None:
            self._llm_usage.set_timeout(timeout)
        if self._tests is not None:
            self._tests.set_timeout(timeout)
        if self._users is not None:
            self._users.set_timeout(timeout)
        if self._issues is not None:
            self._issues.set_timeout(timeout)
        if self._triage_tickets is not None:
            self._triage_tickets.set_timeout(timeout)
        if self._phone_numbers is not None:
            self._phone_numbers.set_timeout(timeout)
        if self._llm is not None:
            self._llm.set_timeout(timeout)
        if self._analytics is not None:
            self._analytics.set_timeout(timeout)
        if self._tools is not None:
            self._tools.set_timeout(timeout)
        if self._mcp_servers is not None:
            self._mcp_servers.set_timeout(timeout)
        if self._analysis_items is not None:
            self._analysis_items.set_timeout(timeout)
        if self._secrets is not None:
            self._secrets.set_timeout(timeout)
        if self._batch_calls is not None:
            self._batch_calls.set_timeout(timeout)
        if self._sip_trunk is not None:
            self._sip_trunk.set_timeout(timeout)
        if self._whatsapp_accounts is not None:
            self._whatsapp_accounts.set_timeout(timeout)
        if self._branches is not None:
            self._branches.set_timeout(timeout)
        if self._versions is not None:
            self._versions.set_timeout(timeout)
        if self._deployments is not None:
            self._deployments.set_timeout(timeout)
        if self._drafts is not None:
            self._drafts.set_timeout(timeout)
        if self._procedures is not None:
            self._procedures.set_timeout(timeout)
        if self._merge_proposals is not None:
            self._merge_proposals.set_timeout(timeout)
        if self._outbound_campaigns is not None:
            self._outbound_campaigns.set_timeout(timeout)
        if self._user_memory is not None:
            self._user_memory.set_timeout(timeout)
        if self._agents_users is not None:
            self._agents_users.set_timeout(timeout)
        if self._realtime is not None:
            self._realtime.set_timeout(timeout)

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

    def set_delete_config(self, config: SdkConfig):
        """
        Sets method-level configuration for delete.

        :param SdkConfig config: Configuration dictionary to override service-level defaults.
        :return: The service instance for method chaining.
        """
        self._delete_config = config
        return self

    def set_list_config(self, config: SdkConfig):
        """
        Sets method-level configuration for list.

        :param SdkConfig config: Configuration dictionary to override service-level defaults.
        :return: The service instance for method chaining.
        """
        self._list_config = config
        return self

    def set_duplicate_config(self, config: SdkConfig):
        """
        Sets method-level configuration for duplicate.

        :param SdkConfig config: Configuration dictionary to override service-level defaults.
        :return: The service instance for method chaining.
        """
        self._duplicate_config = config
        return self

    def set_run_tests_config(self, config: SdkConfig):
        """
        Sets method-level configuration for run_tests.

        :param SdkConfig config: Configuration dictionary to override service-level defaults.
        :return: The service instance for method chaining.
        """
        self._run_tests_config = config
        return self

    def set_rag_index_overview_config(self, config: SdkConfig):
        """
        Sets method-level configuration for rag_index_overview.

        :param SdkConfig config: Configuration dictionary to override service-level defaults.
        :return: The service instance for method chaining.
        """
        self._rag_index_overview_config = config
        return self

    def set_get_document_rag_indexes_config(self, config: SdkConfig):
        """
        Sets method-level configuration for get_document_rag_indexes.

        :param SdkConfig config: Configuration dictionary to override service-level defaults.
        :return: The service instance for method chaining.
        """
        self._get_document_rag_indexes_config = config
        return self

    def set_delete_document_rag_index_config(self, config: SdkConfig):
        """
        Sets method-level configuration for delete_document_rag_index.

        :param SdkConfig config: Configuration dictionary to override service-level defaults.
        :return: The service instance for method chaining.
        """
        self._delete_document_rag_index_config = config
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
    def create(
        self,
        *,
        conversation_config: ConversationalConfig,
        platform_settings: Union[AgentPlatformSettingsRequestModel, None] = SENTINEL,
        workflow: Optional[AgentWorkflowRequestModel] = SENTINEL,
        name: Union[str, None] = SENTINEL,
        tags: Union[List[str], None] = SENTINEL,
        enable_versioning: Union[bool, None] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> CreateAgentResponseModel:
        """
        Create an agent from a config object

        Parameters
        ----------
        conversation_config : ConversationalConfig

        platform_settings : typing.Optional[AgentPlatformSettingsRequestModel]
            Platform settings for the agent are all settings that aren't related to the conversation orchestration and content.

        workflow : typing.Optional[AgentWorkflowRequestModel]

        name : typing.Optional[str]
            A name to make the agent easier to find

        tags : typing.Optional[typing.Sequence[str]]
            Tags to help classify and filter the agent

        enable_versioning : typing.Optional[bool]
            Deprecated: all agents are versioned. This parameter is ignored.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CreateAgentResponseModel
            Successful Response

        Examples
        --------
        from elevenlabs import ElevenLabs
        from elevenlabs.environment import ElevenLabsEnvironment

        client = ElevenLabs(
            environment=ElevenLabsEnvironment.PRODUCTION,
        )
        client.agents.create(
            enable_versioning=True,
            conversation_config={
                "turn": {
                    "soft_timeout_config": {
                        "message": "Hhmmmm...yeah."
                    },
                    "noisy_environment_message": "Sorry, I am hearing other people around you. Could you move to a quiet place?"
                },
                "tts": {
                    "voice_id": "cjVigY5qzO86Huf0OWal"
                },
                "agent": {
                    "language": "en",
                    "prompt": {
                        "rag": {
                            "max_vector_distance": 0.5,
                            "max_documents_length": 50000,
                            "max_retrieved_rag_chunks_count": 5
                        }
                    }
                }
            },
            platform_settings={
                "widget": {
                    "bg_color": "#ffffff",
                    "text_color": "#000000",
                    "btn_color": "#000000",
                    "btn_text_color": "#ffffff",
                    "border_color": "#e1e1e1",
                    "focus_color": "#000000"
                }
            },
        )
        """

        Validator(bool).is_optional().is_nullable().validate(
            enable_versioning, "enable_versioning"
        )

        resolved_config = self._get_resolved_config(
            self._create_config, request_options
        )

        request_body = build_request_model(
            BodyCreateAgentV1ConvaiAgentsCreatePost,
            conversation_config=conversation_config,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "platform_settings": platform_settings,
                        "workflow": workflow,
                        "name": name,
                        "tags": tags,
                    }.items()
                    if v is not SENTINEL
                }
            ),
        )
        Validator(BodyCreateAgentV1ConvaiAgentsCreatePost).validate(
            request_body, "request_body"
        )
        serialized_request = (
            Serializer(
                f"{self._resolve_base_url(resolved_config) or ElevenLabsEnvironment.DEFAULT.url}/v1/convai/agents/create",
                [],
                resolved_config,
            )
            .add_header("xi-api-key", self._global_headers.get("xi-api-key"))
            .add_query("enable_versioning", enable_versioning)
            .serialize()
            .set_method("POST")
            .set_body(request_body)
        )

        response, status, _ = self.send_request(serialized_request)
        return _typing_cast(
            CreateAgentResponseModel,
            (
                None
                if response in (b"", "")
                else (
                    CreateAgentResponseModel.model_validate(response)
                    if should_validate_response(resolved_config)
                    else construct_lenient(CreateAgentResponseModel, response)
                )
            ),
        )

    @cast_models
    def get(
        self,
        agent_id: str,
        *,
        version_id: Union[str, None] = SENTINEL,
        branch_id: Union[str, None] = SENTINEL,
        include_procedure_generated_workflow_elements: Union[bool, None] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> GetAgentResponseModel:
        """
        Retrieve config for an agent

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
        GetAgentResponseModel
            Successful Response

        Examples
        --------
        from elevenlabs import ElevenLabs
        from elevenlabs.environment import ElevenLabsEnvironment

        client = ElevenLabs(
            environment=ElevenLabsEnvironment.PRODUCTION,
        )
        client.agents.get(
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
                f"{self._resolve_base_url(resolved_config) or ElevenLabsEnvironment.DEFAULT.url}/v1/convai/agents/{{agent_id}}",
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
            GetAgentResponseModel,
            (
                None
                if response in (b"", "")
                else (
                    GetAgentResponseModel.model_validate(response)
                    if should_validate_response(resolved_config)
                    else construct_lenient(GetAgentResponseModel, response)
                )
            ),
        )

    @cast_models
    def update(
        self,
        agent_id: str,
        *,
        conversation_config: Optional[ConversationalConfig] = SENTINEL,
        platform_settings: Optional[AgentPlatformSettingsRequestModel] = SENTINEL,
        workflow: Optional[AgentWorkflowRequestModel] = SENTINEL,
        name: Union[str, None] = SENTINEL,
        tags: Union[List[str], None] = SENTINEL,
        version_description: Union[str, None] = SENTINEL,
        procedures: Union[Dict[str, ProcedureVersionRef], None] = SENTINEL,
        enable_versioning_if_not_enabled: Union[bool, None] = SENTINEL,
        branch_id: Union[str, None] = SENTINEL,
        include_procedure_generated_workflow_elements: Union[bool, None] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> GetAgentResponseModel:
        """
        Patches an Agent settings

        Parameters
        ----------
        agent_id : str
            The id of an agent. This is returned on agent creation.

        conversation_config : typing.Optional[ConversationalConfig]

        platform_settings : typing.Optional[AgentPlatformSettingsRequestModel]

        workflow : typing.Optional[AgentWorkflowRequestModel]

        name : typing.Optional[str]
            A name to make the agent easier to find

        tags : typing.Optional[typing.Sequence[str]]
            Tags to help classify and filter the agent

        version_description : typing.Optional[str]
            Description for this version when publishing changes (only applicable for versioned agents)

        procedures : typing.Optional[typing.Dict[str, ProcedureVersionRef]]
            Procedure versions to publish, keyed by procedure_id. When provided, this map replaces the procedures from the current draft or branch tip. When omitted or null, unpublished procedure edits are used if present; otherwise, the branch tip's procedures are retained. Pass an empty object to remove all procedures.

        enable_versioning_if_not_enabled : typing.Optional[bool]
            Deprecated: all agents are versioned. This parameter is ignored.

        branch_id : typing.Optional[str]
            The ID of the branch to use

        include_procedure_generated_workflow_elements : typing.Optional[bool]
            Whether to include the workflow nodes and edges generated from structured procedures. When false, the workflow contains only authored elements.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetAgentResponseModel
            Successful Response

        Examples
        --------
        from elevenlabs import ElevenLabs
        from elevenlabs.environment import ElevenLabsEnvironment

        client = ElevenLabs(
            environment=ElevenLabsEnvironment.PRODUCTION,
        )
        client.agents.update(
            agent_id="agent_3701k3ttaq12ewp8b7qv5rfyszkz",
            enable_versioning_if_not_enabled=True,
            branch_id="branch_id",
            include_procedure_generated_workflow_elements=True,
            conversation_config={
                "turn": {
                    "soft_timeout_config": {
                        "message": "Hhmmmm...yeah."
                    },
                    "noisy_environment_message": "Sorry, I am hearing other people around you. Could you move to a quiet place?"
                },
                "tts": {
                    "voice_id": "cjVigY5qzO86Huf0OWal"
                },
                "agent": {
                    "language": "en",
                    "prompt": {
                        "rag": {
                            "max_vector_distance": 0.5,
                            "max_documents_length": 50000,
                            "max_retrieved_rag_chunks_count": 5
                        }
                    }
                }
            },
            platform_settings={
                "widget": {
                    "bg_color": "#ffffff",
                    "text_color": "#000000",
                    "btn_color": "#000000",
                    "btn_text_color": "#ffffff",
                    "border_color": "#e1e1e1",
                    "focus_color": "#000000"
                }
            },
        )
        """

        Validator(str).validate(agent_id, "agent_id")
        Validator(bool).is_optional().is_nullable().validate(
            enable_versioning_if_not_enabled, "enable_versioning_if_not_enabled"
        )
        Validator(str).is_optional().is_nullable().validate(branch_id, "branch_id")
        Validator(bool).is_optional().is_nullable().validate(
            include_procedure_generated_workflow_elements,
            "include_procedure_generated_workflow_elements",
        )

        resolved_config = self._get_resolved_config(
            self._update_config, request_options
        )

        request_body = build_request_model(
            UpdateAgentRequest,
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
        Validator(UpdateAgentRequest).is_optional().validate(
            request_body, "request_body"
        )
        serialized_request = (
            Serializer(
                f"{self._resolve_base_url(resolved_config) or ElevenLabsEnvironment.DEFAULT.url}/v1/convai/agents/{{agent_id}}",
                [],
                resolved_config,
            )
            .add_header("xi-api-key", self._global_headers.get("xi-api-key"))
            .add_path("agent_id", agent_id)
            .add_query(
                "enable_versioning_if_not_enabled", enable_versioning_if_not_enabled
            )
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
            GetAgentResponseModel,
            (
                None
                if response in (b"", "")
                else (
                    GetAgentResponseModel.model_validate(response)
                    if should_validate_response(resolved_config)
                    else construct_lenient(GetAgentResponseModel, response)
                )
            ),
        )

    @cast_models
    def delete(
        self,
        agent_id: str,
        *,
        force: Union[bool, None] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> Union[None, None]:
        """
        Delete an agent

        Parameters
        ----------
        agent_id : str
            The id of an agent. This is returned on agent creation.

        force : typing.Optional[bool]
            If set to true, the agent is deleted even if other agents use it as a subagent, and it is removed from those agents and their branches.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Union[None, None]
            Successful Response

        Examples
        --------
        from elevenlabs import ElevenLabs
        from elevenlabs.environment import ElevenLabsEnvironment

        client = ElevenLabs(
            environment=ElevenLabsEnvironment.PRODUCTION,
        )
        client.agents.delete(
            agent_id="agent_3701k3ttaq12ewp8b7qv5rfyszkz",
            force=True,
        )
        """

        Validator(str).validate(agent_id, "agent_id")
        Validator(bool).is_optional().is_nullable().validate(force, "force")

        resolved_config = self._get_resolved_config(
            self._delete_config, request_options
        )

        serialized_request = (
            Serializer(
                f"{self._resolve_base_url(resolved_config) or ElevenLabsEnvironment.DEFAULT.url}/v1/convai/agents/{{agent_id}}",
                [],
                resolved_config,
            )
            .add_header("xi-api-key", self._global_headers.get("xi-api-key"))
            .add_path("agent_id", agent_id)
            .add_query("force", force)
            .serialize()
            .set_method("DELETE")
        )

        response, status, content = self.send_request(serialized_request)
        if status == 200:
            return None
        if status == 204:
            return None
        raise ApiError("Error on deserializing the response.", status, response)

    @cast_models
    def list(
        self,
        *,
        page_size: Union[int, None] = SENTINEL,
        search: Union[str, None] = SENTINEL,
        archived: Union[bool, None] = SENTINEL,
        show_only_owned_agents: Union[bool, None] = SENTINEL,
        created_by_user_id: Union[str, None] = SENTINEL,
        tags: Union[List[str], None] = SENTINEL,
        sort_direction: Union[SortDirection, None] = SENTINEL,
        sort_by: Union[AgentSortBy, None] = SENTINEL,
        cursor: Union[str, None] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> GetAgentsPageResponseModel:
        """
        Returns a list of your agents and their metadata.

        Parameters
        ----------
        page_size : typing.Optional[int]
            How many Agents to return at maximum. Can not exceed 100, defaults to 30.

        search : typing.Optional[str]
            Search by agents name.

        archived : typing.Optional[bool]
            Filter agents by archived status

        show_only_owned_agents : typing.Optional[bool]
            If set to true, the endpoint will omit any agents that were shared with you by someone else and include only the ones you own. Deprecated: use created_by_user_id instead.

        created_by_user_id : typing.Optional[str]
            Filter agents by creator user ID. When set, only agents created by this user are returned. Takes precedence over show_only_owned_agents. Use '@me' to refer to the authenticated user.

        tags : typing.Optional[typing.Sequence[str]]
            Filter agents by tag. Repeat the parameter to match any of several tags.

        sort_direction : typing.Optional[SortDirection]
            The direction to sort the results

        sort_by : typing.Optional[AgentSortBy]
            The field to sort the results by

        cursor : typing.Optional[str]
            Used for fetching next page. Cursor is returned in the response.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetAgentsPageResponseModel
            Successful Response

        Examples
        --------
        from elevenlabs import ElevenLabs
        from elevenlabs.environment import ElevenLabsEnvironment
        from elevenlabs.types import SortDirection, AgentSortBy

        client = ElevenLabs(
            environment=ElevenLabsEnvironment.PRODUCTION,
        )
        client.agents.list(
            page_size=30,
            search="search",
            archived=False,
            show_only_owned_agents=False,
            created_by_user_id="created_by_user_id",
            tags=[
                "tags"
            ],
            sort_direction="asc",
            sort_by="name",
            cursor="cursor",
        )
        """

        Validator(int).is_optional().is_nullable().validate(page_size, "page_size")
        Validator(str).is_optional().is_nullable().validate(search, "search")
        Validator(bool).is_optional().is_nullable().validate(archived, "archived")
        Validator(bool).is_optional().is_nullable().validate(
            show_only_owned_agents, "show_only_owned_agents"
        )
        Validator(str).is_optional().is_nullable().validate(
            created_by_user_id, "created_by_user_id"
        )
        Validator(str).is_array().is_optional().is_nullable().validate(tags, "tags")
        Validator(SortDirection).is_optional().is_nullable().validate(
            sort_direction, "sort_direction"
        )
        Validator(AgentSortBy).is_optional().is_nullable().validate(sort_by, "sort_by")
        Validator(str).is_optional().is_nullable().validate(cursor, "cursor")

        resolved_config = self._get_resolved_config(self._list_config, request_options)

        serialized_request = (
            Serializer(
                f"{self._resolve_base_url(resolved_config) or ElevenLabsEnvironment.DEFAULT.url}/v1/convai/agents",
                [],
                resolved_config,
            )
            .add_header("xi-api-key", self._global_headers.get("xi-api-key"))
            .add_query("page_size", page_size)
            .add_query("search", search)
            .add_query("archived", archived)
            .add_query("show_only_owned_agents", show_only_owned_agents)
            .add_query("created_by_user_id", created_by_user_id)
            .add_query("tags", tags)
            .add_query("sort_direction", sort_direction)
            .add_query("sort_by", sort_by)
            .add_query("cursor", cursor)
            .serialize()
            .set_method("GET")
        )

        response, status, _ = self.send_request(serialized_request)
        return _typing_cast(
            GetAgentsPageResponseModel,
            (
                None
                if response in (b"", "")
                else (
                    GetAgentsPageResponseModel.model_validate(response)
                    if should_validate_response(resolved_config)
                    else construct_lenient(GetAgentsPageResponseModel, response)
                )
            ),
        )

    @cast_models
    def duplicate(
        self,
        agent_id: str,
        *,
        name: Union[str, None] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> CreateAgentResponseModel:
        """
        Create a new agent by duplicating an existing one. The new agent gets a copy of every unarchived branch of the source agent, each with the same name and description and starting from the latest version on that branch. The live traffic split is copied onto the new branches, with any share held by a branch that was not copied moved to main. Version history, drafts, archived branches, past traffic splits and experiments are not copied.

        Parameters
        ----------
        agent_id : str
            The id of an agent. This is returned on agent creation.

        name : typing.Optional[str]
            A name to make the agent easier to find

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CreateAgentResponseModel
            Successful Response

        Examples
        --------
        from elevenlabs import ElevenLabs
        from elevenlabs.environment import ElevenLabsEnvironment

        client = ElevenLabs(
            environment=ElevenLabsEnvironment.PRODUCTION,
        )
        client.agents.duplicate(
            agent_id="agent_3701k3ttaq12ewp8b7qv5rfyszkz",
        )
        """

        Validator(str).validate(agent_id, "agent_id")

        resolved_config = self._get_resolved_config(
            self._duplicate_config, request_options
        )

        request_body = build_request_model(
            BodyDuplicateAgentV1ConvaiAgentsAgentIdDuplicatePost,
            **dict[str, Any](
                {k: v for k, v in {"name": name}.items() if v is not SENTINEL}
            ),
        )
        Validator(
            BodyDuplicateAgentV1ConvaiAgentsAgentIdDuplicatePost
        ).is_optional().validate(request_body, "request_body")
        serialized_request = (
            Serializer(
                f"{self._resolve_base_url(resolved_config) or ElevenLabsEnvironment.DEFAULT.url}/v1/convai/agents/{{agent_id}}/duplicate",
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
            CreateAgentResponseModel,
            (
                None
                if response in (b"", "")
                else (
                    CreateAgentResponseModel.model_validate(response)
                    if should_validate_response(resolved_config)
                    else construct_lenient(CreateAgentResponseModel, response)
                )
            ),
        )

    @cast_models
    def run_tests(
        self,
        agent_id: str,
        *,
        tests: List[SingleTestRunRequestModel],
        name: Union[str, None] = SENTINEL,
        agent_config_override: Union[
            AdhocAgentConfigOverrideForTestRequestModel, None
        ] = SENTINEL,
        branch_id: Union[str, None] = SENTINEL,
        repeat_count: Optional[int] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> GetTestSuiteInvocationResponseModel:
        """
        Run selected tests on the agent with provided configuration. If the agent configuration is provided, it will be used to override default agent configuration.

        Parameters
        ----------
        agent_id : str
            The id of an agent. This is returned on agent creation.

        tests : typing.Sequence[SingleTestRunRequestModel]
            List of tests to run on the agent

        name : typing.Optional[str]
            Optional name for the test invocation.

        agent_config_override : typing.Optional[AdhocAgentConfigOverrideForTestRequestModel]
            Configuration overrides to use for testing. If not provided, the agent's default configuration will be used.

        branch_id : typing.Optional[str]
            ID of the branch to run the tests on. If not provided, the tests will be run on the agent's main branch.

        repeat_count : typing.Optional[int]
            Number of times to run each test. When greater than 1, results are grouped and summarized.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetTestSuiteInvocationResponseModel
            Successful Response

        Examples
        --------
        from elevenlabs import ElevenLabs
        from elevenlabs.environment import ElevenLabsEnvironment

        client = ElevenLabs(
            environment=ElevenLabsEnvironment.PRODUCTION,
        )
        client.agents.run_tests(
            agent_id="agent_3701k3ttaq12ewp8b7qv5rfyszkz",
            tests=[
                {
                    "test_id": "test_id"
                }
            ],
            agent_config_override={
                "conversation_config": {
                    "turn": {
                        "soft_timeout_config": {
                            "message": "Hhmmmm...yeah."
                        },
                        "noisy_environment_message": "Sorry, I am hearing other people around you. Could you move to a quiet place?"
                    },
                    "tts": {
                        "voice_id": "cjVigY5qzO86Huf0OWal"
                    },
                    "agent": {
                        "language": "en",
                        "prompt": {
                            "rag": {
                                "max_vector_distance": 0.5,
                                "max_documents_length": 50000,
                                "max_retrieved_rag_chunks_count": 5
                            }
                        }
                    }
                },
                "platform_settings": {
                    "widget": {
                        "bg_color": "#ffffff",
                        "text_color": "#000000",
                        "btn_color": "#000000",
                        "btn_text_color": "#ffffff",
                        "border_color": "#e1e1e1",
                        "focus_color": "#000000"
                    }
                }
            },
        )
        """

        Validator(str).validate(agent_id, "agent_id")

        resolved_config = self._get_resolved_config(
            self._run_tests_config, request_options
        )

        request_body = build_request_model(
            RunAgentTestsRequestModel,
            tests=tests,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "name": name,
                        "agent_config_override": agent_config_override,
                        "branch_id": branch_id,
                        "repeat_count": repeat_count,
                    }.items()
                    if v is not SENTINEL
                }
            ),
        )
        Validator(RunAgentTestsRequestModel).validate(request_body, "request_body")
        serialized_request = (
            Serializer(
                f"{self._resolve_base_url(resolved_config) or ElevenLabsEnvironment.DEFAULT.url}/v1/convai/agents/{{agent_id}}/run-tests",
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
            GetTestSuiteInvocationResponseModel,
            (
                None
                if response in (b"", "")
                else (
                    GetTestSuiteInvocationResponseModel.model_validate(response)
                    if should_validate_response(resolved_config)
                    else construct_lenient(
                        GetTestSuiteInvocationResponseModel, response
                    )
                )
            ),
        )

    @cast_models
    def rag_index_overview(
        self, *, request_options: Optional[RequestOptions] = None
    ) -> RagIndexOverviewResponseModel:
        """
        Provides total size and other information of RAG indexes used by knowledgebase documents

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        RagIndexOverviewResponseModel
            Successful Response

        Examples
        --------
        from elevenlabs import ElevenLabs
        from elevenlabs.environment import ElevenLabsEnvironment

        client = ElevenLabs(
            environment=ElevenLabsEnvironment.PRODUCTION,
        )
        client.agents.rag_index_overview()
        """

        resolved_config = self._get_resolved_config(
            self._rag_index_overview_config, request_options
        )

        serialized_request = (
            Serializer(
                f"{self._resolve_base_url(resolved_config) or ElevenLabsEnvironment.DEFAULT.url}/v1/convai/knowledge-base/rag-index",
                [],
                resolved_config,
            )
            .add_header("xi-api-key", self._global_headers.get("xi-api-key"))
            .serialize()
            .set_method("GET")
        )

        response, status, _ = self.send_request(serialized_request)
        return _typing_cast(
            RagIndexOverviewResponseModel,
            (
                None
                if response in (b"", "")
                else (
                    RagIndexOverviewResponseModel.model_validate(response)
                    if should_validate_response(resolved_config)
                    else construct_lenient(RagIndexOverviewResponseModel, response)
                )
            ),
        )

    @cast_models
    def get_document_rag_indexes(
        self, documentation_id: str, *, request_options: Optional[RequestOptions] = None
    ) -> RagDocumentIndexesResponseModel:
        """
        Provides information about all RAG indexes of the specified knowledgebase document.

        Parameters
        ----------
        documentation_id : str
            The id of a document from the knowledge base. This is returned on document addition.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        RagDocumentIndexesResponseModel
            Successful Response

        Examples
        --------
        from elevenlabs import ElevenLabs
        from elevenlabs.environment import ElevenLabsEnvironment

        client = ElevenLabs(
            environment=ElevenLabsEnvironment.PRODUCTION,
        )
        client.agents.get_document_rag_indexes(
            documentation_id="21m00Tcm4TlvDq8ikWAM",
        )
        """

        Validator(str).validate(documentation_id, "documentation_id")

        resolved_config = self._get_resolved_config(
            self._get_document_rag_indexes_config, request_options
        )

        serialized_request = (
            Serializer(
                f"{self._resolve_base_url(resolved_config) or ElevenLabsEnvironment.DEFAULT.url}/v1/convai/knowledge-base/{{documentation_id}}/rag-index",
                [],
                resolved_config,
            )
            .add_header("xi-api-key", self._global_headers.get("xi-api-key"))
            .add_path("documentation_id", documentation_id)
            .serialize()
            .set_method("GET")
        )

        response, status, _ = self.send_request(serialized_request)
        return _typing_cast(
            RagDocumentIndexesResponseModel,
            (
                None
                if response in (b"", "")
                else (
                    RagDocumentIndexesResponseModel.model_validate(response)
                    if should_validate_response(resolved_config)
                    else construct_lenient(RagDocumentIndexesResponseModel, response)
                )
            ),
        )

    @cast_models
    def delete_document_rag_index(
        self,
        documentation_id: str,
        rag_index_id: str,
        *,
        request_options: Optional[RequestOptions] = None,
    ) -> RagDocumentIndexResponseModel:
        """
        Delete RAG index for the knowledgebase document.

        Parameters
        ----------
        documentation_id : str
            The id of a document from the knowledge base. This is returned on document addition.

        rag_index_id : str
            The id of RAG index of document from the knowledge base.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        RagDocumentIndexResponseModel
            Successful Response

        Examples
        --------
        from elevenlabs import ElevenLabs
        from elevenlabs.environment import ElevenLabsEnvironment

        client = ElevenLabs(
            environment=ElevenLabsEnvironment.PRODUCTION,
        )
        client.agents.delete_document_rag_index(
            documentation_id="21m00Tcm4TlvDq8ikWAM",
            rag_index_id="21m00Tcm4TlvDq8ikWAM",
        )
        """

        Validator(str).validate(documentation_id, "documentation_id")
        Validator(str).validate(rag_index_id, "rag_index_id")

        resolved_config = self._get_resolved_config(
            self._delete_document_rag_index_config, request_options
        )

        serialized_request = (
            Serializer(
                f"{self._resolve_base_url(resolved_config) or ElevenLabsEnvironment.DEFAULT.url}/v1/convai/knowledge-base/{{documentation_id}}/rag-index/{{rag_index_id}}",
                [],
                resolved_config,
            )
            .add_header("xi-api-key", self._global_headers.get("xi-api-key"))
            .add_path("documentation_id", documentation_id)
            .add_path("rag_index_id", rag_index_id)
            .serialize()
            .set_method("DELETE")
        )

        response, status, _ = self.send_request(serialized_request)
        return _typing_cast(
            RagDocumentIndexResponseModel,
            (
                None
                if response in (b"", "")
                else (
                    RagDocumentIndexResponseModel.model_validate(response)
                    if should_validate_response(resolved_config)
                    else construct_lenient(RagDocumentIndexResponseModel, response)
                )
            ),
        )

    @contextmanager
    def conversation(
        self, *, agent_id: str, request_options: Optional[RequestOptions] = None
    ) -> Iterator["V1ConvaiConversationSocketClient"]:
        """
        Open a websocket connection to /v1/convai/conversation.

        Yields a :class:`V1ConvaiConversationSocketClient` for the lifetime of the connection; the socket
        is closed when the context manager exits.
        """
        resolved_config = self._get_resolved_config(None, request_options)
        base_url = (
            self._resolve_base_url(resolved_config) or ElevenLabsEnvironment.DEFAULT.url
        )
        ws_url = websocket_url(base_url, "/v1/convai/conversation")

        ws_url = (
            Serializer(ws_url).add_channel_query("agent_id", agent_id).serialize().url
        )

        client_headers = merge_handshake_headers(
            (self._service_config or {}).get("additional_headers")
        )
        static_headers: dict[str, str] = {}
        for header in self._default_headers.get_headers():
            static_headers = merge_handshake_headers(
                static_headers, header.get_headers()
            )
        connect_headers = {}
        connect_headers.update((request_options or {}).get("additional_headers") or {})
        global_headers = {
            name: value
            for name, value in self._global_headers.items()
            if value is not None
        }
        identity_headers = {
            "X-Fern-Language": "Python",
            "X-Fern-Runtime": f"python/{_platform.python_version()}",
            "X-Fern-Platform": f"{_platform.system().lower()}/{_platform.release()}",
            "X-Fern-SDK-Name": "elevenlabs",
            "X-Fern-SDK-Version": "3.0.910",
            "User-Agent": "elevenlabs/3.0.910",
        }
        headers = merge_handshake_headers(
            identity_headers, global_headers, client_headers, static_headers
        )
        headers = merge_handshake_headers(headers, connect_headers)

        try:
            with websockets_sync_client.connect(
                ws_url, additional_headers=headers
            ) as protocol:
                yield V1ConvaiConversationSocketClient(websocket=protocol)
        except InvalidWebSocketUri as exc:
            raise ApiError(redact_url(str(exc))) from None
        except InvalidWebSocketStatus as exc:
            status_code = get_status_code(exc)
            if status_code == 401:
                raise ApiError(
                    status_code=status_code,
                    headers=dict(headers),
                    body="Websocket initialized with invalid credentials.",
                ) from exc
            raise ApiError(
                status_code=status_code,
                headers=dict(headers),
                body="Unexpected error when initializing websocket connection.",
            ) from exc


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

    def create(
        self,
        *,
        conversation_config: ConversationalConfig,
        platform_settings: Union[AgentPlatformSettingsRequestModel, None] = SENTINEL,
        workflow: Optional[AgentWorkflowRequestModel] = SENTINEL,
        name: Union[str, None] = SENTINEL,
        tags: Union[List[str], None] = SENTINEL,
        enable_versioning: Union[bool, None] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[CreateAgentResponseModel]:
        data = AgentsClient.create(
            self._client,
            conversation_config=conversation_config,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "platform_settings": platform_settings,
                        "workflow": workflow,
                        "name": name,
                        "tags": tags,
                        "enable_versioning": enable_versioning,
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
        *,
        version_id: Union[str, None] = SENTINEL,
        branch_id: Union[str, None] = SENTINEL,
        include_procedure_generated_workflow_elements: Union[bool, None] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[GetAgentResponseModel]:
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
        conversation_config: Optional[ConversationalConfig] = SENTINEL,
        platform_settings: Optional[AgentPlatformSettingsRequestModel] = SENTINEL,
        workflow: Optional[AgentWorkflowRequestModel] = SENTINEL,
        name: Union[str, None] = SENTINEL,
        tags: Union[List[str], None] = SENTINEL,
        version_description: Union[str, None] = SENTINEL,
        procedures: Union[Dict[str, ProcedureVersionRef], None] = SENTINEL,
        enable_versioning_if_not_enabled: Union[bool, None] = SENTINEL,
        branch_id: Union[str, None] = SENTINEL,
        include_procedure_generated_workflow_elements: Union[bool, None] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[GetAgentResponseModel]:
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
                        "enable_versioning_if_not_enabled": enable_versioning_if_not_enabled,
                        "branch_id": branch_id,
                        "include_procedure_generated_workflow_elements": include_procedure_generated_workflow_elements,
                    }.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)

    def delete(
        self,
        agent_id: str,
        *,
        force: Union[bool, None] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[Union[None, None]]:
        data = AgentsClient.delete(
            self._client,
            agent_id,
            **dict[str, Any](
                {k: v for k, v in {"force": force}.items() if v is not SENTINEL}
            ),
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)

    def list(
        self,
        *,
        page_size: Union[int, None] = SENTINEL,
        search: Union[str, None] = SENTINEL,
        archived: Union[bool, None] = SENTINEL,
        show_only_owned_agents: Union[bool, None] = SENTINEL,
        created_by_user_id: Union[str, None] = SENTINEL,
        tags: Union[List[str], None] = SENTINEL,
        sort_direction: Union[SortDirection, None] = SENTINEL,
        sort_by: Union[AgentSortBy, None] = SENTINEL,
        cursor: Union[str, None] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[GetAgentsPageResponseModel]:
        data = AgentsClient.list(
            self._client,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "page_size": page_size,
                        "search": search,
                        "archived": archived,
                        "show_only_owned_agents": show_only_owned_agents,
                        "created_by_user_id": created_by_user_id,
                        "tags": tags,
                        "sort_direction": sort_direction,
                        "sort_by": sort_by,
                        "cursor": cursor,
                    }.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)

    def duplicate(
        self,
        agent_id: str,
        *,
        name: Union[str, None] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[CreateAgentResponseModel]:
        data = AgentsClient.duplicate(
            self._client,
            agent_id,
            **dict[str, Any](
                {k: v for k, v in {"name": name}.items() if v is not SENTINEL}
            ),
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)

    def run_tests(
        self,
        agent_id: str,
        *,
        tests: List[SingleTestRunRequestModel],
        name: Union[str, None] = SENTINEL,
        agent_config_override: Union[
            AdhocAgentConfigOverrideForTestRequestModel, None
        ] = SENTINEL,
        branch_id: Union[str, None] = SENTINEL,
        repeat_count: Optional[int] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[GetTestSuiteInvocationResponseModel]:
        data = AgentsClient.run_tests(
            self._client,
            agent_id,
            tests=tests,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "name": name,
                        "agent_config_override": agent_config_override,
                        "branch_id": branch_id,
                        "repeat_count": repeat_count,
                    }.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)

    def rag_index_overview(
        self, *, request_options: Optional[RequestOptions] = None
    ) -> HttpResponse[RagIndexOverviewResponseModel]:
        data = AgentsClient.rag_index_overview(
            self._client, request_options=request_options
        )
        return HttpResponse(data=data, response=self._client._last_response)

    def get_document_rag_indexes(
        self, documentation_id: str, *, request_options: Optional[RequestOptions] = None
    ) -> HttpResponse[RagDocumentIndexesResponseModel]:
        data = AgentsClient.get_document_rag_indexes(
            self._client, documentation_id, request_options=request_options
        )
        return HttpResponse(data=data, response=self._client._last_response)

    def delete_document_rag_index(
        self,
        documentation_id: str,
        rag_index_id: str,
        *,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[RagDocumentIndexResponseModel]:
        data = AgentsClient.delete_document_rag_index(
            self._client,
            documentation_id,
            rag_index_id,
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)

    @contextmanager
    def conversation(
        self, *, agent_id: str, request_options: Optional[RequestOptions] = None
    ) -> Iterator["V1ConvaiConversationSocketClient"]:
        """
        Open a websocket connection to /v1/convai/conversation, delegating to the client's connect.
        """
        with self._client.conversation(
            agent_id=agent_id, request_options=request_options
        ) as socket:
            yield socket


class AsyncAgentsClient(AgentsClient):
    """
    Async wrapper for AgentsClient. Mirrors the sync client's endpoints (awaitable) and, for a
    resource with sub-resources, its lazy child accessors (returning the async child clients).
    """

    @property
    def conversations(self) -> "_AsyncConversationsClient":
        """Lazily construct and return the async conversations sub-resource client."""
        if self._conversations is None:
            from .conversations.client import AsyncConversationsClient

            _child = AsyncConversationsClient(base_url=self.base_url)
            _child._default_headers = self._default_headers.copy()
            _child._global_headers = self._global_headers
            _child._timeout = self._timeout
            _child._service_config = self._service_config
            _child._update_request_handler()
            self._conversations = _child
        return self._conversations

    @property
    def settings(self) -> "_AsyncSettingsClient":
        """Lazily construct and return the async settings sub-resource client."""
        if self._settings is None:
            from .settings.client import AsyncSettingsClient

            _child = AsyncSettingsClient(base_url=self.base_url)
            _child._default_headers = self._default_headers.copy()
            _child._global_headers = self._global_headers
            _child._timeout = self._timeout
            _child._service_config = self._service_config
            _child._update_request_handler()
            self._settings = _child
        return self._settings

    @property
    def dashboard(self) -> "_AsyncDashboardClient":
        """Lazily construct and return the async dashboard sub-resource client."""
        if self._dashboard is None:
            from .dashboard.client import AsyncDashboardClient

            _child = AsyncDashboardClient(base_url=self.base_url)
            _child._default_headers = self._default_headers.copy()
            _child._global_headers = self._global_headers
            _child._timeout = self._timeout
            _child._service_config = self._service_config
            _child._update_request_handler()
            self._dashboard = _child
        return self._dashboard

    @property
    def scoped(self) -> "_AsyncScopedClient":
        """Lazily construct and return the async scoped sub-resource client."""
        if self._scoped is None:
            from .scoped.client import AsyncScopedClient

            _child = AsyncScopedClient(base_url=self.base_url)
            _child._default_headers = self._default_headers.copy()
            _child._global_headers = self._global_headers
            _child._timeout = self._timeout
            _child._service_config = self._service_config
            _child._update_request_handler()
            self._scoped = _child
        return self._scoped

    @property
    def twilio(self) -> "_AsyncTwilioClient":
        """Lazily construct and return the async twilio sub-resource client."""
        if self._twilio is None:
            from .twilio.client import AsyncTwilioClient

            _child = AsyncTwilioClient(base_url=self.base_url)
            _child._default_headers = self._default_headers.copy()
            _child._global_headers = self._global_headers
            _child._timeout = self._timeout
            _child._service_config = self._service_config
            _child._update_request_handler()
            self._twilio = _child
        return self._twilio

    @property
    def exotel(self) -> "_AsyncExotelClient":
        """Lazily construct and return the async exotel sub-resource client."""
        if self._exotel is None:
            from .exotel.client import AsyncExotelClient

            _child = AsyncExotelClient(base_url=self.base_url)
            _child._default_headers = self._default_headers.copy()
            _child._global_headers = self._global_headers
            _child._timeout = self._timeout
            _child._service_config = self._service_config
            _child._update_request_handler()
            self._exotel = _child
        return self._exotel

    @property
    def whatsapp(self) -> "_AsyncWhatsappClient":
        """Lazily construct and return the async whatsapp sub-resource client."""
        if self._whatsapp is None:
            from .whatsapp.client import AsyncWhatsappClient

            _child = AsyncWhatsappClient(base_url=self.base_url)
            _child._default_headers = self._default_headers.copy()
            _child._global_headers = self._global_headers
            _child._timeout = self._timeout
            _child._service_config = self._service_config
            _child._update_request_handler()
            self._whatsapp = _child
        return self._whatsapp

    @property
    def summaries(self) -> "_AsyncSummariesClient":
        """Lazily construct and return the async summaries sub-resource client."""
        if self._summaries is None:
            from .summaries.client import AsyncSummariesClient

            _child = AsyncSummariesClient(base_url=self.base_url)
            _child._default_headers = self._default_headers.copy()
            _child._global_headers = self._global_headers
            _child._timeout = self._timeout
            _child._service_config = self._service_config
            _child._update_request_handler()
            self._summaries = _child
        return self._summaries

    @property
    def knowledge_base(self) -> "_AsyncKnowledgeBaseClient":
        """Lazily construct and return the async knowledge_base sub-resource client."""
        if self._knowledge_base is None:
            from .knowledge_base.client import AsyncKnowledgeBaseClient

            _child = AsyncKnowledgeBaseClient(base_url=self.base_url)
            _child._default_headers = self._default_headers.copy()
            _child._global_headers = self._global_headers
            _child._timeout = self._timeout
            _child._service_config = self._service_config
            _child._update_request_handler()
            self._knowledge_base = _child
        return self._knowledge_base

    @property
    def subagents(self) -> "_AsyncSubagentsClient":
        """Lazily construct and return the async subagents sub-resource client."""
        if self._subagents is None:
            from .subagents.client import AsyncSubagentsClient

            _child = AsyncSubagentsClient(base_url=self.base_url)
            _child._default_headers = self._default_headers.copy()
            _child._global_headers = self._global_headers
            _child._timeout = self._timeout
            _child._service_config = self._service_config
            _child._update_request_handler()
            self._subagents = _child
        return self._subagents

    @property
    def widget(self) -> "_AsyncWidgetClient":
        """Lazily construct and return the async widget sub-resource client."""
        if self._widget is None:
            from .widget.client import AsyncWidgetClient

            _child = AsyncWidgetClient(base_url=self.base_url)
            _child._default_headers = self._default_headers.copy()
            _child._global_headers = self._global_headers
            _child._timeout = self._timeout
            _child._service_config = self._service_config
            _child._update_request_handler()
            self._widget = _child
        return self._widget

    @property
    def link(self) -> "_AsyncLinkClient":
        """Lazily construct and return the async link sub-resource client."""
        if self._link is None:
            from .link.client import AsyncLinkClient

            _child = AsyncLinkClient(base_url=self.base_url)
            _child._default_headers = self._default_headers.copy()
            _child._global_headers = self._global_headers
            _child._timeout = self._timeout
            _child._service_config = self._service_config
            _child._update_request_handler()
            self._link = _child
        return self._link

    @property
    def hold_audio(self) -> "_AsyncHoldAudioClient":
        """Lazily construct and return the async hold_audio sub-resource client."""
        if self._hold_audio is None:
            from .hold_audio.client import AsyncHoldAudioClient

            _child = AsyncHoldAudioClient(base_url=self.base_url)
            _child._default_headers = self._default_headers.copy()
            _child._global_headers = self._global_headers
            _child._timeout = self._timeout
            _child._service_config = self._service_config
            _child._update_request_handler()
            self._hold_audio = _child
        return self._hold_audio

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
    def tests(self) -> "_AsyncTestsClient":
        """Lazily construct and return the async tests sub-resource client."""
        if self._tests is None:
            from .tests.client import AsyncTestsClient

            _child = AsyncTestsClient(base_url=self.base_url)
            _child._default_headers = self._default_headers.copy()
            _child._global_headers = self._global_headers
            _child._timeout = self._timeout
            _child._service_config = self._service_config
            _child._update_request_handler()
            self._tests = _child
        return self._tests

    @property
    def users(self) -> "_AsyncUsersClient":
        """Lazily construct and return the async users sub-resource client."""
        if self._users is None:
            from .users.client import AsyncUsersClient

            _child = AsyncUsersClient(base_url=self.base_url)
            _child._default_headers = self._default_headers.copy()
            _child._global_headers = self._global_headers
            _child._timeout = self._timeout
            _child._service_config = self._service_config
            _child._update_request_handler()
            self._users = _child
        return self._users

    @property
    def issues(self) -> "_AsyncIssuesClient":
        """Lazily construct and return the async issues sub-resource client."""
        if self._issues is None:
            from .issues.client import AsyncIssuesClient

            _child = AsyncIssuesClient(base_url=self.base_url)
            _child._default_headers = self._default_headers.copy()
            _child._global_headers = self._global_headers
            _child._timeout = self._timeout
            _child._service_config = self._service_config
            _child._update_request_handler()
            self._issues = _child
        return self._issues

    @property
    def triage_tickets(self) -> "_AsyncTriageTicketsClient":
        """Lazily construct and return the async triage_tickets sub-resource client."""
        if self._triage_tickets is None:
            from .triage_tickets.client import AsyncTriageTicketsClient

            _child = AsyncTriageTicketsClient(base_url=self.base_url)
            _child._default_headers = self._default_headers.copy()
            _child._global_headers = self._global_headers
            _child._timeout = self._timeout
            _child._service_config = self._service_config
            _child._update_request_handler()
            self._triage_tickets = _child
        return self._triage_tickets

    @property
    def phone_numbers(self) -> "_AsyncPhoneNumbersClient":
        """Lazily construct and return the async phone_numbers sub-resource client."""
        if self._phone_numbers is None:
            from .phone_numbers.client import AsyncPhoneNumbersClient

            _child = AsyncPhoneNumbersClient(base_url=self.base_url)
            _child._default_headers = self._default_headers.copy()
            _child._global_headers = self._global_headers
            _child._timeout = self._timeout
            _child._service_config = self._service_config
            _child._update_request_handler()
            self._phone_numbers = _child
        return self._phone_numbers

    @property
    def llm(self) -> "_AsyncLlmClient":
        """Lazily construct and return the async llm sub-resource client."""
        if self._llm is None:
            from .llm.client import AsyncLlmClient

            _child = AsyncLlmClient(base_url=self.base_url)
            _child._default_headers = self._default_headers.copy()
            _child._global_headers = self._global_headers
            _child._timeout = self._timeout
            _child._service_config = self._service_config
            _child._update_request_handler()
            self._llm = _child
        return self._llm

    @property
    def analytics(self) -> "_AsyncAnalyticsClient":
        """Lazily construct and return the async analytics sub-resource client."""
        if self._analytics is None:
            from .analytics.client import AsyncAnalyticsClient

            _child = AsyncAnalyticsClient(base_url=self.base_url)
            _child._default_headers = self._default_headers.copy()
            _child._global_headers = self._global_headers
            _child._timeout = self._timeout
            _child._service_config = self._service_config
            _child._update_request_handler()
            self._analytics = _child
        return self._analytics

    @property
    def tools(self) -> "_AsyncToolsClient":
        """Lazily construct and return the async tools sub-resource client."""
        if self._tools is None:
            from .tools.client import AsyncToolsClient

            _child = AsyncToolsClient(base_url=self.base_url)
            _child._default_headers = self._default_headers.copy()
            _child._global_headers = self._global_headers
            _child._timeout = self._timeout
            _child._service_config = self._service_config
            _child._update_request_handler()
            self._tools = _child
        return self._tools

    @property
    def mcp_servers(self) -> "_AsyncMcpServersClient":
        """Lazily construct and return the async mcp_servers sub-resource client."""
        if self._mcp_servers is None:
            from .mcp_servers.client import AsyncMcpServersClient

            _child = AsyncMcpServersClient(base_url=self.base_url)
            _child._default_headers = self._default_headers.copy()
            _child._global_headers = self._global_headers
            _child._timeout = self._timeout
            _child._service_config = self._service_config
            _child._update_request_handler()
            self._mcp_servers = _child
        return self._mcp_servers

    @property
    def analysis_items(self) -> "_AsyncAnalysisItemsClient":
        """Lazily construct and return the async analysis_items sub-resource client."""
        if self._analysis_items is None:
            from .analysis_items.client import AsyncAnalysisItemsClient

            _child = AsyncAnalysisItemsClient(base_url=self.base_url)
            _child._default_headers = self._default_headers.copy()
            _child._global_headers = self._global_headers
            _child._timeout = self._timeout
            _child._service_config = self._service_config
            _child._update_request_handler()
            self._analysis_items = _child
        return self._analysis_items

    @property
    def secrets(self) -> "_AsyncSecretsClient":
        """Lazily construct and return the async secrets sub-resource client."""
        if self._secrets is None:
            from .secrets.client import AsyncSecretsClient

            _child = AsyncSecretsClient(base_url=self.base_url)
            _child._default_headers = self._default_headers.copy()
            _child._global_headers = self._global_headers
            _child._timeout = self._timeout
            _child._service_config = self._service_config
            _child._update_request_handler()
            self._secrets = _child
        return self._secrets

    @property
    def batch_calls(self) -> "_AsyncBatchCallsClient":
        """Lazily construct and return the async batch_calls sub-resource client."""
        if self._batch_calls is None:
            from .batch_calls.client import AsyncBatchCallsClient

            _child = AsyncBatchCallsClient(base_url=self.base_url)
            _child._default_headers = self._default_headers.copy()
            _child._global_headers = self._global_headers
            _child._timeout = self._timeout
            _child._service_config = self._service_config
            _child._update_request_handler()
            self._batch_calls = _child
        return self._batch_calls

    @property
    def sip_trunk(self) -> "_AsyncSipTrunkClient":
        """Lazily construct and return the async sip_trunk sub-resource client."""
        if self._sip_trunk is None:
            from .sip_trunk.client import AsyncSipTrunkClient

            _child = AsyncSipTrunkClient(base_url=self.base_url)
            _child._default_headers = self._default_headers.copy()
            _child._global_headers = self._global_headers
            _child._timeout = self._timeout
            _child._service_config = self._service_config
            _child._update_request_handler()
            self._sip_trunk = _child
        return self._sip_trunk

    @property
    def whatsapp_accounts(self) -> "_AsyncWhatsappAccountsClient":
        """Lazily construct and return the async whatsapp_accounts sub-resource client."""
        if self._whatsapp_accounts is None:
            from .whatsapp_accounts.client import AsyncWhatsappAccountsClient

            _child = AsyncWhatsappAccountsClient(base_url=self.base_url)
            _child._default_headers = self._default_headers.copy()
            _child._global_headers = self._global_headers
            _child._timeout = self._timeout
            _child._service_config = self._service_config
            _child._update_request_handler()
            self._whatsapp_accounts = _child
        return self._whatsapp_accounts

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
    def versions(self) -> "_AsyncVersionsClient":
        """Lazily construct and return the async versions sub-resource client."""
        if self._versions is None:
            from .versions.client import AsyncVersionsClient

            _child = AsyncVersionsClient(base_url=self.base_url)
            _child._default_headers = self._default_headers.copy()
            _child._global_headers = self._global_headers
            _child._timeout = self._timeout
            _child._service_config = self._service_config
            _child._update_request_handler()
            self._versions = _child
        return self._versions

    @property
    def deployments(self) -> "_AsyncDeploymentsClient":
        """Lazily construct and return the async deployments sub-resource client."""
        if self._deployments is None:
            from .deployments.client import AsyncDeploymentsClient

            _child = AsyncDeploymentsClient(base_url=self.base_url)
            _child._default_headers = self._default_headers.copy()
            _child._global_headers = self._global_headers
            _child._timeout = self._timeout
            _child._service_config = self._service_config
            _child._update_request_handler()
            self._deployments = _child
        return self._deployments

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
    def procedures(self) -> "_AsyncProceduresClient":
        """Lazily construct and return the async procedures sub-resource client."""
        if self._procedures is None:
            from .procedures.client import AsyncProceduresClient

            _child = AsyncProceduresClient(base_url=self.base_url)
            _child._default_headers = self._default_headers.copy()
            _child._global_headers = self._global_headers
            _child._timeout = self._timeout
            _child._service_config = self._service_config
            _child._update_request_handler()
            self._procedures = _child
        return self._procedures

    @property
    def merge_proposals(self) -> "_AsyncMergeProposalsClient":
        """Lazily construct and return the async merge_proposals sub-resource client."""
        if self._merge_proposals is None:
            from .merge_proposals.client import AsyncMergeProposalsClient

            _child = AsyncMergeProposalsClient(base_url=self.base_url)
            _child._default_headers = self._default_headers.copy()
            _child._global_headers = self._global_headers
            _child._timeout = self._timeout
            _child._service_config = self._service_config
            _child._update_request_handler()
            self._merge_proposals = _child
        return self._merge_proposals

    @property
    def outbound_campaigns(self) -> "_AsyncOutboundCampaignsClient":
        """Lazily construct and return the async outbound_campaigns sub-resource client."""
        if self._outbound_campaigns is None:
            from .outbound_campaigns.client import AsyncOutboundCampaignsClient

            _child = AsyncOutboundCampaignsClient(base_url=self.base_url)
            _child._default_headers = self._default_headers.copy()
            _child._global_headers = self._global_headers
            _child._timeout = self._timeout
            _child._service_config = self._service_config
            _child._update_request_handler()
            self._outbound_campaigns = _child
        return self._outbound_campaigns

    @property
    def user_memory(self) -> "_AsyncUserMemoryClient":
        """Lazily construct and return the async user_memory sub-resource client."""
        if self._user_memory is None:
            from .user_memory.client import AsyncUserMemoryClient

            _child = AsyncUserMemoryClient(base_url=self.base_url)
            _child._default_headers = self._default_headers.copy()
            _child._global_headers = self._global_headers
            _child._timeout = self._timeout
            _child._service_config = self._service_config
            _child._update_request_handler()
            self._user_memory = _child
        return self._user_memory

    @property
    def agents_users(self) -> "_AsyncAgentsUsersClient":
        """Lazily construct and return the async agents_users sub-resource client."""
        if self._agents_users is None:
            from .agents_users.client import AsyncAgentsUsersClient

            _child = AsyncAgentsUsersClient(base_url=self.base_url)
            _child._default_headers = self._default_headers.copy()
            _child._global_headers = self._global_headers
            _child._timeout = self._timeout
            _child._service_config = self._service_config
            _child._update_request_handler()
            self._agents_users = _child
        return self._agents_users

    @property
    def realtime(self) -> "_AsyncRealtimeClient":
        """Lazily construct and return the async realtime sub-resource client."""
        if self._realtime is None:
            from .realtime.client import AsyncRealtimeClient

            _child = AsyncRealtimeClient(base_url=self.base_url)
            _child._default_headers = self._default_headers.copy()
            _child._global_headers = self._global_headers
            _child._timeout = self._timeout
            _child._service_config = self._service_config
            _child._update_request_handler()
            self._realtime = _child
        return self._realtime

    @property
    def with_raw_response(self) -> "AsyncRawAgentsClient":  # type: ignore[override]
        """
        Returns an async raw-response client whose methods mirror this resource but return
        ``HttpResponse[T]`` (parsed body plus the raw status code and headers).
        """
        return AsyncRawAgentsClient(self)

    def create(  # type: ignore[override]
        self,
        *,
        conversation_config: ConversationalConfig,
        platform_settings: Union[AgentPlatformSettingsRequestModel, None] = SENTINEL,
        workflow: Optional[AgentWorkflowRequestModel] = SENTINEL,
        name: Union[str, None] = SENTINEL,
        tags: Union[List[str], None] = SENTINEL,
        enable_versioning: Union[bool, None] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> Awaitable[CreateAgentResponseModel]:
        """
        Create an agent from a config object

        Parameters
        ----------
        conversation_config : ConversationalConfig

        platform_settings : typing.Optional[AgentPlatformSettingsRequestModel]
            Platform settings for the agent are all settings that aren't related to the conversation orchestration and content.

        workflow : typing.Optional[AgentWorkflowRequestModel]

        name : typing.Optional[str]
            A name to make the agent easier to find

        tags : typing.Optional[typing.Sequence[str]]
            Tags to help classify and filter the agent

        enable_versioning : typing.Optional[bool]
            Deprecated: all agents are versioned. This parameter is ignored.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CreateAgentResponseModel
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
            await client.agents.create(
                enable_versioning=True,
                conversation_config={
                    "turn": {
                        "soft_timeout_config": {
                            "message": "Hhmmmm...yeah."
                        },
                        "noisy_environment_message": "Sorry, I am hearing other people around you. Could you move to a quiet place?"
                    },
                    "tts": {
                        "voice_id": "cjVigY5qzO86Huf0OWal"
                    },
                    "agent": {
                        "language": "en",
                        "prompt": {
                            "rag": {
                                "max_vector_distance": 0.5,
                                "max_documents_length": 50000,
                                "max_retrieved_rag_chunks_count": 5
                            }
                        }
                    }
                },
                platform_settings={
                    "widget": {
                        "bg_color": "#ffffff",
                        "text_color": "#000000",
                        "btn_color": "#000000",
                        "btn_text_color": "#ffffff",
                        "border_color": "#e1e1e1",
                        "focus_color": "#000000"
                    }
                },
            )


        asyncio.run(main())
        """
        return to_async(super().create)(
            conversation_config=conversation_config,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "platform_settings": platform_settings,
                        "workflow": workflow,
                        "name": name,
                        "tags": tags,
                        "enable_versioning": enable_versioning,
                    }.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )

    def get(  # type: ignore[override]
        self,
        agent_id: str,
        *,
        version_id: Union[str, None] = SENTINEL,
        branch_id: Union[str, None] = SENTINEL,
        include_procedure_generated_workflow_elements: Union[bool, None] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> Awaitable[GetAgentResponseModel]:
        """
        Retrieve config for an agent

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
        GetAgentResponseModel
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
            await client.agents.get(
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
        conversation_config: Optional[ConversationalConfig] = SENTINEL,
        platform_settings: Optional[AgentPlatformSettingsRequestModel] = SENTINEL,
        workflow: Optional[AgentWorkflowRequestModel] = SENTINEL,
        name: Union[str, None] = SENTINEL,
        tags: Union[List[str], None] = SENTINEL,
        version_description: Union[str, None] = SENTINEL,
        procedures: Union[Dict[str, ProcedureVersionRef], None] = SENTINEL,
        enable_versioning_if_not_enabled: Union[bool, None] = SENTINEL,
        branch_id: Union[str, None] = SENTINEL,
        include_procedure_generated_workflow_elements: Union[bool, None] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> Awaitable[GetAgentResponseModel]:
        """
        Patches an Agent settings

        Parameters
        ----------
        agent_id : str
            The id of an agent. This is returned on agent creation.

        conversation_config : typing.Optional[ConversationalConfig]

        platform_settings : typing.Optional[AgentPlatformSettingsRequestModel]

        workflow : typing.Optional[AgentWorkflowRequestModel]

        name : typing.Optional[str]
            A name to make the agent easier to find

        tags : typing.Optional[typing.Sequence[str]]
            Tags to help classify and filter the agent

        version_description : typing.Optional[str]
            Description for this version when publishing changes (only applicable for versioned agents)

        procedures : typing.Optional[typing.Dict[str, ProcedureVersionRef]]
            Procedure versions to publish, keyed by procedure_id. When provided, this map replaces the procedures from the current draft or branch tip. When omitted or null, unpublished procedure edits are used if present; otherwise, the branch tip's procedures are retained. Pass an empty object to remove all procedures.

        enable_versioning_if_not_enabled : typing.Optional[bool]
            Deprecated: all agents are versioned. This parameter is ignored.

        branch_id : typing.Optional[str]
            The ID of the branch to use

        include_procedure_generated_workflow_elements : typing.Optional[bool]
            Whether to include the workflow nodes and edges generated from structured procedures. When false, the workflow contains only authored elements.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetAgentResponseModel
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
            await client.agents.update(
                agent_id="agent_3701k3ttaq12ewp8b7qv5rfyszkz",
                enable_versioning_if_not_enabled=True,
                branch_id="branch_id",
                include_procedure_generated_workflow_elements=True,
                conversation_config={
                    "turn": {
                        "soft_timeout_config": {
                            "message": "Hhmmmm...yeah."
                        },
                        "noisy_environment_message": "Sorry, I am hearing other people around you. Could you move to a quiet place?"
                    },
                    "tts": {
                        "voice_id": "cjVigY5qzO86Huf0OWal"
                    },
                    "agent": {
                        "language": "en",
                        "prompt": {
                            "rag": {
                                "max_vector_distance": 0.5,
                                "max_documents_length": 50000,
                                "max_retrieved_rag_chunks_count": 5
                            }
                        }
                    }
                },
                platform_settings={
                    "widget": {
                        "bg_color": "#ffffff",
                        "text_color": "#000000",
                        "btn_color": "#000000",
                        "btn_text_color": "#ffffff",
                        "border_color": "#e1e1e1",
                        "focus_color": "#000000"
                    }
                },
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
                        "enable_versioning_if_not_enabled": enable_versioning_if_not_enabled,
                        "branch_id": branch_id,
                        "include_procedure_generated_workflow_elements": include_procedure_generated_workflow_elements,
                    }.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )

    def delete(  # type: ignore[override]
        self,
        agent_id: str,
        *,
        force: Union[bool, None] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> Awaitable[Union[None, None]]:
        """
        Delete an agent

        Parameters
        ----------
        agent_id : str
            The id of an agent. This is returned on agent creation.

        force : typing.Optional[bool]
            If set to true, the agent is deleted even if other agents use it as a subagent, and it is removed from those agents and their branches.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Union[None, None]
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
            await client.agents.delete(
                agent_id="agent_3701k3ttaq12ewp8b7qv5rfyszkz",
                force=True,
            )


        asyncio.run(main())
        """
        return to_async(super().delete)(
            agent_id,
            **dict[str, Any](
                {k: v for k, v in {"force": force}.items() if v is not SENTINEL}
            ),
            request_options=request_options,
        )

    def list(  # type: ignore[override]
        self,
        *,
        page_size: Union[int, None] = SENTINEL,
        search: Union[str, None] = SENTINEL,
        archived: Union[bool, None] = SENTINEL,
        show_only_owned_agents: Union[bool, None] = SENTINEL,
        created_by_user_id: Union[str, None] = SENTINEL,
        tags: Union[List[str], None] = SENTINEL,
        sort_direction: Union[SortDirection, None] = SENTINEL,
        sort_by: Union[AgentSortBy, None] = SENTINEL,
        cursor: Union[str, None] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> Awaitable[GetAgentsPageResponseModel]:
        """
        Returns a list of your agents and their metadata.

        Parameters
        ----------
        page_size : typing.Optional[int]
            How many Agents to return at maximum. Can not exceed 100, defaults to 30.

        search : typing.Optional[str]
            Search by agents name.

        archived : typing.Optional[bool]
            Filter agents by archived status

        show_only_owned_agents : typing.Optional[bool]
            If set to true, the endpoint will omit any agents that were shared with you by someone else and include only the ones you own. Deprecated: use created_by_user_id instead.

        created_by_user_id : typing.Optional[str]
            Filter agents by creator user ID. When set, only agents created by this user are returned. Takes precedence over show_only_owned_agents. Use '@me' to refer to the authenticated user.

        tags : typing.Optional[typing.Sequence[str]]
            Filter agents by tag. Repeat the parameter to match any of several tags.

        sort_direction : typing.Optional[SortDirection]
            The direction to sort the results

        sort_by : typing.Optional[AgentSortBy]
            The field to sort the results by

        cursor : typing.Optional[str]
            Used for fetching next page. Cursor is returned in the response.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetAgentsPageResponseModel
            Successful Response

        Examples
        --------
        import asyncio

        from elevenlabs import AsyncElevenLabs
        from elevenlabs.environment import ElevenLabsEnvironment
        from elevenlabs.types import SortDirection, AgentSortBy

        client = AsyncElevenLabs(
            environment=ElevenLabsEnvironment.PRODUCTION,
        )


        async def main() -> None:
            await client.agents.list(
                page_size=30,
                search="search",
                archived=False,
                show_only_owned_agents=False,
                created_by_user_id="created_by_user_id",
                tags=[
                    "tags"
                ],
                sort_direction="asc",
                sort_by="name",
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
                        "search": search,
                        "archived": archived,
                        "show_only_owned_agents": show_only_owned_agents,
                        "created_by_user_id": created_by_user_id,
                        "tags": tags,
                        "sort_direction": sort_direction,
                        "sort_by": sort_by,
                        "cursor": cursor,
                    }.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )

    def duplicate(  # type: ignore[override]
        self,
        agent_id: str,
        *,
        name: Union[str, None] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> Awaitable[CreateAgentResponseModel]:
        """
        Create a new agent by duplicating an existing one. The new agent gets a copy of every unarchived branch of the source agent, each with the same name and description and starting from the latest version on that branch. The live traffic split is copied onto the new branches, with any share held by a branch that was not copied moved to main. Version history, drafts, archived branches, past traffic splits and experiments are not copied.

        Parameters
        ----------
        agent_id : str
            The id of an agent. This is returned on agent creation.

        name : typing.Optional[str]
            A name to make the agent easier to find

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CreateAgentResponseModel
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
            await client.agents.duplicate(
                agent_id="agent_3701k3ttaq12ewp8b7qv5rfyszkz",
            )


        asyncio.run(main())
        """
        return to_async(super().duplicate)(
            agent_id,
            **dict[str, Any](
                {k: v for k, v in {"name": name}.items() if v is not SENTINEL}
            ),
            request_options=request_options,
        )

    def run_tests(  # type: ignore[override]
        self,
        agent_id: str,
        *,
        tests: List[SingleTestRunRequestModel],
        name: Union[str, None] = SENTINEL,
        agent_config_override: Union[
            AdhocAgentConfigOverrideForTestRequestModel, None
        ] = SENTINEL,
        branch_id: Union[str, None] = SENTINEL,
        repeat_count: Optional[int] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> Awaitable[GetTestSuiteInvocationResponseModel]:
        """
        Run selected tests on the agent with provided configuration. If the agent configuration is provided, it will be used to override default agent configuration.

        Parameters
        ----------
        agent_id : str
            The id of an agent. This is returned on agent creation.

        tests : typing.Sequence[SingleTestRunRequestModel]
            List of tests to run on the agent

        name : typing.Optional[str]
            Optional name for the test invocation.

        agent_config_override : typing.Optional[AdhocAgentConfigOverrideForTestRequestModel]
            Configuration overrides to use for testing. If not provided, the agent's default configuration will be used.

        branch_id : typing.Optional[str]
            ID of the branch to run the tests on. If not provided, the tests will be run on the agent's main branch.

        repeat_count : typing.Optional[int]
            Number of times to run each test. When greater than 1, results are grouped and summarized.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetTestSuiteInvocationResponseModel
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
            await client.agents.run_tests(
                agent_id="agent_3701k3ttaq12ewp8b7qv5rfyszkz",
                tests=[
                    {
                        "test_id": "test_id"
                    }
                ],
                agent_config_override={
                    "conversation_config": {
                        "turn": {
                            "soft_timeout_config": {
                                "message": "Hhmmmm...yeah."
                            },
                            "noisy_environment_message": "Sorry, I am hearing other people around you. Could you move to a quiet place?"
                        },
                        "tts": {
                            "voice_id": "cjVigY5qzO86Huf0OWal"
                        },
                        "agent": {
                            "language": "en",
                            "prompt": {
                                "rag": {
                                    "max_vector_distance": 0.5,
                                    "max_documents_length": 50000,
                                    "max_retrieved_rag_chunks_count": 5
                                }
                            }
                        }
                    },
                    "platform_settings": {
                        "widget": {
                            "bg_color": "#ffffff",
                            "text_color": "#000000",
                            "btn_color": "#000000",
                            "btn_text_color": "#ffffff",
                            "border_color": "#e1e1e1",
                            "focus_color": "#000000"
                        }
                    }
                },
            )


        asyncio.run(main())
        """
        return to_async(super().run_tests)(
            agent_id,
            tests=tests,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "name": name,
                        "agent_config_override": agent_config_override,
                        "branch_id": branch_id,
                        "repeat_count": repeat_count,
                    }.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )

    def rag_index_overview(  # type: ignore[override]
        self, *, request_options: Optional[RequestOptions] = None
    ) -> Awaitable[RagIndexOverviewResponseModel]:
        """
        Provides total size and other information of RAG indexes used by knowledgebase documents

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        RagIndexOverviewResponseModel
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
            await client.agents.rag_index_overview()


        asyncio.run(main())
        """
        return to_async(super().rag_index_overview)(request_options=request_options)

    def get_document_rag_indexes(  # type: ignore[override]
        self, documentation_id: str, *, request_options: Optional[RequestOptions] = None
    ) -> Awaitable[RagDocumentIndexesResponseModel]:
        """
        Provides information about all RAG indexes of the specified knowledgebase document.

        Parameters
        ----------
        documentation_id : str
            The id of a document from the knowledge base. This is returned on document addition.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        RagDocumentIndexesResponseModel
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
            await client.agents.get_document_rag_indexes(
                documentation_id="21m00Tcm4TlvDq8ikWAM",
            )


        asyncio.run(main())
        """
        return to_async(super().get_document_rag_indexes)(
            documentation_id, request_options=request_options
        )

    def delete_document_rag_index(  # type: ignore[override]
        self,
        documentation_id: str,
        rag_index_id: str,
        *,
        request_options: Optional[RequestOptions] = None,
    ) -> Awaitable[RagDocumentIndexResponseModel]:
        """
        Delete RAG index for the knowledgebase document.

        Parameters
        ----------
        documentation_id : str
            The id of a document from the knowledge base. This is returned on document addition.

        rag_index_id : str
            The id of RAG index of document from the knowledge base.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        RagDocumentIndexResponseModel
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
            await client.agents.delete_document_rag_index(
                documentation_id="21m00Tcm4TlvDq8ikWAM",
                rag_index_id="21m00Tcm4TlvDq8ikWAM",
            )


        asyncio.run(main())
        """
        return to_async(super().delete_document_rag_index)(
            documentation_id, rag_index_id, request_options=request_options
        )

    @asynccontextmanager
    async def conversation(  # type: ignore[override]
        self, *, agent_id: str, request_options: Optional[RequestOptions] = None
    ) -> AsyncIterator["AsyncV1ConvaiConversationSocketClient"]:
        """
        Open a websocket connection to /v1/convai/conversation.
        """
        resolved_config = self._get_resolved_config(None, request_options)
        base_url = (
            self._resolve_base_url(resolved_config) or ElevenLabsEnvironment.DEFAULT.url
        )
        ws_url = websocket_url(base_url, "/v1/convai/conversation")

        ws_url = (
            Serializer(ws_url).add_channel_query("agent_id", agent_id).serialize().url
        )

        client_headers = merge_handshake_headers(
            (self._service_config or {}).get("additional_headers")
        )
        static_headers: dict[str, str] = {}
        for header in self._default_headers.get_headers():
            static_headers = merge_handshake_headers(
                static_headers, header.get_headers()
            )
        connect_headers = {}
        connect_headers.update((request_options or {}).get("additional_headers") or {})
        global_headers = {
            name: value
            for name, value in self._global_headers.items()
            if value is not None
        }
        identity_headers = {
            "X-Fern-Language": "Python",
            "X-Fern-Runtime": f"python/{_platform.python_version()}",
            "X-Fern-Platform": f"{_platform.system().lower()}/{_platform.release()}",
            "X-Fern-SDK-Name": "elevenlabs",
            "X-Fern-SDK-Version": "3.0.910",
            "User-Agent": "elevenlabs/3.0.910",
        }
        headers = merge_handshake_headers(
            identity_headers, global_headers, client_headers, static_headers
        )
        headers = merge_handshake_headers(headers, connect_headers)

        try:
            async with async_websocket_connect(ws_url, headers=headers) as protocol:
                yield AsyncV1ConvaiConversationSocketClient(websocket=protocol)
        except InvalidWebSocketUri as exc:
            raise ApiError(redact_url(str(exc))) from None
        except InvalidWebSocketStatus as exc:
            status_code = get_status_code(exc)
            if status_code == 401:
                raise ApiError(
                    status_code=status_code,
                    headers=dict(headers),
                    body="Websocket initialized with invalid credentials.",
                ) from exc
            raise ApiError(
                status_code=status_code,
                headers=dict(headers),
                body="Unexpected error when initializing websocket connection.",
            ) from exc


class AsyncRawAgentsClient:
    """
    Async raw-response client for AsyncAgentsClient.
    """

    def __init__(self, client: AsyncAgentsClient):
        self._client = client
        self._client_wrapper = client._client_wrapper

    async def create(
        self,
        *,
        conversation_config: ConversationalConfig,
        platform_settings: Union[AgentPlatformSettingsRequestModel, None] = SENTINEL,
        workflow: Optional[AgentWorkflowRequestModel] = SENTINEL,
        name: Union[str, None] = SENTINEL,
        tags: Union[List[str], None] = SENTINEL,
        enable_versioning: Union[bool, None] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[CreateAgentResponseModel]:
        data = await AsyncAgentsClient.create(
            self._client,
            conversation_config=conversation_config,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "platform_settings": platform_settings,
                        "workflow": workflow,
                        "name": name,
                        "tags": tags,
                        "enable_versioning": enable_versioning,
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
        *,
        version_id: Union[str, None] = SENTINEL,
        branch_id: Union[str, None] = SENTINEL,
        include_procedure_generated_workflow_elements: Union[bool, None] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[GetAgentResponseModel]:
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
        conversation_config: Optional[ConversationalConfig] = SENTINEL,
        platform_settings: Optional[AgentPlatformSettingsRequestModel] = SENTINEL,
        workflow: Optional[AgentWorkflowRequestModel] = SENTINEL,
        name: Union[str, None] = SENTINEL,
        tags: Union[List[str], None] = SENTINEL,
        version_description: Union[str, None] = SENTINEL,
        procedures: Union[Dict[str, ProcedureVersionRef], None] = SENTINEL,
        enable_versioning_if_not_enabled: Union[bool, None] = SENTINEL,
        branch_id: Union[str, None] = SENTINEL,
        include_procedure_generated_workflow_elements: Union[bool, None] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[GetAgentResponseModel]:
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
                        "enable_versioning_if_not_enabled": enable_versioning_if_not_enabled,
                        "branch_id": branch_id,
                        "include_procedure_generated_workflow_elements": include_procedure_generated_workflow_elements,
                    }.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)

    async def delete(
        self,
        agent_id: str,
        *,
        force: Union[bool, None] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[Union[None, None]]:
        data = await AsyncAgentsClient.delete(
            self._client,
            agent_id,
            **dict[str, Any](
                {k: v for k, v in {"force": force}.items() if v is not SENTINEL}
            ),
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)

    async def list(
        self,
        *,
        page_size: Union[int, None] = SENTINEL,
        search: Union[str, None] = SENTINEL,
        archived: Union[bool, None] = SENTINEL,
        show_only_owned_agents: Union[bool, None] = SENTINEL,
        created_by_user_id: Union[str, None] = SENTINEL,
        tags: Union[List[str], None] = SENTINEL,
        sort_direction: Union[SortDirection, None] = SENTINEL,
        sort_by: Union[AgentSortBy, None] = SENTINEL,
        cursor: Union[str, None] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[GetAgentsPageResponseModel]:
        data = await AsyncAgentsClient.list(
            self._client,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "page_size": page_size,
                        "search": search,
                        "archived": archived,
                        "show_only_owned_agents": show_only_owned_agents,
                        "created_by_user_id": created_by_user_id,
                        "tags": tags,
                        "sort_direction": sort_direction,
                        "sort_by": sort_by,
                        "cursor": cursor,
                    }.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)

    async def duplicate(
        self,
        agent_id: str,
        *,
        name: Union[str, None] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[CreateAgentResponseModel]:
        data = await AsyncAgentsClient.duplicate(
            self._client,
            agent_id,
            **dict[str, Any](
                {k: v for k, v in {"name": name}.items() if v is not SENTINEL}
            ),
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)

    async def run_tests(
        self,
        agent_id: str,
        *,
        tests: List[SingleTestRunRequestModel],
        name: Union[str, None] = SENTINEL,
        agent_config_override: Union[
            AdhocAgentConfigOverrideForTestRequestModel, None
        ] = SENTINEL,
        branch_id: Union[str, None] = SENTINEL,
        repeat_count: Optional[int] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[GetTestSuiteInvocationResponseModel]:
        data = await AsyncAgentsClient.run_tests(
            self._client,
            agent_id,
            tests=tests,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "name": name,
                        "agent_config_override": agent_config_override,
                        "branch_id": branch_id,
                        "repeat_count": repeat_count,
                    }.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)

    async def rag_index_overview(
        self, *, request_options: Optional[RequestOptions] = None
    ) -> HttpResponse[RagIndexOverviewResponseModel]:
        data = await AsyncAgentsClient.rag_index_overview(
            self._client, request_options=request_options
        )
        return HttpResponse(data=data, response=self._client._last_response)

    async def get_document_rag_indexes(
        self, documentation_id: str, *, request_options: Optional[RequestOptions] = None
    ) -> HttpResponse[RagDocumentIndexesResponseModel]:
        data = await AsyncAgentsClient.get_document_rag_indexes(
            self._client, documentation_id, request_options=request_options
        )
        return HttpResponse(data=data, response=self._client._last_response)

    async def delete_document_rag_index(
        self,
        documentation_id: str,
        rag_index_id: str,
        *,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[RagDocumentIndexResponseModel]:
        data = await AsyncAgentsClient.delete_document_rag_index(
            self._client,
            documentation_id,
            rag_index_id,
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)

    @asynccontextmanager
    async def conversation(
        self, *, agent_id: str, request_options: Optional[RequestOptions] = None
    ) -> AsyncIterator["AsyncV1ConvaiConversationSocketClient"]:
        """
        Open a websocket connection to /v1/convai/conversation, delegating to the client's connect.
        """
        async with self._client.conversation(
            agent_id=agent_id, request_options=request_options
        ) as socket:
            yield socket
