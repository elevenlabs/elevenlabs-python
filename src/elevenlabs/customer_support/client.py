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
    from .tags.client import (
        TagsClient as _TagsClient,
        AsyncTagsClient as _AsyncTagsClient,
    )
    from .requesters.client import (
        RequestersClient as _RequestersClient,
        AsyncRequestersClient as _AsyncRequestersClient,
    )
    from .sla_policies.client import (
        SlaPoliciesClient as _SlaPoliciesClient,
        AsyncSlaPoliciesClient as _AsyncSlaPoliciesClient,
    )
    from .tickets.client import (
        TicketsClient as _TicketsClient,
        AsyncTicketsClient as _AsyncTicketsClient,
    )


class CustomerSupportClient(BaseService):
    """
    Fern-style resource client for CustomerSupportClient.
    Exposes this resource's endpoints and, when the resource has sub-resources, lazy
    accessors to its child clients (`client.<parent>.<child>.method(...)`).
    Inherits authentication, base-url and request handling from BaseService.
    """

    def __init__(self, *args, **kwargs):
        """Initialize the resource client, its child clients and method-level configs."""
        super().__init__(*args, **kwargs)
        self._raw_client = self.with_raw_response
        self._tags: Any = None
        self._requesters: Any = None
        self._sla_policies: Any = None
        self._tickets: Any = None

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
    def requesters(self) -> "_RequestersClient":
        """Lazily construct and return the requesters sub-resource client."""
        if self._requesters is None:
            from .requesters.client import RequestersClient

            _child = RequestersClient(base_url=self.base_url)
            _child._default_headers = self._default_headers.copy()
            _child._global_headers = self._global_headers
            _child._timeout = self._timeout
            _child._service_config = self._service_config
            _child._update_request_handler()
            self._requesters = _child
        return self._requesters

    @property
    def sla_policies(self) -> "_SlaPoliciesClient":
        """Lazily construct and return the sla_policies sub-resource client."""
        if self._sla_policies is None:
            from .sla_policies.client import SlaPoliciesClient

            _child = SlaPoliciesClient(base_url=self.base_url)
            _child._default_headers = self._default_headers.copy()
            _child._global_headers = self._global_headers
            _child._timeout = self._timeout
            _child._service_config = self._service_config
            _child._update_request_handler()
            self._sla_policies = _child
        return self._sla_policies

    @property
    def tickets(self) -> "_TicketsClient":
        """Lazily construct and return the tickets sub-resource client."""
        if self._tickets is None:
            from .tickets.client import TicketsClient

            _child = TicketsClient(base_url=self.base_url)
            _child._default_headers = self._default_headers.copy()
            _child._global_headers = self._global_headers
            _child._timeout = self._timeout
            _child._service_config = self._service_config
            _child._update_request_handler()
            self._tickets = _child
        return self._tickets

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
        if self._tags is not None:
            self._tags.set_base_url(base_url)
        if self._requesters is not None:
            self._requesters.set_base_url(base_url)
        if self._sla_policies is not None:
            self._sla_policies.set_base_url(base_url)
        if self._tickets is not None:
            self._tickets.set_base_url(base_url)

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
        if self._tags is not None:
            self._tags.set_config(config)
        if self._requesters is not None:
            self._requesters.set_config(config)
        if self._sla_policies is not None:
            self._sla_policies.set_config(config)
        if self._tickets is not None:
            self._tickets.set_config(config)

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
        if self._tags is not None:
            self._tags.set_timeout(timeout)
        if self._requesters is not None:
            self._requesters.set_timeout(timeout)
        if self._sla_policies is not None:
            self._sla_policies.set_timeout(timeout)
        if self._tickets is not None:
            self._tickets.set_timeout(timeout)

        return self

    @property
    def with_raw_response(self) -> "RawCustomerSupportClient":
        """
        Returns a raw-response client whose methods mirror this resource but return
        ``HttpResponse[T]`` (parsed body plus the raw status code and headers) instead of
        the bare deserialized body.
        """
        return RawCustomerSupportClient(self)


class RawCustomerSupportClient:
    """
    Raw-response client for CustomerSupportClient.

    Each method delegates to the matching :class:`CustomerSupportClient` method and wraps the result in
    an ``HttpResponse[T]`` so callers can read ``.data`` alongside ``.status_code`` and
    ``.headers``.
    """

    def __init__(self, client: CustomerSupportClient):
        self._client = client
        self._client_wrapper = client._client_wrapper


class AsyncCustomerSupportClient(CustomerSupportClient):
    """
    Async wrapper for CustomerSupportClient. Mirrors the sync client's endpoints (awaitable) and, for a
    resource with sub-resources, its lazy child accessors (returning the async child clients).
    """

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
    def requesters(self) -> "_AsyncRequestersClient":
        """Lazily construct and return the async requesters sub-resource client."""
        if self._requesters is None:
            from .requesters.client import AsyncRequestersClient

            _child = AsyncRequestersClient(base_url=self.base_url)
            _child._default_headers = self._default_headers.copy()
            _child._global_headers = self._global_headers
            _child._timeout = self._timeout
            _child._service_config = self._service_config
            _child._update_request_handler()
            self._requesters = _child
        return self._requesters

    @property
    def sla_policies(self) -> "_AsyncSlaPoliciesClient":
        """Lazily construct and return the async sla_policies sub-resource client."""
        if self._sla_policies is None:
            from .sla_policies.client import AsyncSlaPoliciesClient

            _child = AsyncSlaPoliciesClient(base_url=self.base_url)
            _child._default_headers = self._default_headers.copy()
            _child._global_headers = self._global_headers
            _child._timeout = self._timeout
            _child._service_config = self._service_config
            _child._update_request_handler()
            self._sla_policies = _child
        return self._sla_policies

    @property
    def tickets(self) -> "_AsyncTicketsClient":
        """Lazily construct and return the async tickets sub-resource client."""
        if self._tickets is None:
            from .tickets.client import AsyncTicketsClient

            _child = AsyncTicketsClient(base_url=self.base_url)
            _child._default_headers = self._default_headers.copy()
            _child._global_headers = self._global_headers
            _child._timeout = self._timeout
            _child._service_config = self._service_config
            _child._update_request_handler()
            self._tickets = _child
        return self._tickets

    @property
    def with_raw_response(self) -> "AsyncRawCustomerSupportClient":  # type: ignore[override]
        """
        Returns an async raw-response client whose methods mirror this resource but return
        ``HttpResponse[T]`` (parsed body plus the raw status code and headers).
        """
        return AsyncRawCustomerSupportClient(self)


class AsyncRawCustomerSupportClient:
    """
    Async raw-response client for AsyncCustomerSupportClient.
    """

    def __init__(self, client: AsyncCustomerSupportClient):
        self._client = client
        self._client_wrapper = client._client_wrapper
