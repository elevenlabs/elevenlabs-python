from typing import Any, Optional, cast as _typing_cast, Union
from ...services.utils.validator import Validator
from ...services.utils.base_service import BaseService
from ...types.utils.sentinel import SENTINEL
from ...types.utils.cast_models import cast_models
from ...types.utils.base_model import construct_lenient
from ...types.utils.base_model import build_request_model
from ...types import (
    HttpValidationError,
    ResellerEmailBranding,
    ResellerEmailBrandingUpdate,
    ResellerEmailBrandingUpdateLanguage,
)
from ...net.transport.serializer import Serializer
from ...net.transport.http_response import HttpResponse
from ...net.sdk_config import should_validate_response
from ...net.sdk_config import SdkConfig
from ...net.environment.environment import ElevenLabsEnvironment
from ...core.request_options import RequestOptions
from ...services.async_.utils.to_async import to_async
from typing import Awaitable


class EmailBrandingClient(BaseService):
    """
    Fern-style resource client for EmailBrandingClient.
    Exposes this resource's endpoints and, when the resource has sub-resources, lazy
    accessors to its child clients (`client.<parent>.<child>.method(...)`).
    Inherits authentication, base-url and request handling from BaseService.
    """

    def __init__(self, *args, **kwargs):
        """Initialize the resource client, its child clients and method-level configs."""
        super().__init__(*args, **kwargs)
        self._raw_client = self.with_raw_response
        self._get_config: SdkConfig = {}
        self._update_config: SdkConfig = {}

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

    @property
    def with_raw_response(self) -> "RawEmailBrandingClient":
        """
        Returns a raw-response client whose methods mirror this resource but return
        ``HttpResponse[T]`` (parsed body plus the raw status code and headers) instead of
        the bare deserialized body.
        """
        return RawEmailBrandingClient(self)

    @cast_models
    def get(
        self, *, request_options: Optional[RequestOptions] = None
    ) -> ResellerEmailBranding:
        """
        The language and colors of the emails sent for you

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ResellerEmailBranding
            Successful Response

        Examples
        --------
        from elevenlabs import ElevenLabs
        from elevenlabs.environment import ElevenLabsEnvironment

        client = ElevenLabs(
            environment=ElevenLabsEnvironment.PRODUCTION,
        )
        client.reception.email_branding.get()
        """

        resolved_config = self._get_resolved_config(self._get_config, request_options)

        serialized_request = (
            Serializer(
                f"{self._resolve_base_url(resolved_config) or ElevenLabsEnvironment.DEFAULT.url}/v1/reception/reseller/email-branding",
                [],
                resolved_config,
            )
            .add_header("xi-api-key", self._global_headers.get("xi-api-key"))
            .serialize()
            .set_method("GET")
        )

        response, status, _ = self.send_request(serialized_request)
        return _typing_cast(
            ResellerEmailBranding,
            (
                None
                if response in (b"", "")
                else (
                    ResellerEmailBranding.model_validate(response)
                    if should_validate_response(resolved_config)
                    else construct_lenient(ResellerEmailBranding, response)
                )
            ),
        )

    @cast_models
    def update(
        self,
        *,
        brand_color: Union[str, None] = SENTINEL,
        button_text_color: Union[str, None] = SENTINEL,
        language: Union[ResellerEmailBrandingUpdateLanguage, None] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> ResellerEmailBranding:
        """
        Update the language and colors of the emails sent for you. Fields left out keep their stored values; send null to clear a color. The support email has its own route (PUT /reseller/support-email). Refused while branding is off, when every email is Reception's, in English.

        Parameters
        ----------
        brand_color : typing.Optional[str]

        button_text_color : typing.Optional[str]

        language : typing.Optional[ResellerEmailBrandingUpdateLanguage]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ResellerEmailBranding
            Successful Response

        Examples
        --------
        from elevenlabs import ElevenLabs
        from elevenlabs.environment import ElevenLabsEnvironment

        client = ElevenLabs(
            environment=ElevenLabsEnvironment.PRODUCTION,
        )
        client.reception.email_branding.update()
        """

        resolved_config = self._get_resolved_config(
            self._update_config, request_options
        )

        request_body = build_request_model(
            ResellerEmailBrandingUpdate,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "brand_color": brand_color,
                        "button_text_color": button_text_color,
                        "language": language,
                    }.items()
                    if v is not SENTINEL
                }
            ),
        )
        Validator(ResellerEmailBrandingUpdate).validate(request_body, "request_body")
        serialized_request = (
            Serializer(
                f"{self._resolve_base_url(resolved_config) or ElevenLabsEnvironment.DEFAULT.url}/v1/reception/reseller/email-branding",
                [],
                resolved_config,
            )
            .add_header("xi-api-key", self._global_headers.get("xi-api-key"))
            .serialize()
            .set_method("PUT")
            .set_body(request_body)
        )

        response, status, _ = self.send_request(serialized_request)
        return _typing_cast(
            ResellerEmailBranding,
            (
                None
                if response in (b"", "")
                else (
                    ResellerEmailBranding.model_validate(response)
                    if should_validate_response(resolved_config)
                    else construct_lenient(ResellerEmailBranding, response)
                )
            ),
        )


