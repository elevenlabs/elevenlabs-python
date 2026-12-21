from typing import Any, Optional, cast as _typing_cast
from ..services.utils.validator import Validator
from ..services.utils.base_service import BaseService
from ..types.utils.cast_models import cast_models
from ..net.transport.serializer import Serializer
from ..net.sdk_config import SdkConfig
from ..net.environment.environment import ElevenLabsEnvironment
from ..core.request_options import RequestOptions
from ..services.async_.utils.to_async import to_async
from typing import Awaitable
from typing import Union
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from .receptionists.client import (
        ReceptionistsClient as _ReceptionistsClient,
        AsyncReceptionistsClient as _AsyncReceptionistsClient,
    )
    from .team.client import (
        TeamClient as _TeamClient,
        AsyncTeamClient as _AsyncTeamClient,
    )
    from .conversations.client import (
        ConversationsClient as _ConversationsClient,
        AsyncConversationsClient as _AsyncConversationsClient,
    )
    from .phone_numbers.client import (
        PhoneNumbersClient as _PhoneNumbersClient,
        AsyncPhoneNumbersClient as _AsyncPhoneNumbersClient,
    )
    from .assets.client import (
        AssetsClient as _AssetsClient,
        AsyncAssetsClient as _AsyncAssetsClient,
    )
    from .workspaces.client import (
        WorkspacesClient as _WorkspacesClient,
        AsyncWorkspacesClient as _AsyncWorkspacesClient,
    )
    from .services.client import (
        ServicesClient as _ServicesClient,
        AsyncServicesClient as _AsyncServicesClient,
    )
    from .products.client import (
        ProductsClient as _ProductsClient,
        AsyncProductsClient as _AsyncProductsClient,
    )
    from .staff.client import (
        StaffClient as _StaffClient,
        AsyncStaffClient as _AsyncStaffClient,
    )
    from .pronunciation_rules.client import (
        PronunciationRulesClient as _PronunciationRulesClient,
        AsyncPronunciationRulesClient as _AsyncPronunciationRulesClient,
    )
    from .holidays.client import (
        HolidaysClient as _HolidaysClient,
        AsyncHolidaysClient as _AsyncHolidaysClient,
    )
    from .locations.client import (
        LocationsClient as _LocationsClient,
        AsyncLocationsClient as _AsyncLocationsClient,
    )
    from .business_profile.client import (
        BusinessProfileClient as _BusinessProfileClient,
        AsyncBusinessProfileClient as _AsyncBusinessProfileClient,
    )
    from .knowledge_sources.client import (
        KnowledgeSourcesClient as _KnowledgeSourcesClient,
        AsyncKnowledgeSourcesClient as _AsyncKnowledgeSourcesClient,
    )
    from .subscriptions.client import (
        SubscriptionsClient as _SubscriptionsClient,
        AsyncSubscriptionsClient as _AsyncSubscriptionsClient,
    )
    from .tiers.client import (
        TiersClient as _TiersClient,
        AsyncTiersClient as _AsyncTiersClient,
    )
    from .email_branding.client import (
        EmailBrandingClient as _EmailBrandingClient,
        AsyncEmailBrandingClient as _AsyncEmailBrandingClient,
    )
    from .welcome_email.client import (
        WelcomeEmailClient as _WelcomeEmailClient,
        AsyncWelcomeEmailClient as _AsyncWelcomeEmailClient,
    )
    from .billing.client import (
        BillingClient as _BillingClient,
        AsyncBillingClient as _AsyncBillingClient,
    )
    from .bulk_operations.client import (
        BulkOperationsClient as _BulkOperationsClient,
        AsyncBulkOperationsClient as _AsyncBulkOperationsClient,
    )


