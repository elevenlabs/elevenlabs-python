from typing import Any, Optional, cast as _typing_cast, Dict, List, Union
from ...services.utils.validator import Validator
from ...services.utils.base_service import BaseService
from ...types.utils.sentinel import SENTINEL
from ...types.utils.cast_models import cast_models
from ...types.utils.base_model import construct_lenient
from ...types.utils.base_model import build_request_model
from ...types import (
    HttpValidationError,
    ProvisionResellerWorkspaceResponse,
    ProvisionResellerWorkspaceSubscription,
    ReceptionProvisionResellerWorkspaceRequest,
    ReceptionVertical,
    ResellerWorkspaceOnboardingResponse,
    ResellerWorkspaceSoftDeleteResponse,
    ResellerWorkspaceSort,
    ResellerWorkspacesResponse,
    ResellerWorkspaceSummary,
    TeamInviteRequest,
    UpdateResellerWorkspaceRequest,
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
    from .usage.client import (
        UsageClient as _UsageClient,
        AsyncUsageClient as _AsyncUsageClient,
    )
    from .billing_periods.client import (
        BillingPeriodsClient as _BillingPeriodsClient,
        AsyncBillingPeriodsClient as _AsyncBillingPeriodsClient,
    )
    from .team.client import (
        TeamClient as _TeamClient,
        AsyncTeamClient as _AsyncTeamClient,
    )


class WorkspacesClient(BaseService):
    """
    Fern-style resource client for WorkspacesClient.
    Exposes this resource's endpoints and, when the resource has sub-resources, lazy
    accessors to its child clients (`client.<parent>.<child>.method(...)`).
    Inherits authentication, base-url and request handling from BaseService.
    """

    def __init__(self, *args, **kwargs):
        """Initialize the resource client, its child clients and method-level configs."""
        super().__init__(*args, **kwargs)
        self._raw_client = self.with_raw_response
        self._usage: Any = None
        self._billing_periods: Any = None
        self._team: Any = None
        self._list_config: SdkConfig = {}
        self._create_config: SdkConfig = {}
        self._update_config: SdkConfig = {}
        self._delete_config: SdkConfig = {}
        self._complete_onboarding_config: SdkConfig = {}

    @property
    def usage(self) -> "_UsageClient":
        """Lazily construct and return the usage sub-resource client."""
        if self._usage is None:
            from .usage.client import UsageClient

            _child = UsageClient(base_url=self.base_url)
            _child._default_headers = self._default_headers.copy()
            _child._global_headers = self._global_headers
            _child._timeout = self._timeout
            _child._service_config = self._service_config
            _child._update_request_handler()
            self._usage = _child
        return self._usage

    @property
    def billing_periods(self) -> "_BillingPeriodsClient":
        """Lazily construct and return the billing_periods sub-resource client."""
        if self._billing_periods is None:
            from .billing_periods.client import BillingPeriodsClient

            _child = BillingPeriodsClient(base_url=self.base_url)
            _child._default_headers = self._default_headers.copy()
            _child._global_headers = self._global_headers
            _child._timeout = self._timeout
            _child._service_config = self._service_config
            _child._update_request_handler()
            self._billing_periods = _child
        return self._billing_periods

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
        if self._usage is not None:
            self._usage.set_base_url(base_url)
        if self._billing_periods is not None:
            self._billing_periods.set_base_url(base_url)
        if self._team is not None:
            self._team.set_base_url(base_url)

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
        if self._usage is not None:
            self._usage.set_config(config)
        if self._billing_periods is not None:
            self._billing_periods.set_config(config)
        if self._team is not None:
            self._team.set_config(config)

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
        if self._usage is not None:
            self._usage.set_timeout(timeout)
        if self._billing_periods is not None:
            self._billing_periods.set_timeout(timeout)
        if self._team is not None:
            self._team.set_timeout(timeout)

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

    def set_complete_onboarding_config(self, config: SdkConfig):
        """
        Sets method-level configuration for complete_onboarding.

        :param SdkConfig config: Configuration dictionary to override service-level defaults.
        :return: The service instance for method chaining.
        """
        self._complete_onboarding_config = config
        return self

    @property
    def with_raw_response(self) -> "RawWorkspacesClient":
        """
        Returns a raw-response client whose methods mirror this resource but return
        ``HttpResponse[T]`` (parsed body plus the raw status code and headers) instead of
        the bare deserialized body.
        """
        return RawWorkspacesClient(self)

    @cast_models
    def list(
        self,
        *,
        cursor: Union[str, None] = SENTINEL,
        page_size: Union[int, None] = SENTINEL,
        search: Union[str, None] = SENTINEL,
        sort: Union[ResellerWorkspaceSort, None] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> ResellerWorkspacesResponse:
        """
        List workspaces attributed to the caller's reseller, with cursor-based pagination

        Parameters
        ----------
        cursor : typing.Optional[str]
            Pagination cursor from previous response

        page_size : typing.Optional[int]
            Number of workspaces per page

        search : typing.Optional[str]
            Case-insensitive substring of the business name

        sort : typing.Optional[ResellerWorkspaceSort]
            Order of the workspaces, newest first by default

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ResellerWorkspacesResponse
            Successful Response

        Examples
        --------
        from elevenlabs import ElevenLabs
        from elevenlabs.environment import ElevenLabsEnvironment
        from elevenlabs.types import ResellerWorkspaceSort

        client = ElevenLabs(
            environment=ElevenLabsEnvironment.PRODUCTION,
        )
        client.reception.workspaces.list(
            cursor="cursor",
            page_size=50,
            search="search",
            sort="newest",
        )
        """

        Validator(str).is_optional().is_nullable().validate(cursor, "cursor")
        Validator(int).is_optional().is_nullable().validate(page_size, "page_size")
        Validator(str).is_optional().is_nullable().validate(search, "search")
        Validator(ResellerWorkspaceSort).is_optional().is_nullable().validate(
            sort, "sort"
        )

        resolved_config = self._get_resolved_config(self._list_config, request_options)

        serialized_request = (
            Serializer(
                f"{self._resolve_base_url(resolved_config) or ElevenLabsEnvironment.DEFAULT.url}/v1/reception/reseller/workspaces",
                [],
                resolved_config,
            )
            .add_header("xi-api-key", self._global_headers.get("xi-api-key"))
            .add_query("cursor", cursor)
            .add_query("page_size", page_size)
            .add_query("search", search)
            .add_query("sort", sort)
            .serialize()
            .set_method("GET")
        )

        response, status, _ = self.send_request(serialized_request)
        return _typing_cast(
            ResellerWorkspacesResponse,
            (
                None
                if response in (b"", "")
                else (
                    ResellerWorkspacesResponse.model_validate(response)
                    if should_validate_response(resolved_config)
                    else construct_lenient(ResellerWorkspacesResponse, response)
                )
            ),
        )

    @cast_models
    def create(
        self,
        *,
        business_name: str,
        vertical: Union[ReceptionVertical, None] = SENTINEL,
        business_country: Union[str, None] = SENTINEL,
        language: Union[str, None] = SENTINEL,
        template_id: Union[str, None] = SENTINEL,
        charge_customer: Optional[bool] = SENTINEL,
        subscription: Union[ProvisionResellerWorkspaceSubscription, None] = SENTINEL,
        phone_number: Union[str, None] = SENTINEL,
        members: Optional[List[TeamInviteRequest]] = SENTINEL,
        complete_onboarding: Optional[bool] = SENTINEL,
        metadata: Optional[Dict[str, str]] = SENTINEL,
        idempotency_key: Union[str, None] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> ProvisionResellerWorkspaceResponse:
        """
        Create a workspace for one of your customers, optionally with a tier, a phone number and team invites.

        Parameters
        ----------
        business_name : str

        vertical : typing.Optional[ReceptionVertical]
            The business's vertical, used with `complete_onboarding`. Without it, onboarding picks the vertical as usual.

        business_country : typing.Optional[str]
            The country the business starts in, as a two-letter ISO 3166-1 code (`GB` for the United Kingdom, not `UK`). For a country Reception has a language for, the receptionist starts in its most common one unless `language` is given, and the business's own prices use the country's currency. A `phone_number` has to be from this country. The owner can change it in sign-up.

        language : typing.Optional[str]
            The language the receptionist starts in, as one of Reception's language codes, such as `fr`, or `pt-br` for Brazilian Portuguese; not a locale like `fr-CA` or a name like `French`. Needs `business_country`. A language set by your default template takes precedence.

        template_id : typing.Optional[str]
            The template the receptionist starts from, used with `complete_onboarding`. It must be one businesses can choose, for the business's vertical or `other`. Without it, the receptionist starts from your default for the vertical.

        charge_customer : typing.Optional[bool]
            Bill the workspace's own customer instead of the reseller: it checks out and sees its billing itself, and the reseller earns a commission. Only for a reseller on standard billing.

        subscription : typing.Optional[ProvisionResellerWorkspaceSubscription]
            Paid tier to subscribe to. Omitted leaves the workspace with no subscription.

        phone_number : typing.Optional[str]
            A free number from the reseller's phone pool, reserved for the workspace until onboarding binds it to the receptionist.

        members : typing.Optional[typing.Sequence[TeamInviteRequest]]
            People to invite once the workspace exists, capped by the tier's team size. Best-effort: each outcome is in `member_results`.

        complete_onboarding : typing.Optional[bool]
            Finish setup right away, as `POST /v1/reception/reseller/workspaces/{workspace_id}/complete-onboarding` does. Best-effort: `onboarding_completed_at_unix` stays null on failure, and that call can be retried.

        metadata : typing.Optional[typing.Dict[str, str]]
            Your own key-value pairs for the workspace, such as your customer or contract id. Up to 20 keys of up to 40 characters, without `.` or `$`, and values of up to 500 characters. Not shown to the workspace's members.

        idempotency_key : typing.Optional[str]
            Client-generated key that makes a retry safe. The same key and body within 24 hours returns the first result without running again. While that first request is still running, a retry gets 409 `idempotency_key_in_progress`; a different body with the same key gets 400 `idempotency_key_reused`. A request that fails is not saved, so it can be retried with the same key.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ProvisionResellerWorkspaceResponse
            Successful Response

        Examples
        --------
        from elevenlabs import ElevenLabs
        from elevenlabs.environment import ElevenLabsEnvironment

        client = ElevenLabs(
            environment=ElevenLabsEnvironment.PRODUCTION,
        )
        client.reception.workspaces.create(
            business_name="business_name",
            members=[
                {
                    "email": "sam@example.com"
                }
            ],
        )
        """

        resolved_config = self._get_resolved_config(
            self._create_config, request_options
        )

        request_body = build_request_model(
            ReceptionProvisionResellerWorkspaceRequest,
            business_name=business_name,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "vertical": vertical,
                        "business_country": business_country,
                        "language": language,
                        "template_id": template_id,
                        "charge_customer": charge_customer,
                        "subscription": subscription,
                        "phone_number": phone_number,
                        "members": members,
                        "complete_onboarding": complete_onboarding,
                        "metadata": metadata,
                        "idempotency_key": idempotency_key,
                    }.items()
                    if v is not SENTINEL
                }
            ),
        )
        Validator(ReceptionProvisionResellerWorkspaceRequest).validate(
            request_body, "request_body"
        )
        serialized_request = (
            Serializer(
                f"{self._resolve_base_url(resolved_config) or ElevenLabsEnvironment.DEFAULT.url}/v1/reception/reseller/workspaces",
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
            ProvisionResellerWorkspaceResponse,
            (
                None
                if response in (b"", "")
                else (
                    ProvisionResellerWorkspaceResponse.model_validate(response)
                    if should_validate_response(resolved_config)
                    else construct_lenient(ProvisionResellerWorkspaceResponse, response)
                )
            ),
        )

    @cast_models
    def update(
        self,
        workspace_id: str,
        *,
        metadata: Optional[Dict[str, str]] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> ResellerWorkspaceSummary:
        """
        Update a customer workspace. Only the fields sent are changed.

        Parameters
        ----------
        workspace_id : str
            ID of the customer workspace. Returned when you provision one; list them with `GET /v1/reception/reseller/workspaces`.

        metadata : typing.Optional[typing.Dict[str, str]]
            Replaces the workspace's whole metadata map; send `{}` to clear it. Omitted leaves it unchanged.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ResellerWorkspaceSummary
            Successful Response

        Examples
        --------
        from elevenlabs import ElevenLabs
        from elevenlabs.environment import ElevenLabsEnvironment

        client = ElevenLabs(
            environment=ElevenLabsEnvironment.PRODUCTION,
        )
        client.reception.workspaces.update(
            workspace_id="3f2c9a7e1b4d4c8e9a6f0b2d5e7c1a93",
        )
        """

        Validator(str).validate(workspace_id, "workspace_id")

        resolved_config = self._get_resolved_config(
            self._update_config, request_options
        )

        request_body = build_request_model(
            UpdateResellerWorkspaceRequest,
            **dict[str, Any](
                {k: v for k, v in {"metadata": metadata}.items() if v is not SENTINEL}
            ),
        )
        Validator(UpdateResellerWorkspaceRequest).validate(request_body, "request_body")
        serialized_request = (
            Serializer(
                f"{self._resolve_base_url(resolved_config) or ElevenLabsEnvironment.DEFAULT.url}/v1/reception/reseller/workspaces/{{workspace_id}}",
                [],
                resolved_config,
            )
            .add_header("xi-api-key", self._global_headers.get("xi-api-key"))
            .add_path("workspace_id", workspace_id)
            .serialize()
            .set_method("PATCH")
            .set_body(request_body)
        )

        response, status, _ = self.send_request(serialized_request)
        return _typing_cast(
            ResellerWorkspaceSummary,
            (
                None
                if response in (b"", "")
                else (
                    ResellerWorkspaceSummary.model_validate(response)
                    if should_validate_response(resolved_config)
                    else construct_lenient(ResellerWorkspaceSummary, response)
                )
            ),
        )

    @cast_models
    def delete(
        self, workspace_id: str, *, request_options: Optional[RequestOptions] = None
    ) -> ResellerWorkspaceSoftDeleteResponse:
        """
        Delete the workspace's Reception data, unassign its phone numbers, remove it from the reseller's workspace list, and block its members from Reception. Keeps its workspace identity records. Standard billing requires the workspace's subscription to end first.

        Parameters
        ----------
        workspace_id : str
            ID of the customer workspace. Returned when you provision one; list them with `GET /v1/reception/reseller/workspaces`.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ResellerWorkspaceSoftDeleteResponse
            Successful Response

        Examples
        --------
        from elevenlabs import ElevenLabs
        from elevenlabs.environment import ElevenLabsEnvironment

        client = ElevenLabs(
            environment=ElevenLabsEnvironment.PRODUCTION,
        )
        client.reception.workspaces.delete(
            workspace_id="3f2c9a7e1b4d4c8e9a6f0b2d5e7c1a93",
        )
        """

        Validator(str).validate(workspace_id, "workspace_id")

        resolved_config = self._get_resolved_config(
            self._delete_config, request_options
        )

        serialized_request = (
            Serializer(
                f"{self._resolve_base_url(resolved_config) or ElevenLabsEnvironment.DEFAULT.url}/v1/reception/reseller/workspaces/{{workspace_id}}",
                [],
                resolved_config,
            )
            .add_header("xi-api-key", self._global_headers.get("xi-api-key"))
            .add_path("workspace_id", workspace_id)
            .serialize()
            .set_method("DELETE")
        )

        response, status, _ = self.send_request(serialized_request)
        return _typing_cast(
            ResellerWorkspaceSoftDeleteResponse,
            (
                None
                if response in (b"", "")
                else (
                    ResellerWorkspaceSoftDeleteResponse.model_validate(response)
                    if should_validate_response(resolved_config)
                    else construct_lenient(
                        ResellerWorkspaceSoftDeleteResponse, response
                    )
                )
            ),
        )

    @cast_models
    def complete_onboarding(
        self, workspace_id: str, *, request_options: Optional[RequestOptions] = None
    ) -> ResellerWorkspaceOnboardingResponse:
        """
        Finish setting up the workspace: create its receptionist and assistant from the business profile, reusing a receptionist from a setup already started, and connect your phone number, if you supply one. Safe to retry.

        Parameters
        ----------
        workspace_id : str
            ID of the customer workspace. Returned when you provision one; list them with `GET /v1/reception/reseller/workspaces`.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ResellerWorkspaceOnboardingResponse
            Successful Response

        Examples
        --------
        from elevenlabs import ElevenLabs
        from elevenlabs.environment import ElevenLabsEnvironment

        client = ElevenLabs(
            environment=ElevenLabsEnvironment.PRODUCTION,
        )
        client.reception.workspaces.complete_onboarding(
            workspace_id="3f2c9a7e1b4d4c8e9a6f0b2d5e7c1a93",
        )
        """

        Validator(str).validate(workspace_id, "workspace_id")

        resolved_config = self._get_resolved_config(
            self._complete_onboarding_config, request_options
        )

        serialized_request = (
            Serializer(
                f"{self._resolve_base_url(resolved_config) or ElevenLabsEnvironment.DEFAULT.url}/v1/reception/reseller/workspaces/{{workspace_id}}/complete-onboarding",
                [],
                resolved_config,
            )
            .add_header("xi-api-key", self._global_headers.get("xi-api-key"))
            .add_path("workspace_id", workspace_id)
            .serialize()
            .set_method("POST")
        )

        response, status, _ = self.send_request(serialized_request)
        return _typing_cast(
            ResellerWorkspaceOnboardingResponse,
            (
                None
                if response in (b"", "")
                else (
                    ResellerWorkspaceOnboardingResponse.model_validate(response)
                    if should_validate_response(resolved_config)
                    else construct_lenient(
                        ResellerWorkspaceOnboardingResponse, response
                    )
                )
            ),
        )


class RawWorkspacesClient:
    """
    Raw-response client for WorkspacesClient.

    Each method delegates to the matching :class:`WorkspacesClient` method and wraps the result in
    an ``HttpResponse[T]`` so callers can read ``.data`` alongside ``.status_code`` and
    ``.headers``.
    """

    def __init__(self, client: WorkspacesClient):
        self._client = client
        self._client_wrapper = client._client_wrapper

    def list(
        self,
        *,
        cursor: Union[str, None] = SENTINEL,
        page_size: Union[int, None] = SENTINEL,
        search: Union[str, None] = SENTINEL,
        sort: Union[ResellerWorkspaceSort, None] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[ResellerWorkspacesResponse]:
        data = WorkspacesClient.list(
            self._client,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "cursor": cursor,
                        "page_size": page_size,
                        "search": search,
                        "sort": sort,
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
        business_name: str,
        vertical: Union[ReceptionVertical, None] = SENTINEL,
        business_country: Union[str, None] = SENTINEL,
        language: Union[str, None] = SENTINEL,
        template_id: Union[str, None] = SENTINEL,
        charge_customer: Optional[bool] = SENTINEL,
        subscription: Union[ProvisionResellerWorkspaceSubscription, None] = SENTINEL,
        phone_number: Union[str, None] = SENTINEL,
        members: Optional[List[TeamInviteRequest]] = SENTINEL,
        complete_onboarding: Optional[bool] = SENTINEL,
        metadata: Optional[Dict[str, str]] = SENTINEL,
        idempotency_key: Union[str, None] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[ProvisionResellerWorkspaceResponse]:
        data = WorkspacesClient.create(
            self._client,
            business_name=business_name,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "vertical": vertical,
                        "business_country": business_country,
                        "language": language,
                        "template_id": template_id,
                        "charge_customer": charge_customer,
                        "subscription": subscription,
                        "phone_number": phone_number,
                        "members": members,
                        "complete_onboarding": complete_onboarding,
                        "metadata": metadata,
                        "idempotency_key": idempotency_key,
                    }.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)

    def update(
        self,
        workspace_id: str,
        *,
        metadata: Optional[Dict[str, str]] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[ResellerWorkspaceSummary]:
        data = WorkspacesClient.update(
            self._client,
            workspace_id,
            **dict[str, Any](
                {k: v for k, v in {"metadata": metadata}.items() if v is not SENTINEL}
            ),
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)

    def delete(
        self, workspace_id: str, *, request_options: Optional[RequestOptions] = None
    ) -> HttpResponse[ResellerWorkspaceSoftDeleteResponse]:
        data = WorkspacesClient.delete(
            self._client, workspace_id, request_options=request_options
        )
        return HttpResponse(data=data, response=self._client._last_response)

    def complete_onboarding(
        self, workspace_id: str, *, request_options: Optional[RequestOptions] = None
    ) -> HttpResponse[ResellerWorkspaceOnboardingResponse]:
        data = WorkspacesClient.complete_onboarding(
            self._client, workspace_id, request_options=request_options
        )
        return HttpResponse(data=data, response=self._client._last_response)


class AsyncWorkspacesClient(WorkspacesClient):
    """
    Async wrapper for WorkspacesClient. Mirrors the sync client's endpoints (awaitable) and, for a
    resource with sub-resources, its lazy child accessors (returning the async child clients).
    """

    @property
    def usage(self) -> "_AsyncUsageClient":
        """Lazily construct and return the async usage sub-resource client."""
        if self._usage is None:
            from .usage.client import AsyncUsageClient

            _child = AsyncUsageClient(base_url=self.base_url)
            _child._default_headers = self._default_headers.copy()
            _child._global_headers = self._global_headers
            _child._timeout = self._timeout
            _child._service_config = self._service_config
            _child._update_request_handler()
            self._usage = _child
        return self._usage

    @property
    def billing_periods(self) -> "_AsyncBillingPeriodsClient":
        """Lazily construct and return the async billing_periods sub-resource client."""
        if self._billing_periods is None:
            from .billing_periods.client import AsyncBillingPeriodsClient

            _child = AsyncBillingPeriodsClient(base_url=self.base_url)
            _child._default_headers = self._default_headers.copy()
            _child._global_headers = self._global_headers
            _child._timeout = self._timeout
            _child._service_config = self._service_config
            _child._update_request_handler()
            self._billing_periods = _child
        return self._billing_periods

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
    def with_raw_response(self) -> "AsyncRawWorkspacesClient":  # type: ignore[override]
        """
        Returns an async raw-response client whose methods mirror this resource but return
        ``HttpResponse[T]`` (parsed body plus the raw status code and headers).
        """
        return AsyncRawWorkspacesClient(self)

    def list(  # type: ignore[override]
        self,
        *,
        cursor: Union[str, None] = SENTINEL,
        page_size: Union[int, None] = SENTINEL,
        search: Union[str, None] = SENTINEL,
        sort: Union[ResellerWorkspaceSort, None] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> Awaitable[ResellerWorkspacesResponse]:
        """
        List workspaces attributed to the caller's reseller, with cursor-based pagination

        Parameters
        ----------
        cursor : typing.Optional[str]
            Pagination cursor from previous response

        page_size : typing.Optional[int]
            Number of workspaces per page

        search : typing.Optional[str]
            Case-insensitive substring of the business name

        sort : typing.Optional[ResellerWorkspaceSort]
            Order of the workspaces, newest first by default

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ResellerWorkspacesResponse
            Successful Response

        Examples
        --------
        import asyncio

        from elevenlabs import AsyncElevenLabs
        from elevenlabs.environment import ElevenLabsEnvironment
        from elevenlabs.types import ResellerWorkspaceSort

        client = AsyncElevenLabs(
            environment=ElevenLabsEnvironment.PRODUCTION,
        )


        async def main() -> None:
            await client.reception.workspaces.list(
                cursor="cursor",
                page_size=50,
                search="search",
                sort="newest",
            )


        asyncio.run(main())
        """
        return to_async(super().list)(
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "cursor": cursor,
                        "page_size": page_size,
                        "search": search,
                        "sort": sort,
                    }.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )

    def create(  # type: ignore[override]
        self,
        *,
        business_name: str,
        vertical: Union[ReceptionVertical, None] = SENTINEL,
        business_country: Union[str, None] = SENTINEL,
        language: Union[str, None] = SENTINEL,
        template_id: Union[str, None] = SENTINEL,
        charge_customer: Optional[bool] = SENTINEL,
        subscription: Union[ProvisionResellerWorkspaceSubscription, None] = SENTINEL,
        phone_number: Union[str, None] = SENTINEL,
        members: Optional[List[TeamInviteRequest]] = SENTINEL,
        complete_onboarding: Optional[bool] = SENTINEL,
        metadata: Optional[Dict[str, str]] = SENTINEL,
        idempotency_key: Union[str, None] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> Awaitable[ProvisionResellerWorkspaceResponse]:
        """
        Create a workspace for one of your customers, optionally with a tier, a phone number and team invites.

        Parameters
        ----------
        business_name : str

        vertical : typing.Optional[ReceptionVertical]
            The business's vertical, used with `complete_onboarding`. Without it, onboarding picks the vertical as usual.

        business_country : typing.Optional[str]
            The country the business starts in, as a two-letter ISO 3166-1 code (`GB` for the United Kingdom, not `UK`). For a country Reception has a language for, the receptionist starts in its most common one unless `language` is given, and the business's own prices use the country's currency. A `phone_number` has to be from this country. The owner can change it in sign-up.

        language : typing.Optional[str]
            The language the receptionist starts in, as one of Reception's language codes, such as `fr`, or `pt-br` for Brazilian Portuguese; not a locale like `fr-CA` or a name like `French`. Needs `business_country`. A language set by your default template takes precedence.

        template_id : typing.Optional[str]
            The template the receptionist starts from, used with `complete_onboarding`. It must be one businesses can choose, for the business's vertical or `other`. Without it, the receptionist starts from your default for the vertical.

        charge_customer : typing.Optional[bool]
            Bill the workspace's own customer instead of the reseller: it checks out and sees its billing itself, and the reseller earns a commission. Only for a reseller on standard billing.

        subscription : typing.Optional[ProvisionResellerWorkspaceSubscription]
            Paid tier to subscribe to. Omitted leaves the workspace with no subscription.

        phone_number : typing.Optional[str]
            A free number from the reseller's phone pool, reserved for the workspace until onboarding binds it to the receptionist.

        members : typing.Optional[typing.Sequence[TeamInviteRequest]]
            People to invite once the workspace exists, capped by the tier's team size. Best-effort: each outcome is in `member_results`.

        complete_onboarding : typing.Optional[bool]
            Finish setup right away, as `POST /v1/reception/reseller/workspaces/{workspace_id}/complete-onboarding` does. Best-effort: `onboarding_completed_at_unix` stays null on failure, and that call can be retried.

        metadata : typing.Optional[typing.Dict[str, str]]
            Your own key-value pairs for the workspace, such as your customer or contract id. Up to 20 keys of up to 40 characters, without `.` or `$`, and values of up to 500 characters. Not shown to the workspace's members.

        idempotency_key : typing.Optional[str]
            Client-generated key that makes a retry safe. The same key and body within 24 hours returns the first result without running again. While that first request is still running, a retry gets 409 `idempotency_key_in_progress`; a different body with the same key gets 400 `idempotency_key_reused`. A request that fails is not saved, so it can be retried with the same key.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ProvisionResellerWorkspaceResponse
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
            await client.reception.workspaces.create(
                business_name="business_name",
                members=[
                    {
                        "email": "sam@example.com"
                    }
                ],
            )


        asyncio.run(main())
        """
        return to_async(super().create)(
            business_name=business_name,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "vertical": vertical,
                        "business_country": business_country,
                        "language": language,
                        "template_id": template_id,
                        "charge_customer": charge_customer,
                        "subscription": subscription,
                        "phone_number": phone_number,
                        "members": members,
                        "complete_onboarding": complete_onboarding,
                        "metadata": metadata,
                        "idempotency_key": idempotency_key,
                    }.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )

    def update(  # type: ignore[override]
        self,
        workspace_id: str,
        *,
        metadata: Optional[Dict[str, str]] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> Awaitable[ResellerWorkspaceSummary]:
        """
        Update a customer workspace. Only the fields sent are changed.

        Parameters
        ----------
        workspace_id : str
            ID of the customer workspace. Returned when you provision one; list them with `GET /v1/reception/reseller/workspaces`.

        metadata : typing.Optional[typing.Dict[str, str]]
            Replaces the workspace's whole metadata map; send `{}` to clear it. Omitted leaves it unchanged.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ResellerWorkspaceSummary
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
            await client.reception.workspaces.update(
                workspace_id="3f2c9a7e1b4d4c8e9a6f0b2d5e7c1a93",
            )


        asyncio.run(main())
        """
        return to_async(super().update)(
            workspace_id,
            **dict[str, Any](
                {k: v for k, v in {"metadata": metadata}.items() if v is not SENTINEL}
            ),
            request_options=request_options,
        )

    def delete(  # type: ignore[override]
        self, workspace_id: str, *, request_options: Optional[RequestOptions] = None
    ) -> Awaitable[ResellerWorkspaceSoftDeleteResponse]:
        """
        Delete the workspace's Reception data, unassign its phone numbers, remove it from the reseller's workspace list, and block its members from Reception. Keeps its workspace identity records. Standard billing requires the workspace's subscription to end first.

        Parameters
        ----------
        workspace_id : str
            ID of the customer workspace. Returned when you provision one; list them with `GET /v1/reception/reseller/workspaces`.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ResellerWorkspaceSoftDeleteResponse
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
            await client.reception.workspaces.delete(
                workspace_id="3f2c9a7e1b4d4c8e9a6f0b2d5e7c1a93",
            )


        asyncio.run(main())
        """
        return to_async(super().delete)(workspace_id, request_options=request_options)

    def complete_onboarding(  # type: ignore[override]
        self, workspace_id: str, *, request_options: Optional[RequestOptions] = None
    ) -> Awaitable[ResellerWorkspaceOnboardingResponse]:
        """
        Finish setting up the workspace: create its receptionist and assistant from the business profile, reusing a receptionist from a setup already started, and connect your phone number, if you supply one. Safe to retry.

        Parameters
        ----------
        workspace_id : str
            ID of the customer workspace. Returned when you provision one; list them with `GET /v1/reception/reseller/workspaces`.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ResellerWorkspaceOnboardingResponse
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
            await client.reception.workspaces.complete_onboarding(
                workspace_id="3f2c9a7e1b4d4c8e9a6f0b2d5e7c1a93",
            )


        asyncio.run(main())
        """
        return to_async(super().complete_onboarding)(
            workspace_id, request_options=request_options
        )


class AsyncRawWorkspacesClient:
    """
    Async raw-response client for AsyncWorkspacesClient.
    """

    def __init__(self, client: AsyncWorkspacesClient):
        self._client = client
        self._client_wrapper = client._client_wrapper

    async def list(
        self,
        *,
        cursor: Union[str, None] = SENTINEL,
        page_size: Union[int, None] = SENTINEL,
        search: Union[str, None] = SENTINEL,
        sort: Union[ResellerWorkspaceSort, None] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[ResellerWorkspacesResponse]:
        data = await AsyncWorkspacesClient.list(
            self._client,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "cursor": cursor,
                        "page_size": page_size,
                        "search": search,
                        "sort": sort,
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
        business_name: str,
        vertical: Union[ReceptionVertical, None] = SENTINEL,
        business_country: Union[str, None] = SENTINEL,
        language: Union[str, None] = SENTINEL,
        template_id: Union[str, None] = SENTINEL,
        charge_customer: Optional[bool] = SENTINEL,
        subscription: Union[ProvisionResellerWorkspaceSubscription, None] = SENTINEL,
        phone_number: Union[str, None] = SENTINEL,
        members: Optional[List[TeamInviteRequest]] = SENTINEL,
        complete_onboarding: Optional[bool] = SENTINEL,
        metadata: Optional[Dict[str, str]] = SENTINEL,
        idempotency_key: Union[str, None] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[ProvisionResellerWorkspaceResponse]:
        data = await AsyncWorkspacesClient.create(
            self._client,
            business_name=business_name,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "vertical": vertical,
                        "business_country": business_country,
                        "language": language,
                        "template_id": template_id,
                        "charge_customer": charge_customer,
                        "subscription": subscription,
                        "phone_number": phone_number,
                        "members": members,
                        "complete_onboarding": complete_onboarding,
                        "metadata": metadata,
                        "idempotency_key": idempotency_key,
                    }.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)

    async def update(
        self,
        workspace_id: str,
        *,
        metadata: Optional[Dict[str, str]] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[ResellerWorkspaceSummary]:
        data = await AsyncWorkspacesClient.update(
            self._client,
            workspace_id,
            **dict[str, Any](
                {k: v for k, v in {"metadata": metadata}.items() if v is not SENTINEL}
            ),
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)

    async def delete(
        self, workspace_id: str, *, request_options: Optional[RequestOptions] = None
    ) -> HttpResponse[ResellerWorkspaceSoftDeleteResponse]:
        data = await AsyncWorkspacesClient.delete(
            self._client, workspace_id, request_options=request_options
        )
        return HttpResponse(data=data, response=self._client._last_response)

    async def complete_onboarding(
        self, workspace_id: str, *, request_options: Optional[RequestOptions] = None
    ) -> HttpResponse[ResellerWorkspaceOnboardingResponse]:
        data = await AsyncWorkspacesClient.complete_onboarding(
            self._client, workspace_id, request_options=request_options
        )
        return HttpResponse(data=data, response=self._client._last_response)
