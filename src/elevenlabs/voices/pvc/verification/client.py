from typing import Any, Optional, cast as _typing_cast, List, Union
from ....services.utils.validator import Validator
from ....services.utils.base_service import BaseService
from ....types.utils.sentinel import SENTINEL
from ....types.utils.cast_models import cast_models
from ....types.utils.base_model import construct_lenient
from ....types.utils.base_model import build_request_model
from ....types import (
    BodyRequestManualVerificationV1VoicesPvcVoiceIdVerificationPost,
    HttpValidationError,
    RequestPvcManualVerificationResponseModel,
)
from ....net.transport.serializer import Serializer
from ....net.transport.http_response import HttpResponse
from ....net.sdk_config import should_validate_response
from ....net.sdk_config import SdkConfig
from ....net.environment.environment import ElevenLabsEnvironment
from ....core.request_options import RequestOptions
from ....core.file import File as CoreFile
from ....services.async_.utils.to_async import to_async
from typing import Awaitable
from typing import Union
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from .captcha.client import (
        CaptchaClient as _CaptchaClient,
        AsyncCaptchaClient as _AsyncCaptchaClient,
    )


class VerificationClient(BaseService):
    """
    Fern-style resource client for VerificationClient.
    Exposes this resource's endpoints and, when the resource has sub-resources, lazy
    accessors to its child clients (`client.<parent>.<child>.method(...)`).
    Inherits authentication, base-url and request handling from BaseService.
    """

    def __init__(self, *args, **kwargs):
        """Initialize the resource client, its child clients and method-level configs."""
        super().__init__(*args, **kwargs)
        self._raw_client = self.with_raw_response
        self._captcha: Any = None
        self._request_config: SdkConfig = {}

    @property
    def captcha(self) -> "_CaptchaClient":
        """Lazily construct and return the captcha sub-resource client."""
        if self._captcha is None:
            from .captcha.client import CaptchaClient

            _child = CaptchaClient(base_url=self.base_url)
            _child._default_headers = self._default_headers.copy()
            _child._global_headers = self._global_headers
            _child._timeout = self._timeout
            _child._service_config = self._service_config
            _child._update_request_handler()
            self._captcha = _child
        return self._captcha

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
        if self._captcha is not None:
            self._captcha.set_base_url(base_url)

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
        if self._captcha is not None:
            self._captcha.set_config(config)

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
        if self._captcha is not None:
            self._captcha.set_timeout(timeout)

        return self

    def set_request_config(self, config: SdkConfig):
        """
        Sets method-level configuration for request.

        :param SdkConfig config: Configuration dictionary to override service-level defaults.
        :return: The service instance for method chaining.
        """
        self._request_config = config
        return self

    @property
    def with_raw_response(self) -> "RawVerificationClient":
        """
        Returns a raw-response client whose methods mirror this resource but return
        ``HttpResponse[T]`` (parsed body plus the raw status code and headers) instead of
        the bare deserialized body.
        """
        return RawVerificationClient(self)

    @cast_models
    def request(
        self,
        voice_id: str,
        *,
        files: List[CoreFile],
        extra_text: Union[str, None] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> RequestPvcManualVerificationResponseModel:
        """
        Request manual verification for a PVC voice.

        Parameters
        ----------
        voice_id : str
            Voice ID to be used, you can use https://api.elevenlabs.io/v1/voices to list all the available voices.

        files : typing.Sequence[core.File]
            Verification documents

        extra_text : typing.Optional[str]
            Extra text to be used in the manual verification process.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        RequestPvcManualVerificationResponseModel
            Successful Response

        Examples
        --------
        from elevenlabs import ElevenLabs
        from elevenlabs.environment import ElevenLabsEnvironment

        client = ElevenLabs(
            environment=ElevenLabsEnvironment.PRODUCTION,
        )
        client.voices.pvc.verification.request(
            voice_id="21m00Tcm4TlvDq8ikWAM",
            files=[
                "files"
            ],
        )
        """

        Validator(str).validate(voice_id, "voice_id")

        resolved_config = self._get_resolved_config(
            self._request_config, request_options
        )

        request_body = build_request_model(
            BodyRequestManualVerificationV1VoicesPvcVoiceIdVerificationPost,
            files=files,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {"extra_text": extra_text}.items()
                    if v is not SENTINEL
                }
            ),
        )
        Validator(
            BodyRequestManualVerificationV1VoicesPvcVoiceIdVerificationPost
        ).validate(request_body, "request_body")
        serialized_request = (
            Serializer(
                f"{self._resolve_base_url(resolved_config) or ElevenLabsEnvironment.DEFAULT.url}/v1/voices/pvc/{{voice_id}}/verification",
                [],
                resolved_config,
            )
            .add_header("xi-api-key", self._global_headers.get("xi-api-key"))
            .add_path("voice_id", voice_id)
            .serialize()
            .set_method("POST")
            .set_body(request_body, "multipart/form-data")
        )

        response, status, _ = self.send_request(serialized_request)
        return _typing_cast(
            RequestPvcManualVerificationResponseModel,
            (
                None
                if response in (b"", "")
                else (
                    RequestPvcManualVerificationResponseModel.model_validate(response)
                    if should_validate_response(resolved_config)
                    else construct_lenient(
                        RequestPvcManualVerificationResponseModel, response
                    )
                )
            ),
        )


