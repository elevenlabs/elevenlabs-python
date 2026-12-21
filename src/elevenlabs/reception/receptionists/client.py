from typing import Any, Optional, cast as _typing_cast, List, Union
from ...services.utils.validator import Validator
from ...services.utils.base_service import BaseService
from ...types.utils.sentinel import SENTINEL
from ...types.utils.cast_models import cast_models
from ...types.utils.base_model import construct_lenient
from ...types.utils.base_model import build_request_model
from ...types import (
    HttpValidationError,
    ReceptionCustomerFacingAgentResponse,
    ReceptionCustomerFacingConfigPatch,
    ReceptionUpdateCustomerFacingAgentRequest,
    ReceptionWidgetAppearance,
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
    from .rules.client import (
        RulesClient as _RulesClient,
        AsyncRulesClient as _AsyncRulesClient,
    )
    from .conversations.client import (
        ConversationsClient as _ConversationsClient,
        AsyncConversationsClient as _AsyncConversationsClient,
    )
    from .procedures.client import (
        ProceduresClient as _ProceduresClient,
        AsyncProceduresClient as _AsyncProceduresClient,
    )
    from .transfer_rules.client import (
        TransferRulesClient as _TransferRulesClient,
        AsyncTransferRulesClient as _AsyncTransferRulesClient,
    )


class ReceptionistsClient(BaseService):
    """
    Fern-style resource client for ReceptionistsClient.
    Exposes this resource's endpoints and, when the resource has sub-resources, lazy
    accessors to its child clients (`client.<parent>.<child>.method(...)`).
    Inherits authentication, base-url and request handling from BaseService.
    """

    def __init__(self, *args, **kwargs):
        """Initialize the resource client, its child clients and method-level configs."""
        super().__init__(*args, **kwargs)
        self._raw_client = self.with_raw_response
        self._rules: Any = None
        self._conversations: Any = None
        self._procedures: Any = None
        self._transfer_rules: Any = None
        self._list_config: SdkConfig = {}
        self._update_config: SdkConfig = {}
        self._activate_config: SdkConfig = {}

    @property
    def rules(self) -> "_RulesClient":
        """Lazily construct and return the rules sub-resource client."""
        if self._rules is None:
            from .rules.client import RulesClient

            _child = RulesClient(base_url=self.base_url)
            _child._default_headers = self._default_headers.copy()
            _child._global_headers = self._global_headers
            _child._timeout = self._timeout
            _child._service_config = self._service_config
            _child._update_request_handler()
            self._rules = _child
        return self._rules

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
    def transfer_rules(self) -> "_TransferRulesClient":
        """Lazily construct and return the transfer_rules sub-resource client."""
        if self._transfer_rules is None:
            from .transfer_rules.client import TransferRulesClient

            _child = TransferRulesClient(base_url=self.base_url)
            _child._default_headers = self._default_headers.copy()
            _child._global_headers = self._global_headers
            _child._timeout = self._timeout
            _child._service_config = self._service_config
            _child._update_request_handler()
            self._transfer_rules = _child
        return self._transfer_rules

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
        if self._rules is not None:
            self._rules.set_base_url(base_url)
        if self._conversations is not None:
            self._conversations.set_base_url(base_url)
        if self._procedures is not None:
            self._procedures.set_base_url(base_url)
        if self._transfer_rules is not None:
            self._transfer_rules.set_base_url(base_url)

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
        if self._rules is not None:
            self._rules.set_config(config)
        if self._conversations is not None:
            self._conversations.set_config(config)
        if self._procedures is not None:
            self._procedures.set_config(config)
        if self._transfer_rules is not None:
            self._transfer_rules.set_config(config)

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
        if self._rules is not None:
            self._rules.set_timeout(timeout)
        if self._conversations is not None:
            self._conversations.set_timeout(timeout)
        if self._procedures is not None:
            self._procedures.set_timeout(timeout)
        if self._transfer_rules is not None:
            self._transfer_rules.set_timeout(timeout)

        return self

    def set_list_config(self, config: SdkConfig):
        """
        Sets method-level configuration for list.

        :param SdkConfig config: Configuration dictionary to override service-level defaults.
        :return: The service instance for method chaining.
        """
        self._list_config = config
        return self

    def set_update_config(self, config: SdkConfig):
        """
        Sets method-level configuration for update.

        :param SdkConfig config: Configuration dictionary to override service-level defaults.
        :return: The service instance for method chaining.
        """
        self._update_config = config
        return self

    def set_activate_config(self, config: SdkConfig):
        """
        Sets method-level configuration for activate.

        :param SdkConfig config: Configuration dictionary to override service-level defaults.
        :return: The service instance for method chaining.
        """
        self._activate_config = config
        return self

    @property
    def with_raw_response(self) -> "RawReceptionistsClient":
        """
        Returns a raw-response client whose methods mirror this resource but return
        ``HttpResponse[T]`` (parsed body plus the raw status code and headers) instead of
        the bare deserialized body.
        """
        return RawReceptionistsClient(self)

    @cast_models
    def list(
        self, *, xi_workspace_id: str, request_options: Optional[RequestOptions] = None
    ) -> List[ReceptionCustomerFacingAgentResponse]:
        """
        List every customer-facing receptionist for the workspace.

        Parameters
        ----------
        xi_workspace_id : str
            The customer workspace a reseller's API key acts on.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[ReceptionCustomerFacingAgentResponse]
            Successful Response

        Examples
        --------
        from elevenlabs import ElevenLabs
        from elevenlabs.environment import ElevenLabsEnvironment

        client = ElevenLabs(
            environment=ElevenLabsEnvironment.PRODUCTION,
        )
        client.reception.receptionists.list(
            xi_workspace_id="xi-workspace-id",
        )
        """

        Validator(str).validate(xi_workspace_id, "xi_workspace_id")

        resolved_config = self._get_resolved_config(self._list_config, request_options)

        serialized_request = (
            Serializer(
                f"{self._resolve_base_url(resolved_config) or ElevenLabsEnvironment.DEFAULT.url}/v1/reception/customer-facing-agents",
                [],
                resolved_config,
            )
            .add_header("xi-api-key", self._global_headers.get("xi-api-key"))
            .add_header("xi-workspace-id", xi_workspace_id)
            .serialize()
            .set_method("GET")
        )

        response, status, _ = self.send_request(serialized_request)
        return _typing_cast(
            List[ReceptionCustomerFacingAgentResponse],
            (
                [
                    ReceptionCustomerFacingAgentResponse.model_validate(item)
                    for item in (response if isinstance(response, list) else [])
                ]
                if should_validate_response(resolved_config)
                else construct_lenient(
                    List[ReceptionCustomerFacingAgentResponse],
                    (response if isinstance(response, list) else []),
                )
            ),
        )

    @cast_models
    def update(
        self,
        agent_id: str,
        *,
        xi_workspace_id: str,
        config: Union[ReceptionCustomerFacingConfigPatch, None] = SENTINEL,
        name: Union[str, None] = SENTINEL,
        widget: Optional[ReceptionWidgetAppearance] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> ReceptionCustomerFacingAgentResponse:
        """
        Update a receptionist's display name, config and/or widget appearance.

        Parameters
        ----------
        agent_id : str
            ID of the receptionist. List them with `GET /v1/reception/customer-facing-agents`.

        xi_workspace_id : str
            The customer workspace a reseller's API key acts on.

        config : typing.Optional[ReceptionCustomerFacingConfigPatch]
            Receptionist settings to change; omitted settings keep their value.

        name : typing.Optional[str]
            New display name for the receptionist.

        widget : typing.Optional[ReceptionWidgetAppearance]
            New website widget appearance.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ReceptionCustomerFacingAgentResponse
            Successful Response

        Examples
        --------
        from elevenlabs import ElevenLabs
        from elevenlabs.environment import ElevenLabsEnvironment

        client = ElevenLabs(
            environment=ElevenLabsEnvironment.PRODUCTION,
        )
        client.reception.receptionists.update(
            agent_id="agent_4801jx8k3m5n7p9q2r4s6t8v0w2y",
            xi_workspace_id="xi-workspace-id",
            config={
                "voice_id": "21m00Tcm4TlvDq8ikWAM",
                "first_message": "Hi, thanks for calling Bloom Salon! How can I help you today?"
            },
            widget={
                "orb_color_1": "#2792dc",
                "orb_color_2": "#9ce6e6",
                "variant": "tiny",
                "placement": "top-left",
                "dismissible": False
            },
        )
        """

        Validator(str).validate(agent_id, "agent_id")
        Validator(str).validate(xi_workspace_id, "xi_workspace_id")

        resolved_config = self._get_resolved_config(
            self._update_config, request_options
        )

        request_body = build_request_model(
            ReceptionUpdateCustomerFacingAgentRequest,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "config": config,
                        "name": name,
                        "widget": widget,
                    }.items()
                    if v is not SENTINEL
                }
            ),
        )
        Validator(ReceptionUpdateCustomerFacingAgentRequest).validate(
            request_body, "request_body"
        )
        serialized_request = (
            Serializer(
                f"{self._resolve_base_url(resolved_config) or ElevenLabsEnvironment.DEFAULT.url}/v1/reception/customer-facing-agents/{{agent_id}}",
                [],
                resolved_config,
            )
            .add_header("xi-api-key", self._global_headers.get("xi-api-key"))
            .add_header("xi-workspace-id", xi_workspace_id)
            .add_path("agent_id", agent_id)
            .serialize()
            .set_method("PATCH")
            .set_body(request_body)
        )

        response, status, _ = self.send_request(serialized_request)
        return _typing_cast(
            ReceptionCustomerFacingAgentResponse,
            (
                None
                if response in (b"", "")
                else (
                    ReceptionCustomerFacingAgentResponse.model_validate(response)
                    if should_validate_response(resolved_config)
                    else construct_lenient(
                        ReceptionCustomerFacingAgentResponse, response
                    )
                )
            ),
        )

    @cast_models
    def activate(
        self,
        agent_id: str,
        *,
        xi_workspace_id: str,
        request_options: Optional[RequestOptions] = None,
    ) -> ReceptionCustomerFacingAgentResponse:
        """
        Re-activate a deactivated receptionist. Fails with `quota_exceeded` when the plan has no free receptionist slot.

        Parameters
        ----------
        agent_id : str
            ID of the receptionist. List them with `GET /v1/reception/customer-facing-agents`.

        xi_workspace_id : str
            The customer workspace a reseller's API key acts on.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ReceptionCustomerFacingAgentResponse
            Successful Response

        Examples
        --------
        from elevenlabs import ElevenLabs
        from elevenlabs.environment import ElevenLabsEnvironment

        client = ElevenLabs(
            environment=ElevenLabsEnvironment.PRODUCTION,
        )
        client.reception.receptionists.activate(
            agent_id="agent_4801jx8k3m5n7p9q2r4s6t8v0w2y",
            xi_workspace_id="xi-workspace-id",
        )
        """

        Validator(str).validate(agent_id, "agent_id")
        Validator(str).validate(xi_workspace_id, "xi_workspace_id")

        resolved_config = self._get_resolved_config(
            self._activate_config, request_options
        )

        serialized_request = (
            Serializer(
                f"{self._resolve_base_url(resolved_config) or ElevenLabsEnvironment.DEFAULT.url}/v1/reception/customer-facing-agents/{{agent_id}}/activate",
                [],
                resolved_config,
            )
            .add_header("xi-api-key", self._global_headers.get("xi-api-key"))
            .add_header("xi-workspace-id", xi_workspace_id)
            .add_path("agent_id", agent_id)
            .serialize()
            .set_method("POST")
        )

        response, status, _ = self.send_request(serialized_request)
        return _typing_cast(
            ReceptionCustomerFacingAgentResponse,
            (
                None
                if response in (b"", "")
                else (
                    ReceptionCustomerFacingAgentResponse.model_validate(response)
                    if should_validate_response(resolved_config)
                    else construct_lenient(
                        ReceptionCustomerFacingAgentResponse, response
                    )
                )
            ),
        )