class ReceptionClient(BaseService):
    """
    Fern-style resource client for ReceptionClient.
    Exposes this resource's endpoints and, when the resource has sub-resources, lazy
    accessors to its child clients (`client.<parent>.<child>.method(...)`).
    Inherits authentication, base-url and request handling from BaseService.
    """

    def __init__(self, *args, **kwargs):
        """Initialize the resource client, its child clients and method-level configs."""
        super().__init__(*args, **kwargs)
        self._raw_client = self.with_raw_response
        self._receptionists: Any = None
        self._team: Any = None
        self._conversations: Any = None
        self._phone_numbers: Any = None
        self._assets: Any = None
        self._workspaces: Any = None
        self._services: Any = None
        self._products: Any = None
        self._staff: Any = None
        self._pronunciation_rules: Any = None
        self._holidays: Any = None
        self._locations: Any = None
        self._business_profile: Any = None
        self._knowledge_sources: Any = None
        self._subscriptions: Any = None
        self._tiers: Any = None
        self._email_branding: Any = None
        self._welcome_email: Any = None
        self._billing: Any = None
        self._bulk_operations: Any = None

    @property
    def receptionists(self) -> "_ReceptionistsClient":
        """Lazily construct and return the receptionists sub-resource client."""
        if self._receptionists is None:
            from .receptionists.client import ReceptionistsClient

            _child = ReceptionistsClient(base_url=self.base_url)
            _child._default_headers = self._default_headers.copy()
            _child._global_headers = self._global_headers
            _child._timeout = self._timeout
            _child._service_config = self._service_config
            _child._update_request_handler()
            self._receptionists = _child
        return self._receptionists

    @property
    def team(self) -> "_TeamClient":
        """Lazily construct and return the team sub-resource client."""
        if self._team is None:
            from .team.client import TeamClient

            _child = TeamClient(base_url=self.base_url)
            _child._default_headers = self._default_headers.copy()
            _child._global_headers = self._global_headers
            _child._timeout = self._timeout
            _child._service_config = self._service_config
            _child._update_request_handler()
            self._team = _child
        return self._team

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
    def assets(self) -> "_AssetsClient":
        """Lazily construct and return the assets sub-resource client."""
        if self._assets is None:
            from .assets.client import AssetsClient

            _child = AssetsClient(base_url=self.base_url)
            _child._default_headers = self._default_headers.copy()
            _child._global_headers = self._global_headers
            _child._timeout = self._timeout
            _child._service_config = self._service_config
            _child._update_request_handler()
            self._assets = _child
        return self._assets

    @property
    def workspaces(self) -> "_WorkspacesClient":
        """Lazily construct and return the workspaces sub-resource client."""
        if self._workspaces is None:
            from .workspaces.client import WorkspacesClient

            _child = WorkspacesClient(base_url=self.base_url)
            _child._default_headers = self._default_headers.copy()
            _child._global_headers = self._global_headers
            _child._timeout = self._timeout
            _child._service_config = self._service_config
            _child._update_request_handler()
            self._workspaces = _child
        return self._workspaces

    @property
    def services(self) -> "_ServicesClient":
        """Lazily construct and return the services sub-resource client."""
        if self._services is None:
            from .services.client import ServicesClient

            _child = ServicesClient(base_url=self.base_url)
            _child._default_headers = self._default_headers.copy()
            _child._global_headers = self._global_headers
            _child._timeout = self._timeout
            _child._service_config = self._service_config
            _child._update_request_handler()
            self._services = _child
        return self._services

    @property
    def products(self) -> "_ProductsClient":
        """Lazily construct and return the products sub-resource client."""
        if self._products is None:
            from .products.client import ProductsClient

            _child = ProductsClient(base_url=self.base_url)
            _child._default_headers = self._default_headers.copy()
            _child._global_headers = self._global_headers
            _child._timeout = self._timeout
            _child._service_config = self._service_config
            _child._update_request_handler()
            self._products = _child
        return self._products

    @property
    def staff(self) -> "_StaffClient":
        """Lazily construct and return the staff sub-resource client."""
        if self._staff is None:
            from .staff.client import StaffClient

            _child = StaffClient(base_url=self.base_url)
            _child._default_headers = self._default_headers.copy()
            _child._global_headers = self._global_headers
            _child._timeout = self._timeout
            _child._service_config = self._service_config
            _child._update_request_handler()
            self._staff = _child
        return self._staff

    @property
    def pronunciation_rules(self) -> "_PronunciationRulesClient":
        """Lazily construct and return the pronunciation_rules sub-resource client."""
        if self._pronunciation_rules is None:
            from .pronunciation_rules.client import PronunciationRulesClient

            _child = PronunciationRulesClient(base_url=self.base_url)
            _child._default_headers = self._default_headers.copy()
            _child._global_headers = self._global_headers
            _child._timeout = self._timeout
            _child._service_config = self._service_config
            _child._update_request_handler()
            self._pronunciation_rules = _child
        return self._pronunciation_rules

    @property
    def holidays(self) -> "_HolidaysClient":
        """Lazily construct and return the holidays sub-resource client."""
        if self._holidays is None:
            from .holidays.client import HolidaysClient

            _child = HolidaysClient(base_url=self.base_url)
            _child._default_headers = self._default_headers.copy()
            _child._global_headers = self._global_headers
            _child._timeout = self._timeout
            _child._service_config = self._service_config
            _child._update_request_handler()
            self._holidays = _child
        return self._holidays

    @property
    def locations(self) -> "_LocationsClient":
        """Lazily construct and return the locations sub-resource client."""
        if self._locations is None:
            from .locations.client import LocationsClient

            _child = LocationsClient(base_url=self.base_url)
            _child._default_headers = self._default_headers.copy()
            _child._global_headers = self._global_headers
            _child._timeout = self._timeout
            _child._service_config = self._service_config
            _child._update_request_handler()
            self._locations = _child
        return self._locations

    @property
    def business_profile(self) -> "_BusinessProfileClient":
        """Lazily construct and return the business_profile sub-resource client."""
        if self._business_profile is None:
            from .business_profile.client import BusinessProfileClient

            _child = BusinessProfileClient(base_url=self.base_url)
            _child._default_headers = self._default_headers.copy()
            _child._global_headers = self._global_headers
            _child._timeout = self._timeout
            _child._service_config = self._service_config
            _child._update_request_handler()
            self._business_profile = _child
        return self._business_profile

    @property
    def knowledge_sources(self) -> "_KnowledgeSourcesClient":
        """Lazily construct and return the knowledge_sources sub-resource client."""
        if self._knowledge_sources is None:
            from .knowledge_sources.client import KnowledgeSourcesClient

            _child = KnowledgeSourcesClient(base_url=self.base_url)
            _child._default_headers = self._default_headers.copy()
            _child._global_headers = self._global_headers
            _child._timeout = self._timeout
            _child._service_config = self._service_config
            _child._update_request_handler()
            self._knowledge_sources = _child
        return self._knowledge_sources

    @property
    def subscriptions(self) -> "_SubscriptionsClient":
        """Lazily construct and return the subscriptions sub-resource client."""
        if self._subscriptions is None:
            from .subscriptions.client import SubscriptionsClient

            _child = SubscriptionsClient(base_url=self.base_url)
            _child._default_headers = self._default_headers.copy()
            _child._global_headers = self._global_headers
            _child._timeout = self._timeout
            _child._service_config = self._service_config
            _child._update_request_handler()
            self._subscriptions = _child
        return self._subscriptions

    @property
    def tiers(self) -> "_TiersClient":
        """Lazily construct and return the tiers sub-resource client."""
        if self._tiers is None:
            from .tiers.client import TiersClient

            _child = TiersClient(base_url=self.base_url)
            _child._default_headers = self._default_headers.copy()
            _child._global_headers = self._global_headers
            _child._timeout = self._timeout
            _child._service_config = self._service_config
            _child._update_request_handler()
            self._tiers = _child
        return self._tiers

    @property
    def email_branding(self) -> "_EmailBrandingClient":
        """Lazily construct and return the email_branding sub-resource client."""
        if self._email_branding is None:
            from .email_branding.client import EmailBrandingClient

            _child = EmailBrandingClient(base_url=self.base_url)
            _child._default_headers = self._default_headers.copy()
            _child._global_headers = self._global_headers
            _child._timeout = self._timeout
            _child._service_config = self._service_config
            _child._update_request_handler()
            self._email_branding = _child
        return self._email_branding

    @property
    def welcome_email(self) -> "_WelcomeEmailClient":
        """Lazily construct and return the welcome_email sub-resource client."""
        if self._welcome_email is None:
            from .welcome_email.client import WelcomeEmailClient

            _child = WelcomeEmailClient(base_url=self.base_url)
            _child._default_headers = self._default_headers.copy()
            _child._global_headers = self._global_headers
            _child._timeout = self._timeout
            _child._service_config = self._service_config
            _child._update_request_handler()
            self._welcome_email = _child
        return self._welcome_email

    @property
    def billing(self) -> "_BillingClient":
        """Lazily construct and return the billing sub-resource client."""
        if self._billing is None:
            from .billing.client import BillingClient

            _child = BillingClient(base_url=self.base_url)
            _child._default_headers = self._default_headers.copy()
            _child._global_headers = self._global_headers
            _child._timeout = self._timeout
            _child._service_config = self._service_config
            _child._update_request_handler()
            self._billing = _child
        return self._billing

    @property
    def bulk_operations(self) -> "_BulkOperationsClient":
        """Lazily construct and return the bulk_operations sub-resource client."""
        if self._bulk_operations is None:
            from .bulk_operations.client import BulkOperationsClient

            _child = BulkOperationsClient(base_url=self.base_url)
            _child._default_headers = self._default_headers.copy()
            _child._global_headers = self._global_headers
            _child._timeout = self._timeout
            _child._service_config = self._service_config
            _child._update_request_handler()
            self._bulk_operations = _child
        return self._bulk_operations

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
        if self._receptionists is not None:
            self._receptionists.set_base_url(base_url)
        if self._team is not None:
            self._team.set_base_url(base_url)
        if self._conversations is not None:
            self._conversations.set_base_url(base_url)
        if self._phone_numbers is not None:
            self._phone_numbers.set_base_url(base_url)
        if self._assets is not None:
            self._assets.set_base_url(base_url)
        if self._workspaces is not None:
            self._workspaces.set_base_url(base_url)
        if self._services is not None:
            self._services.set_base_url(base_url)
        if self._products is not None:
            self._products.set_base_url(base_url)
        if self._staff is not None:
            self._staff.set_base_url(base_url)
        if self._pronunciation_rules is not None:
            self._pronunciation_rules.set_base_url(base_url)
        if self._holidays is not None:
            self._holidays.set_base_url(base_url)
        if self._locations is not None:
            self._locations.set_base_url(base_url)
        if self._business_profile is not None:
            self._business_profile.set_base_url(base_url)
        if self._knowledge_sources is not None:
            self._knowledge_sources.set_base_url(base_url)
        if self._subscriptions is not None:
            self._subscriptions.set_base_url(base_url)
        if self._tiers is not None:
            self._tiers.set_base_url(base_url)
        if self._email_branding is not None:
            self._email_branding.set_base_url(base_url)
        if self._welcome_email is not None:
            self._welcome_email.set_base_url(base_url)
        if self._billing is not None:
            self._billing.set_base_url(base_url)
        if self._bulk_operations is not None:
            self._bulk_operations.set_base_url(base_url)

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
        if self._receptionists is not None:
            self._receptionists.set_config(config)
        if self._team is not None:
            self._team.set_config(config)
        if self._conversations is not None:
            self._conversations.set_config(config)
        if self._phone_numbers is not None:
            self._phone_numbers.set_config(config)
        if self._assets is not None:
            self._assets.set_config(config)
        if self._workspaces is not None:
            self._workspaces.set_config(config)
        if self._services is not None:
            self._services.set_config(config)
        if self._products is not None:
            self._products.set_config(config)
        if self._staff is not None:
            self._staff.set_config(config)
        if self._pronunciation_rules is not None:
            self._pronunciation_rules.set_config(config)
        if self._holidays is not None:
            self._holidays.set_config(config)
        if self._locations is not None:
            self._locations.set_config(config)
        if self._business_profile is not None:
            self._business_profile.set_config(config)
        if self._knowledge_sources is not None:
            self._knowledge_sources.set_config(config)
        if self._subscriptions is not None:
            self._subscriptions.set_config(config)
        if self._tiers is not None:
            self._tiers.set_config(config)
        if self._email_branding is not None:
            self._email_branding.set_config(config)
        if self._welcome_email is not None:
            self._welcome_email.set_config(config)
        if self._billing is not None:
            self._billing.set_config(config)
        if self._bulk_operations is not None:
            self._bulk_operations.set_config(config)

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
        if self._receptionists is not None:
            self._receptionists.set_timeout(timeout)
        if self._team is not None:
            self._team.set_timeout(timeout)
        if self._conversations is not None:
            self._conversations.set_timeout(timeout)
        if self._phone_numbers is not None:
            self._phone_numbers.set_timeout(timeout)
        if self._assets is not None:
            self._assets.set_timeout(timeout)
        if self._workspaces is not None:
            self._workspaces.set_timeout(timeout)
        if self._services is not None:
            self._services.set_timeout(timeout)
        if self._products is not None:
            self._products.set_timeout(timeout)
        if self._staff is not None:
            self._staff.set_timeout(timeout)
        if self._pronunciation_rules is not None:
            self._pronunciation_rules.set_timeout(timeout)
        if self._holidays is not None:
            self._holidays.set_timeout(timeout)
        if self._locations is not None:
            self._locations.set_timeout(timeout)
        if self._business_profile is not None:
            self._business_profile.set_timeout(timeout)
        if self._knowledge_sources is not None:
            self._knowledge_sources.set_timeout(timeout)
        if self._subscriptions is not None:
            self._subscriptions.set_timeout(timeout)
        if self._tiers is not None:
            self._tiers.set_timeout(timeout)
        if self._email_branding is not None:
            self._email_branding.set_timeout(timeout)
        if self._welcome_email is not None:
            self._welcome_email.set_timeout(timeout)
        if self._billing is not None:
            self._billing.set_timeout(timeout)
        if self._bulk_operations is not None:
            self._bulk_operations.set_timeout(timeout)

        return self

    @property
    def with_raw_response(self) -> "RawReceptionClient":
        """
        Returns a raw-response client whose methods mirror this resource but return
        ``HttpResponse[T]`` (parsed body plus the raw status code and headers) instead of
        the bare deserialized body.
        """
        return RawReceptionClient(self)