class RawEmailBrandingClient:
    """
    Raw-response client for EmailBrandingClient.

    Each method delegates to the matching :class:`EmailBrandingClient` method and wraps the result in
    an ``HttpResponse[T]`` so callers can read ``.data`` alongside ``.status_code`` and
    ``.headers``.
    """

    def __init__(self, client: EmailBrandingClient):
        self._client = client
        self._client_wrapper = client._client_wrapper

    def get(
        self, *, request_options: Optional[RequestOptions] = None
    ) -> HttpResponse[ResellerEmailBranding]:
        data = EmailBrandingClient.get(self._client, request_options=request_options)
        return HttpResponse(data=data, response=self._client._last_response)

    def update(
        self,
        *,
        brand_color: Union[str, None] = SENTINEL,
        button_text_color: Union[str, None] = SENTINEL,
        language: Union[ResellerEmailBrandingUpdateLanguage, None] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[ResellerEmailBranding]:
        data = EmailBrandingClient.update(
            self._client,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "brand_color": brand_color,
                        "button_text_color": button_text_color,
                        "language": language,
                    }.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)


class AsyncEmailBrandingClient(EmailBrandingClient):
    """
    Async wrapper for EmailBrandingClient. Mirrors the sync client's endpoints (awaitable) and, for a
    resource with sub-resources, its lazy child accessors (returning the async child clients).
    """

    @property
    def with_raw_response(self) -> "AsyncRawEmailBrandingClient":  # type: ignore[override]
        """
        Returns an async raw-response client whose methods mirror this resource but return
        ``HttpResponse[T]`` (parsed body plus the raw status code and headers).
        """
        return AsyncRawEmailBrandingClient(self)

    def get(  # type: ignore[override]
        self, *, request_options: Optional[RequestOptions] = None
    ) -> Awaitable[ResellerEmailBranding]:
        """
        The language and colors of the emails sent for you

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ResellerEmailBranding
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
            await client.reception.email_branding.get()


        asyncio.run(main())
        """
        return to_async(super().get)(request_options=request_options)

    def update(  # type: ignore[override]
        self,
        *,
        brand_color: Union[str, None] = SENTINEL,
        button_text_color: Union[str, None] = SENTINEL,
        language: Union[ResellerEmailBrandingUpdateLanguage, None] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> Awaitable[ResellerEmailBranding]:
        """
        Update the language and colors of the emails sent for you. Fields left out keep their stored values; send null to clear a color. The support email has its own route (PUT /reseller/support-email). Refused while branding is off, when every email is Reception's, in English.

        Parameters
        ----------
        brand_color : typing.Optional[str]

        button_text_color : typing.Optional[str]

        language : typing.Optional[ResellerEmailBrandingUpdateLanguage]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ResellerEmailBranding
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
            await client.reception.email_branding.update()


        asyncio.run(main())
        """
        return to_async(super().update)(
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "brand_color": brand_color,
                        "button_text_color": button_text_color,
                        "language": language,
                    }.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )


class AsyncRawEmailBrandingClient:
    """
    Async raw-response client for AsyncEmailBrandingClient.
    """

    def __init__(self, client: AsyncEmailBrandingClient):
        self._client = client
        self._client_wrapper = client._client_wrapper

    async def get(
        self, *, request_options: Optional[RequestOptions] = None
    ) -> HttpResponse[ResellerEmailBranding]:
        data = await AsyncEmailBrandingClient.get(
            self._client, request_options=request_options
        )
        return HttpResponse(data=data, response=self._client._last_response)

    async def update(
        self,
        *,
        brand_color: Union[str, None] = SENTINEL,
        button_text_color: Union[str, None] = SENTINEL,
        language: Union[ResellerEmailBrandingUpdateLanguage, None] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[ResellerEmailBranding]:
        data = await AsyncEmailBrandingClient.update(
            self._client,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "brand_color": brand_color,
                        "button_text_color": button_text_color,
                        "language": language,
                    }.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)