class RawReceptionistsClient:
    """
    Raw-response client for ReceptionistsClient.

    Each method delegates to the matching :class:`ReceptionistsClient` method and wraps the result in
    an ``HttpResponse[T]`` so callers can read ``.data`` alongside ``.status_code`` and
    ``.headers``.
    """

    def __init__(self, client: ReceptionistsClient):
        self._client = client
        self._client_wrapper = client._client_wrapper

    def list(
        self, *, xi_workspace_id: str, request_options: Optional[RequestOptions] = None
    ) -> HttpResponse[List[ReceptionCustomerFacingAgentResponse]]:
        data = ReceptionistsClient.list(
            self._client,
            xi_workspace_id=xi_workspace_id,
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)

    def update(
        self,
        agent_id: str,
        *,
        xi_workspace_id: str,
        config: Union[ReceptionCustomerFacingConfigPatch, None] = SENTINEL,
        name: Union[str, None] = SENTINEL,
        widget: Optional[ReceptionWidgetAppearance] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[ReceptionCustomerFacingAgentResponse]:
        data = ReceptionistsClient.update(
            self._client,
            agent_id,
            xi_workspace_id=xi_workspace_id,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "config": config,
                        "name": name,
                        "widget": widget,
                    }.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)

    def activate(
        self,
        agent_id: str,
        *,
        xi_workspace_id: str,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[ReceptionCustomerFacingAgentResponse]:
        data = ReceptionistsClient.activate(
            self._client,
            agent_id,
            xi_workspace_id=xi_workspace_id,
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)


class AsyncReceptionistsClient(ReceptionistsClient):
    """
    Async wrapper for ReceptionistsClient. Mirrors the sync client's endpoints (awaitable) and, for a
    resource with sub-resources, its lazy child accessors (returning the async child clients).
    """

    @property
    def rules(self) -> "_AsyncRulesClient":
        """Lazily construct and return the async rules sub-resource client."""
        if self._rules is None:
            from .rules.client import AsyncRulesClient

            _child = AsyncRulesClient(base_url=self.base_url)
            _child._default_headers = self._default_headers.copy()
            _child._global_headers = self._global_headers
            _child._timeout = self._timeout
            _child._service_config = self._service_config
            _child._update_request_handler()
            self._rules = _child
        return self._rules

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
    def transfer_rules(self) -> "_AsyncTransferRulesClient":
        """Lazily construct and return the async transfer_rules sub-resource client."""
        if self._transfer_rules is None:
            from .transfer_rules.client import AsyncTransferRulesClient

            _child = AsyncTransferRulesClient(base_url=self.base_url)
            _child._default_headers = self._default_headers.copy()
            _child._global_headers = self._global_headers
            _child._timeout = self._timeout
            _child._service_config = self._service_config
            _child._update_request_handler()
            self._transfer_rules = _child
        return self._transfer_rules

    @property
    def with_raw_response(self) -> "AsyncRawReceptionistsClient":  # type: ignore[override]
        """
        Returns an async raw-response client whose methods mirror this resource but return
        ``HttpResponse[T]`` (parsed body plus the raw status code and headers).
        """
        return AsyncRawReceptionistsClient(self)

    def list(  # type: ignore[override]
        self, *, xi_workspace_id: str, request_options: Optional[RequestOptions] = None
    ) -> Awaitable[List[ReceptionCustomerFacingAgentResponse]]:
        """
        List every customer-facing receptionist for the workspace.

        Parameters
        ----------
        xi_workspace_id : str
            The customer workspace a reseller's API key acts on.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[ReceptionCustomerFacingAgentResponse]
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
            await client.reception.receptionists.list(
                xi_workspace_id="xi-workspace-id",
            )


        asyncio.run(main())
        """
        return to_async(super().list)(
            xi_workspace_id=xi_workspace_id, request_options=request_options
        )

    def update(  # type: ignore[override]
        self,
        agent_id: str,
        *,
        xi_workspace_id: str,
        config: Union[ReceptionCustomerFacingConfigPatch, None] = SENTINEL,
        name: Union[str, None] = SENTINEL,
        widget: Optional[ReceptionWidgetAppearance] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> Awaitable[ReceptionCustomerFacingAgentResponse]:
        """
        Update a receptionist's display name, config and/or widget appearance.

        Parameters
        ----------
        agent_id : str
            ID of the receptionist. List them with `GET /v1/reception/customer-facing-agents`.

        xi_workspace_id : str
            The customer workspace a reseller's API key acts on.

        config : typing.Optional[ReceptionCustomerFacingConfigPatch]
            Receptionist settings to change; omitted settings keep their value.

        name : typing.Optional[str]
            New display name for the receptionist.

        widget : typing.Optional[ReceptionWidgetAppearance]
            New website widget appearance.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ReceptionCustomerFacingAgentResponse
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
            await client.reception.receptionists.update(
                agent_id="agent_4801jx8k3m5n7p9q2r4s6t8v0w2y",
                xi_workspace_id="xi-workspace-id",
                config={
                    "voice_id": "21m00Tcm4TlvDq8ikWAM",
                    "first_message": "Hi, thanks for calling Bloom Salon! How can I help you today?"
                },
                widget={
                    "orb_color_1": "#2792dc",
                    "orb_color_2": "#9ce6e6",
                    "variant": "tiny",
                    "placement": "top-left",
                    "dismissible": False
                },
            )


        asyncio.run(main())
        """
        return to_async(super().update)(
            agent_id,
            xi_workspace_id=xi_workspace_id,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "config": config,
                        "name": name,
                        "widget": widget,
                    }.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )

    def activate(  # type: ignore[override]
        self,
        agent_id: str,
        *,
        xi_workspace_id: str,
        request_options: Optional[RequestOptions] = None,
    ) -> Awaitable[ReceptionCustomerFacingAgentResponse]:
        """
        Re-activate a deactivated receptionist. Fails with `quota_exceeded` when the plan has no free receptionist slot.

        Parameters
        ----------
        agent_id : str
            ID of the receptionist. List them with `GET /v1/reception/customer-facing-agents`.

        xi_workspace_id : str
            The customer workspace a reseller's API key acts on.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ReceptionCustomerFacingAgentResponse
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
            await client.reception.receptionists.activate(
                agent_id="agent_4801jx8k3m5n7p9q2r4s6t8v0w2y",
                xi_workspace_id="xi-workspace-id",
            )


        asyncio.run(main())
        """
        return to_async(super().activate)(
            agent_id, xi_workspace_id=xi_workspace_id, request_options=request_options
        )


class AsyncRawReceptionistsClient:
    """
    Async raw-response client for AsyncReceptionistsClient.
    """

    def __init__(self, client: AsyncReceptionistsClient):
        self._client = client
        self._client_wrapper = client._client_wrapper

    async def list(
        self, *, xi_workspace_id: str, request_options: Optional[RequestOptions] = None
    ) -> HttpResponse[List[ReceptionCustomerFacingAgentResponse]]:
        data = await AsyncReceptionistsClient.list(
            self._client,
            xi_workspace_id=xi_workspace_id,
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)

    async def update(
        self,
        agent_id: str,
        *,
        xi_workspace_id: str,
        config: Union[ReceptionCustomerFacingConfigPatch, None] = SENTINEL,
        name: Union[str, None] = SENTINEL,
        widget: Optional[ReceptionWidgetAppearance] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[ReceptionCustomerFacingAgentResponse]:
        data = await AsyncReceptionistsClient.update(
            self._client,
            agent_id,
            xi_workspace_id=xi_workspace_id,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "config": config,
                        "name": name,
                        "widget": widget,
                    }.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)

    async def activate(
        self,
        agent_id: str,
        *,
        xi_workspace_id: str,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[ReceptionCustomerFacingAgentResponse]:
        data = await AsyncReceptionistsClient.activate(
            self._client,
            agent_id,
            xi_workspace_id=xi_workspace_id,
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)