class RawReceptionClient:
    """
    Raw-response client for ReceptionClient.

    Each method delegates to the matching :class:`ReceptionClient` method and wraps the result in
    an ``HttpResponse[T]`` so callers can read ``.data`` alongside ``.status_code`` and
    ``.headers``.
    """

    def __init__(self, client: ReceptionClient):
        self._client = client
        self._client_wrapper = client._client_wrapper


class AsyncReceptionClient(ReceptionClient):
    """
    Async wrapper for ReceptionClient. Mirrors the sync client's endpoints (awaitable) and, for a
    resource with sub-resources, its lazy child accessors (returning the async child clients).
    """

    @property
    def receptionists(self) -> "_AsyncReceptionistsClient":
        """Lazily construct and return the async receptionists sub-resource client."""
        if self._receptionists is None:
            from .receptionists.client import AsyncReceptionistsClient

            _child = AsyncReceptionistsClient(base_url=self.base_url)
            _child._default_headers = self._default_headers.copy()
            _child._global_headers = self._global_headers
            _child._timeout = self._timeout
            _child._service_config = self._service_config
            _child._update_request_handler()
            self._receptionists = _child
        return self._receptionists

    @property
    def team(self) -> "_AsyncTeamClient":
        """Lazily construct and return the async team sub-resource client."""
        if self._team is None:
            from .team.client import AsyncTeamClient

            _child = AsyncTeamClient(base_url=self.base_url)
            _child._default_headers = self._default_headers.copy()
            _child._global_headers = self._global_headers
            _child._timeout = self._timeout
            _child._service_config = self._service_config
            _child._update_request_handler()
            self._team = _child
        return self._team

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
    def assets(self) -> "_AsyncAssetsClient":
        """Lazily construct and return the async assets sub-resource client."""
        if self._assets is None:
            from .assets.client import AsyncAssetsClient

            _child = AsyncAssetsClient(base_url=self.base_url)
            _child._default_headers = self._default_headers.copy()
            _child._global_headers = self._global_headers
            _child._timeout = self._timeout
            _child._service_config = self._service_config
            _child._update_request_handler()
            self._assets = _child
        return self._assets

    @property
    def workspaces(self) -> "_AsyncWorkspacesClient":
        """Lazily construct and return the async workspaces sub-resource client."""
        if self._workspaces is None:
            from .workspaces.client import AsyncWorkspacesClient

            _child = AsyncWorkspacesClient(base_url=self.base_url)
            _child._default_headers = self._default_headers.copy()
            _child._global_headers = self._global_headers
            _child._timeout = self._timeout
            _child._service_config = self._service_config
            _child._update_request_handler()
            self._workspaces = _child
        return self._workspaces

    @property
    def services(self) -> "_AsyncServicesClient":
        """Lazily construct and return the async services sub-resource client."""
        if self._services is None:
            from .services.client import AsyncServicesClient

            _child = AsyncServicesClient(base_url=self.base_url)
            _child._default_headers = self._default_headers.copy()
            _child._global_headers = self._global_headers
            _child._timeout = self._timeout
            _child._service_config = self._service_config
            _child._update_request_handler()
            self._services = _child
        return self._services

    @property
    def products(self) -> "_AsyncProductsClient":
        """Lazily construct and return the async products sub-resource client."""
        if self._products is None:
            from .products.client import AsyncProductsClient

            _child = AsyncProductsClient(base_url=self.base_url)
            _child._default_headers = self._default_headers.copy()
            _child._global_headers = self._global_headers
            _child._timeout = self._timeout
            _child._service_config = self._service_config
            _child._update_request_handler()
            self._products = _child
        return self._products

    @property
    def staff(self) -> "_AsyncStaffClient":
        """Lazily construct and return the async staff sub-resource client."""
        if self._staff is None:
            from .staff.client import AsyncStaffClient

            _child = AsyncStaffClient(base_url=self.base_url)
            _child._default_headers = self._default_headers.copy()
            _child._global_headers = self._global_headers
            _child._timeout = self._timeout
            _child._service_config = self._service_config
            _child._update_request_handler()
            self._staff = _child
        return self._staff

    @property
    def pronunciation_rules(self) -> "_AsyncPronunciationRulesClient":
        """Lazily construct and return the async pronunciation_rules sub-resource client."""
        if self._pronunciation_rules is None:
            from .pronunciation_rules.client import AsyncPronunciationRulesClient

            _child = AsyncPronunciationRulesClient(base_url=self.base_url)
            _child._default_headers = self._default_headers.copy()
            _child._global_headers = self._global_headers
            _child._timeout = self._timeout
            _child._service_config = self._service_config
            _child._update_request_handler()
            self._pronunciation_rules = _child
        return self._pronunciation_rules

    @property
    def holidays(self) -> "_AsyncHolidaysClient":
        """Lazily construct and return the async holidays sub-resource client."""
        if self._holidays is None:
            from .holidays.client import AsyncHolidaysClient

            _child = AsyncHolidaysClient(base_url=self.base_url)
            _child._default_headers = self._default_headers.copy()
            _child._global_headers = self._global_headers
            _child._timeout = self._timeout
            _child._service_config = self._service_config
            _child._update_request_handler()
            self._holidays = _child
        return self._holidays

    @property
    def locations(self) -> "_AsyncLocationsClient":
        """Lazily construct and return the async locations sub-resource client."""
        if self._locations is None:
            from .locations.client import AsyncLocationsClient

            _child = AsyncLocationsClient(base_url=self.base_url)
            _child._default_headers = self._default_headers.copy()
            _child._global_headers = self._global_headers
            _child._timeout = self._timeout
            _child._service_config = self._service_config
            _child._update_request_handler()
            self._locations = _child
        return self._locations

    @property
    def business_profile(self) -> "_AsyncBusinessProfileClient":
        """Lazily construct and return the async business_profile sub-resource client."""
        if self._business_profile is None:
            from .business_profile.client import AsyncBusinessProfileClient

            _child = AsyncBusinessProfileClient(base_url=self.base_url)
            _child._default_headers = self._default_headers.copy()
            _child._global_headers = self._global_headers
            _child._timeout = self._timeout
            _child._service_config = self._service_config
            _child._update_request_handler()
            self._business_profile = _child
        return self._business_profile

    @property
    def knowledge_sources(self) -> "_AsyncKnowledgeSourcesClient":
        """Lazily construct and return the async knowledge_sources sub-resource client."""
        if self._knowledge_sources is None:
            from .knowledge_sources.client import AsyncKnowledgeSourcesClient

            _child = AsyncKnowledgeSourcesClient(base_url=self.base_url)
            _child._default_headers = self._default_headers.copy()
            _child._global_headers = self._global_headers
            _child._timeout = self._timeout
            _child._service_config = self._service_config
            _child._update_request_handler()
            self._knowledge_sources = _child
        return self._knowledge_sources

    @property
    def subscriptions(self) -> "_AsyncSubscriptionsClient":
        """Lazily construct and return the async subscriptions sub-resource client."""
        if self._subscriptions is None:
            from .subscriptions.client import AsyncSubscriptionsClient

            _child = AsyncSubscriptionsClient(base_url=self.base_url)
            _child._default_headers = self._default_headers.copy()
            _child._global_headers = self._global_headers
            _child._timeout = self._timeout
            _child._service_config = self._service_config
            _child._update_request_handler()
            self._subscriptions = _child
        return self._subscriptions

    @property
    def tiers(self) -> "_AsyncTiersClient":
        """Lazily construct and return the async tiers sub-resource client."""
        if self._tiers is None:
            from .tiers.client import AsyncTiersClient

            _child = AsyncTiersClient(base_url=self.base_url)
            _child._default_headers = self._default_headers.copy()
            _child._global_headers = self._global_headers
            _child._timeout = self._timeout
            _child._service_config = self._service_config
            _child._update_request_handler()
            self._tiers = _child
        return self._tiers

    @property
    def email_branding(self) -> "_AsyncEmailBrandingClient":
        """Lazily construct and return the async email_branding sub-resource client."""
        if self._email_branding is None:
            from .email_branding.client import AsyncEmailBrandingClient

            _child = AsyncEmailBrandingClient(base_url=self.base_url)
            _child._default_headers = self._default_headers.copy()
            _child._global_headers = self._global_headers
            _child._timeout = self._timeout
            _child._service_config = self._service_config
            _child._update_request_handler()
            self._email_branding = _child
        return self._email_branding

    @property
    def welcome_email(self) -> "_AsyncWelcomeEmailClient":
        """Lazily construct and return the async welcome_email sub-resource client."""
        if self._welcome_email is None:
            from .welcome_email.client import AsyncWelcomeEmailClient

            _child = AsyncWelcomeEmailClient(base_url=self.base_url)
            _child._default_headers = self._default_headers.copy()
            _child._global_headers = self._global_headers
            _child._timeout = self._timeout
            _child._service_config = self._service_config
            _child._update_request_handler()
            self._welcome_email = _child
        return self._welcome_email

    @property
    def billing(self) -> "_AsyncBillingClient":
        """Lazily construct and return the async billing sub-resource client."""
        if self._billing is None:
            from .billing.client import AsyncBillingClient

            _child = AsyncBillingClient(base_url=self.base_url)
            _child._default_headers = self._default_headers.copy()
            _child._global_headers = self._global_headers
            _child._timeout = self._timeout
            _child._service_config = self._service_config
            _child._update_request_handler()
            self._billing = _child
        return self._billing

    @property
    def bulk_operations(self) -> "_AsyncBulkOperationsClient":
        """Lazily construct and return the async bulk_operations sub-resource client."""
        if self._bulk_operations is None:
            from .bulk_operations.client import AsyncBulkOperationsClient

            _child = AsyncBulkOperationsClient(base_url=self.base_url)
            _child._default_headers = self._default_headers.copy()
            _child._global_headers = self._global_headers
            _child._timeout = self._timeout
            _child._service_config = self._service_config
            _child._update_request_handler()
            self._bulk_operations = _child
        return self._bulk_operations

    @property
    def with_raw_response(self) -> "AsyncRawReceptionClient":  # type: ignore[override]
        """
        Returns an async raw-response client whose methods mirror this resource but return
        ``HttpResponse[T]`` (parsed body plus the raw status code and headers).
        """
        return AsyncRawReceptionClient(self)


class AsyncRawReceptionClient:
    """
    Async raw-response client for AsyncReceptionClient.
    """

    def __init__(self, client: AsyncReceptionClient):
        self._client = client
        self._client_wrapper = client._client_wrapper
