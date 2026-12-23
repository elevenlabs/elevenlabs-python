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
    from .text_to_speech.client import (
        TextToSpeechClient as _TextToSpeechClient,
        AsyncTextToSpeechClient as _AsyncTextToSpeechClient,
    )
    from .video.client import (
        VideoClient as _VideoClient,
        AsyncVideoClient as _AsyncVideoClient,
    )
    from .image.client import (
        ImageClient as _ImageClient,
        AsyncImageClient as _AsyncImageClient,
    )
    from .templates.client import (
        TemplatesClient as _TemplatesClient,
        AsyncTemplatesClient as _AsyncTemplatesClient,
    )


class FlowsClient(BaseService):
    """
    Fern-style resource client for FlowsClient.
    Exposes this resource's endpoints and, when the resource has sub-resources, lazy
    accessors to its child clients (`client.<parent>.<child>.method(...)`).
    Inherits authentication, base-url and request handling from BaseService.
    """

    def __init__(self, *args, **kwargs):
        """Initialize the resource client, its child clients and method-level configs."""
        super().__init__(*args, **kwargs)
        self._raw_client = self.with_raw_response
        self._text_to_speech: Any = None
        self._video: Any = None
        self._image: Any = None
        self._templates: Any = None

    @property
    def text_to_speech(self) -> "_TextToSpeechClient":
        """Lazily construct and return the text_to_speech sub-resource client."""
        if self._text_to_speech is None:
            from .text_to_speech.client import TextToSpeechClient

            _child = TextToSpeechClient(base_url=self.base_url)
            _child._default_headers = self._default_headers.copy()
            _child._global_headers = self._global_headers
            _child._timeout = self._timeout
            _child._service_config = self._service_config
            _child._update_request_handler()
            self._text_to_speech = _child
        return self._text_to_speech

    @property
    def video(self) -> "_VideoClient":
        """Lazily construct and return the video sub-resource client."""
        if self._video is None:
            from .video.client import VideoClient

            _child = VideoClient(base_url=self.base_url)
            _child._default_headers = self._default_headers.copy()
            _child._global_headers = self._global_headers
            _child._timeout = self._timeout
            _child._service_config = self._service_config
            _child._update_request_handler()
            self._video = _child
        return self._video

    @property
    def image(self) -> "_ImageClient":
        """Lazily construct and return the image sub-resource client."""
        if self._image is None:
            from .image.client import ImageClient

            _child = ImageClient(base_url=self.base_url)
            _child._default_headers = self._default_headers.copy()
            _child._global_headers = self._global_headers
            _child._timeout = self._timeout
            _child._service_config = self._service_config
            _child._update_request_handler()
            self._image = _child
        return self._image

    @property
    def templates(self) -> "_TemplatesClient":
        """Lazily construct and return the templates sub-resource client."""
        if self._templates is None:
            from .templates.client import TemplatesClient

            _child = TemplatesClient(base_url=self.base_url)
            _child._default_headers = self._default_headers.copy()
            _child._global_headers = self._global_headers
            _child._timeout = self._timeout
            _child._service_config = self._service_config
            _child._update_request_handler()
            self._templates = _child
        return self._templates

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
        if self._text_to_speech is not None:
            self._text_to_speech.set_base_url(base_url)
        if self._video is not None:
            self._video.set_base_url(base_url)
        if self._image is not None:
            self._image.set_base_url(base_url)
        if self._templates is not None:
            self._templates.set_base_url(base_url)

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
        if self._text_to_speech is not None:
            self._text_to_speech.set_config(config)
        if self._video is not None:
            self._video.set_config(config)
        if self._image is not None:
            self._image.set_config(config)
        if self._templates is not None:
            self._templates.set_config(config)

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
        if self._text_to_speech is not None:
            self._text_to_speech.set_timeout(timeout)
        if self._video is not None:
            self._video.set_timeout(timeout)
        if self._image is not None:
            self._image.set_timeout(timeout)
        if self._templates is not None:
            self._templates.set_timeout(timeout)

        return self

    @property
    def with_raw_response(self) -> "RawFlowsClient":
        """
        Returns a raw-response client whose methods mirror this resource but return
        ``HttpResponse[T]`` (parsed body plus the raw status code and headers) instead of
        the bare deserialized body.
        """
        return RawFlowsClient(self)


class RawFlowsClient:
    """
    Raw-response client for FlowsClient.

    Each method delegates to the matching :class:`FlowsClient` method and wraps the result in
    an ``HttpResponse[T]`` so callers can read ``.data`` alongside ``.status_code`` and
    ``.headers``.
    """

    def __init__(self, client: FlowsClient):
        self._client = client
        self._client_wrapper = client._client_wrapper


class AsyncFlowsClient(FlowsClient):
    """
    Async wrapper for FlowsClient. Mirrors the sync client's endpoints (awaitable) and, for a
    resource with sub-resources, its lazy child accessors (returning the async child clients).
    """

    @property
    def text_to_speech(self) -> "_AsyncTextToSpeechClient":
        """Lazily construct and return the async text_to_speech sub-resource client."""
        if self._text_to_speech is None:
            from .text_to_speech.client import AsyncTextToSpeechClient

            _child = AsyncTextToSpeechClient(base_url=self.base_url)
            _child._default_headers = self._default_headers.copy()
            _child._global_headers = self._global_headers
            _child._timeout = self._timeout
            _child._service_config = self._service_config
            _child._update_request_handler()
            self._text_to_speech = _child
        return self._text_to_speech

    @property
    def video(self) -> "_AsyncVideoClient":
        """Lazily construct and return the async video sub-resource client."""
        if self._video is None:
            from .video.client import AsyncVideoClient

            _child = AsyncVideoClient(base_url=self.base_url)
            _child._default_headers = self._default_headers.copy()
            _child._global_headers = self._global_headers
            _child._timeout = self._timeout
            _child._service_config = self._service_config
            _child._update_request_handler()
            self._video = _child
        return self._video

    @property
    def image(self) -> "_AsyncImageClient":
        """Lazily construct and return the async image sub-resource client."""
        if self._image is None:
            from .image.client import AsyncImageClient

            _child = AsyncImageClient(base_url=self.base_url)
            _child._default_headers = self._default_headers.copy()
            _child._global_headers = self._global_headers
            _child._timeout = self._timeout
            _child._service_config = self._service_config
            _child._update_request_handler()
            self._image = _child
        return self._image

    @property
    def templates(self) -> "_AsyncTemplatesClient":
        """Lazily construct and return the async templates sub-resource client."""
        if self._templates is None:
            from .templates.client import AsyncTemplatesClient

            _child = AsyncTemplatesClient(base_url=self.base_url)
            _child._default_headers = self._default_headers.copy()
            _child._global_headers = self._global_headers
            _child._timeout = self._timeout
            _child._service_config = self._service_config
            _child._update_request_handler()
            self._templates = _child
        return self._templates

    @property
    def with_raw_response(self) -> "AsyncRawFlowsClient":  # type: ignore[override]
        """
        Returns an async raw-response client whose methods mirror this resource but return
        ``HttpResponse[T]`` (parsed body plus the raw status code and headers).
        """
        return AsyncRawFlowsClient(self)


class AsyncRawFlowsClient:
    """
    Async raw-response client for AsyncFlowsClient.
    """

    def __init__(self, client: AsyncFlowsClient):
        self._client = client
        self._client_wrapper = client._client_wrapper
