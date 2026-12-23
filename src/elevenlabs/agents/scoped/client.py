from typing import Any, Optional, cast as _typing_cast
from ...services.utils.validator import Validator
from ...services.utils.base_service import BaseService
from ...types.utils.cast_models import cast_models
from ...net.transport.serializer import Serializer
from ...net.sdk_config import SdkConfig
from ...net.environment.environment import ElevenLabsEnvironment
from ...core.request_options import RequestOptions
from ...services.async_.utils.to_async import to_async
from typing import Awaitable
from typing import Union
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from .conversations.client import (
        ConversationsClient as _ConversationsClient,
        AsyncConversationsClient as _AsyncConversationsClient,
    )
    from .agents.client import (
        AgentsClient as _AgentsClient,
        AsyncAgentsClient as _AsyncAgentsClient,
    )
    from .tests.client import (
        TestsClient as _TestsClient,
        AsyncTestsClient as _AsyncTestsClient,
    )


class ScopedClient(BaseService):
    """
    Fern-style resource client for ScopedClient.
    Exposes this resource's endpoints and, when the resource has sub-resources, lazy
    accessors to its child clients (`client.<parent>.<child>.method(...)`).
    Inherits authentication, base-url and request handling from BaseService.
    """

    def __init__(self, *args, **kwargs):
        """Initialize the resource client, its child clients and method-level configs."""
        super().__init__(*args, **kwargs)
        self._raw_client = self.with_raw_response
        self._conversations: Any = None
        self._agents: Any = None
        self._tests: Any = None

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
    def agents(self) -> "_AgentsClient":
        """Lazily construct and return the agents sub-resource client."""
        if self._agents is None:
            from .agents.client import AgentsClient

            _child = AgentsClient(base_url=self.base_url)
            _child._default_headers = self._default_headers.copy()
            _child._global_headers = self._global_headers
            _child._timeout = self._timeout
            _child._service_config = self._service_config
            _child._update_request_handler()
            self._agents = _child
        return self._agents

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
        if self._agents is not None:
            self._agents.set_base_url(base_url)
        if self._tests is not None:
            self._tests.set_base_url(base_url)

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
        if self._agents is not None:
            self._agents.set_config(config)
        if self._tests is not None:
            self._tests.set_config(config)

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
        if self._agents is not None:
            self._agents.set_timeout(timeout)
        if self._tests is not None:
            self._tests.set_timeout(timeout)

        return self

    @property
    def with_raw_response(self) -> "RawScopedClient":
        """
        Returns a raw-response client whose methods mirror this resource but return
        ``HttpResponse[T]`` (parsed body plus the raw status code and headers) instead of
        the bare deserialized body.
        """
        return RawScopedClient(self)


class RawScopedClient:
    """
    Raw-response client for ScopedClient.

    Each method delegates to the matching :class:`ScopedClient` method and wraps the result in
    an ``HttpResponse[T]`` so callers can read ``.data`` alongside ``.status_code`` and
    ``.headers``.
    """

    def __init__(self, client: ScopedClient):
        self._client = client
        self._client_wrapper = client._client_wrapper


class AsyncScopedClient(ScopedClient):
    """
    Async wrapper for ScopedClient. Mirrors the sync client's endpoints (awaitable) and, for a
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
    def agents(self) -> "_AsyncAgentsClient":
        """Lazily construct and return the async agents sub-resource client."""
        if self._agents is None:
            from .agents.client import AsyncAgentsClient

            _child = AsyncAgentsClient(base_url=self.base_url)
            _child._default_headers = self._default_headers.copy()
            _child._global_headers = self._global_headers
            _child._timeout = self._timeout
            _child._service_config = self._service_config
            _child._update_request_handler()
            self._agents = _child
        return self._agents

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
    def with_raw_response(self) -> "AsyncRawScopedClient":  # type: ignore[override]
        """
        Returns an async raw-response client whose methods mirror this resource but return
        ``HttpResponse[T]`` (parsed body plus the raw status code and headers).
        """
        return AsyncRawScopedClient(self)


class AsyncRawScopedClient:
    """
    Async raw-response client for AsyncScopedClient.
    """

    def __init__(self, client: AsyncScopedClient):
        self._client = client
        self._client_wrapper = client._client_wrapper