class RawVerificationClient:
    """
    Raw-response client for VerificationClient.

    Each method delegates to the matching :class:`VerificationClient` method and wraps the result in
    an ``HttpResponse[T]`` so callers can read ``.data`` alongside ``.status_code`` and
    ``.headers``.
    """

    def __init__(self, client: VerificationClient):
        self._client = client
        self._client_wrapper = client._client_wrapper

    def request(
        self,
        voice_id: str,
        *,
        files: List[CoreFile],
        extra_text: Union[str, None] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[RequestPvcManualVerificationResponseModel]:
        data = VerificationClient.request(
            self._client,
            voice_id,
            files=files,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {"extra_text": extra_text}.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)


class AsyncVerificationClient(VerificationClient):
    """
    Async wrapper for VerificationClient. Mirrors the sync client's endpoints (awaitable) and, for a
    resource with sub-resources, its lazy child accessors (returning the async child clients).
    """

    @property
    def captcha(self) -> "_AsyncCaptchaClient":
        """Lazily construct and return the async captcha sub-resource client."""
        if self._captcha is None:
            from .captcha.client import AsyncCaptchaClient

            _child = AsyncCaptchaClient(base_url=self.base_url)
            _child._default_headers = self._default_headers.copy()
            _child._global_headers = self._global_headers
            _child._timeout = self._timeout
            _child._service_config = self._service_config
            _child._update_request_handler()
            self._captcha = _child
        return self._captcha

    @property
    def with_raw_response(self) -> "AsyncRawVerificationClient":  # type: ignore[override]
        """
        Returns an async raw-response client whose methods mirror this resource but return
        ``HttpResponse[T]`` (parsed body plus the raw status code and headers).
        """
        return AsyncRawVerificationClient(self)

    def request(  # type: ignore[override]
        self,
        voice_id: str,
        *,
        files: List[CoreFile],
        extra_text: Union[str, None] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> Awaitable[RequestPvcManualVerificationResponseModel]:
        """
        Request manual verification for a PVC voice.

        Parameters
        ----------
        voice_id : str
            Voice ID to be used, you can use https://api.elevenlabs.io/v1/voices to list all the available voices.

        files : typing.Sequence[core.File]
            Verification documents

        extra_text : typing.Optional[str]
            Extra text to be used in the manual verification process.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        RequestPvcManualVerificationResponseModel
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
            await client.voices.pvc.verification.request(
                voice_id="21m00Tcm4TlvDq8ikWAM",
                files=[
                    "files"
                ],
            )


        asyncio.run(main())
        """
        return to_async(super().request)(
            voice_id,
            files=files,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {"extra_text": extra_text}.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )


class AsyncRawVerificationClient:
    """
    Async raw-response client for AsyncVerificationClient.
    """

    def __init__(self, client: AsyncVerificationClient):
        self._client = client
        self._client_wrapper = client._client_wrapper

    async def request(
        self,
        voice_id: str,
        *,
        files: List[CoreFile],
        extra_text: Union[str, None] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[RequestPvcManualVerificationResponseModel]:
        data = await AsyncVerificationClient.request(
            self._client,
            voice_id,
            files=files,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {"extra_text": extra_text}.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)
