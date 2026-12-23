from typing import Any, Optional, cast as _typing_cast, List, Union
from ...services.utils.validator import Validator
from ...services.utils.base_service import BaseService
from ...types.utils.sentinel import SENTINEL
from ...types.utils.cast_models import cast_models
from ...types.utils.base_model import construct_lenient
from ...types.utils.base_model import build_request_model
from ...types import (
    BookingDetailRow,
    GetLanguage,
    HttpValidationError,
    ResellerWelcomeCopyRequest,
    ResellerWelcomeCopyRequestBodyItem,
    ResellerWelcomeCopyRequestClosingItem,
    ResellerWelcomeCopyRequestCtaLabelItem,
    ResellerWelcomeCopyRequestGreetingItem,
    ResellerWelcomeCopyRequestHeadingItem,
    ResellerWelcomeCopyRequestIntroItem,
    ResellerWelcomeCopyRequestSubjectItem,
    ResellerWelcomeEmailResponse,
    ResetLanguage,
    UpdateLanguage,
)
from ...net.transport.serializer import Serializer
from ...net.transport.http_response import HttpResponse
from ...net.sdk_config import should_validate_response
from ...net.sdk_config import SdkConfig
from ...net.environment.environment import ElevenLabsEnvironment
from ...core.request_options import RequestOptions
from ...services.async_.utils.to_async import to_async
from typing import Awaitable


class WelcomeEmailClient(BaseService):
    """
    Fern-style resource client for WelcomeEmailClient.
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
        self._reset_config: SdkConfig = {}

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

    def set_reset_config(self, config: SdkConfig):
        """
        Sets method-level configuration for reset.

        :param SdkConfig config: Configuration dictionary to override service-level defaults.
        :return: The service instance for method chaining.
        """
        self._reset_config = config
        return self

    @property
    def with_raw_response(self) -> "RawWelcomeEmailClient":
        """
        Returns a raw-response client whose methods mirror this resource but return
        ``HttpResponse[T]`` (parsed body plus the raw status code and headers) instead of
        the bare deserialized body.
        """
        return RawWelcomeEmailClient(self)

    @cast_models
    def get(
        self,
        *,
        language: Union[GetLanguage, None] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> ResellerWelcomeEmailResponse:
        """
        The welcome email sent to businesses you create for `language` (the current email language when left out), and whether it is the default

        Parameters
        ----------
        language : typing.Optional[GetLanguage]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ResellerWelcomeEmailResponse
            Successful Response

        Examples
        --------
        from elevenlabs import ElevenLabs
        from elevenlabs.environment import ElevenLabsEnvironment
        from elevenlabs.types import GetLanguage

        client = ElevenLabs(
            environment=ElevenLabsEnvironment.PRODUCTION,
        )
        client.reception.welcome_email.get(
            language="en",
        )
        """

        Validator(GetLanguage).is_optional().is_nullable().validate(
            language, "language"
        )

        resolved_config = self._get_resolved_config(self._get_config, request_options)

        serialized_request = (
            Serializer(
                f"{self._resolve_base_url(resolved_config) or ElevenLabsEnvironment.DEFAULT.url}/v1/reception/reseller/welcome-email",
                [],
                resolved_config,
            )
            .add_header("xi-api-key", self._global_headers.get("xi-api-key"))
            .add_query("language", language)
            .serialize()
            .set_method("GET")
        )

        response, status, _ = self.send_request(serialized_request)
        return _typing_cast(
            ResellerWelcomeEmailResponse,
            (
                None
                if response in (b"", "")
                else (
                    ResellerWelcomeEmailResponse.model_validate(response)
                    if should_validate_response(resolved_config)
                    else construct_lenient(ResellerWelcomeEmailResponse, response)
                )
            ),
        )

    @cast_models
    def update(
        self,
        *,
        details_table: Optional[List[BookingDetailRow]] = SENTINEL,
        subject: Optional[List[ResellerWelcomeCopyRequestSubjectItem]] = SENTINEL,
        heading: Optional[List[ResellerWelcomeCopyRequestHeadingItem]] = SENTINEL,
        greeting: Optional[List[ResellerWelcomeCopyRequestGreetingItem]] = SENTINEL,
        intro: Optional[List[ResellerWelcomeCopyRequestIntroItem]] = SENTINEL,
        body: Optional[List[ResellerWelcomeCopyRequestBodyItem]] = SENTINEL,
        cta_label: Optional[List[ResellerWelcomeCopyRequestCtaLabelItem]] = SENTINEL,
        closing: Optional[List[ResellerWelcomeCopyRequestClosingItem]] = SENTINEL,
        language: Union[UpdateLanguage, None] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> ResellerWelcomeEmailResponse:
        """
        Replace the welcome email sent to businesses you create, for `language` (the current email language when left out). Each language keeps its own text.

        Parameters
        ----------
        details_table : typing.Optional[typing.Sequence[BookingDetailRow]]

        subject : typing.Optional[typing.Sequence[ResellerWelcomeCopyRequestSubjectItem]]

        heading : typing.Optional[typing.Sequence[ResellerWelcomeCopyRequestHeadingItem]]

        greeting : typing.Optional[typing.Sequence[ResellerWelcomeCopyRequestGreetingItem]]

        intro : typing.Optional[typing.Sequence[ResellerWelcomeCopyRequestIntroItem]]

        body : typing.Optional[typing.Sequence[ResellerWelcomeCopyRequestBodyItem]]

        cta_label : typing.Optional[typing.Sequence[ResellerWelcomeCopyRequestCtaLabelItem]]

        closing : typing.Optional[typing.Sequence[ResellerWelcomeCopyRequestClosingItem]]

        language : typing.Optional[UpdateLanguage]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ResellerWelcomeEmailResponse
            Successful Response

        Examples
        --------
        from elevenlabs import ElevenLabs
        from elevenlabs.environment import ElevenLabsEnvironment
        from elevenlabs.types import UpdateLanguage

        client = ElevenLabs(
            environment=ElevenLabsEnvironment.PRODUCTION,
        )
        client.reception.welcome_email.update(
            language="en",
        )
        """

        Validator(UpdateLanguage).is_optional().is_nullable().validate(
            language, "language"
        )

        resolved_config = self._get_resolved_config(
            self._update_config, request_options
        )

        request_body = build_request_model(
            ResellerWelcomeCopyRequest,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "details_table": details_table,
                        "subject": subject,
                        "heading": heading,
                        "greeting": greeting,
                        "intro": intro,
                        "body": body,
                        "cta_label": cta_label,
                        "closing": closing,
                    }.items()
                    if v is not SENTINEL
                }
            ),
        )
        Validator(ResellerWelcomeCopyRequest).validate(request_body, "request_body")
        serialized_request = (
            Serializer(
                f"{self._resolve_base_url(resolved_config) or ElevenLabsEnvironment.DEFAULT.url}/v1/reception/reseller/welcome-email",
                [],
                resolved_config,
            )
            .add_header("xi-api-key", self._global_headers.get("xi-api-key"))
            .add_query("language", language)
            .serialize()
            .set_method("PUT")
            .set_body(request_body)
        )

        response, status, _ = self.send_request(serialized_request)
        return _typing_cast(
            ResellerWelcomeEmailResponse,
            (
                None
                if response in (b"", "")
                else (
                    ResellerWelcomeEmailResponse.model_validate(response)
                    if should_validate_response(resolved_config)
                    else construct_lenient(ResellerWelcomeEmailResponse, response)
                )
            ),
        )

    @cast_models
    def reset(
        self,
        *,
        language: Union[ResetLanguage, None] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> ResellerWelcomeEmailResponse:
        """
        Go back to the default welcome email for `language` (the current email language when left out)

        Parameters
        ----------
        language : typing.Optional[ResetLanguage]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ResellerWelcomeEmailResponse
            Successful Response

        Examples
        --------
        from elevenlabs import ElevenLabs
        from elevenlabs.environment import ElevenLabsEnvironment
        from elevenlabs.types import ResetLanguage

        client = ElevenLabs(
            environment=ElevenLabsEnvironment.PRODUCTION,
        )
        client.reception.welcome_email.reset(
            language="en",
        )
        """

        Validator(ResetLanguage).is_optional().is_nullable().validate(
            language, "language"
        )

        resolved_config = self._get_resolved_config(self._reset_config, request_options)

        serialized_request = (
            Serializer(
                f"{self._resolve_base_url(resolved_config) or ElevenLabsEnvironment.DEFAULT.url}/v1/reception/reseller/welcome-email/reset",
                [],
                resolved_config,
            )
            .add_header("xi-api-key", self._global_headers.get("xi-api-key"))
            .add_query("language", language)
            .serialize()
            .set_method("POST")
        )

        response, status, _ = self.send_request(serialized_request)
        return _typing_cast(
            ResellerWelcomeEmailResponse,
            (
                None
                if response in (b"", "")
                else (
                    ResellerWelcomeEmailResponse.model_validate(response)
                    if should_validate_response(resolved_config)
                    else construct_lenient(ResellerWelcomeEmailResponse, response)
                )
            ),
        )


class RawWelcomeEmailClient:
    """
    Raw-response client for WelcomeEmailClient.

    Each method delegates to the matching :class:`WelcomeEmailClient` method and wraps the result in
    an ``HttpResponse[T]`` so callers can read ``.data`` alongside ``.status_code`` and
    ``.headers``.
    """

    def __init__(self, client: WelcomeEmailClient):
        self._client = client
        self._client_wrapper = client._client_wrapper

    def get(
        self,
        *,
        language: Union[GetLanguage, None] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[ResellerWelcomeEmailResponse]:
        data = WelcomeEmailClient.get(
            self._client,
            **dict[str, Any](
                {k: v for k, v in {"language": language}.items() if v is not SENTINEL}
            ),
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)

    def update(
        self,
        *,
        details_table: Optional[List[BookingDetailRow]] = SENTINEL,
        subject: Optional[List[ResellerWelcomeCopyRequestSubjectItem]] = SENTINEL,
        heading: Optional[List[ResellerWelcomeCopyRequestHeadingItem]] = SENTINEL,
        greeting: Optional[List[ResellerWelcomeCopyRequestGreetingItem]] = SENTINEL,
        intro: Optional[List[ResellerWelcomeCopyRequestIntroItem]] = SENTINEL,
        body: Optional[List[ResellerWelcomeCopyRequestBodyItem]] = SENTINEL,
        cta_label: Optional[List[ResellerWelcomeCopyRequestCtaLabelItem]] = SENTINEL,
        closing: Optional[List[ResellerWelcomeCopyRequestClosingItem]] = SENTINEL,
        language: Union[UpdateLanguage, None] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[ResellerWelcomeEmailResponse]:
        data = WelcomeEmailClient.update(
            self._client,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "details_table": details_table,
                        "subject": subject,
                        "heading": heading,
                        "greeting": greeting,
                        "intro": intro,
                        "body": body,
                        "cta_label": cta_label,
                        "closing": closing,
                        "language": language,
                    }.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)

    def reset(
        self,
        *,
        language: Union[ResetLanguage, None] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[ResellerWelcomeEmailResponse]:
        data = WelcomeEmailClient.reset(
            self._client,
            **dict[str, Any](
                {k: v for k, v in {"language": language}.items() if v is not SENTINEL}
            ),
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)


class AsyncWelcomeEmailClient(WelcomeEmailClient):
    """
    Async wrapper for WelcomeEmailClient. Mirrors the sync client's endpoints (awaitable) and, for a
    resource with sub-resources, its lazy child accessors (returning the async child clients).
    """

    @property
    def with_raw_response(self) -> "AsyncRawWelcomeEmailClient":  # type: ignore[override]
        """
        Returns an async raw-response client whose methods mirror this resource but return
        ``HttpResponse[T]`` (parsed body plus the raw status code and headers).
        """
        return AsyncRawWelcomeEmailClient(self)

    def get(  # type: ignore[override]
        self,
        *,
        language: Union[GetLanguage, None] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> Awaitable[ResellerWelcomeEmailResponse]:
        """
        The welcome email sent to businesses you create for `language` (the current email language when left out), and whether it is the default

        Parameters
        ----------
        language : typing.Optional[GetLanguage]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ResellerWelcomeEmailResponse
            Successful Response

        Examples
        --------
        import asyncio

        from elevenlabs import AsyncElevenLabs
        from elevenlabs.environment import ElevenLabsEnvironment
        from elevenlabs.types import GetLanguage

        client = AsyncElevenLabs(
            environment=ElevenLabsEnvironment.PRODUCTION,
        )


        async def main() -> None:
            await client.reception.welcome_email.get(
                language="en",
            )


        asyncio.run(main())
        """
        return to_async(super().get)(
            **dict[str, Any](
                {k: v for k, v in {"language": language}.items() if v is not SENTINEL}
            ),
            request_options=request_options,
        )

    def update(  # type: ignore[override]
        self,
        *,
        details_table: Optional[List[BookingDetailRow]] = SENTINEL,
        subject: Optional[List[ResellerWelcomeCopyRequestSubjectItem]] = SENTINEL,
        heading: Optional[List[ResellerWelcomeCopyRequestHeadingItem]] = SENTINEL,
        greeting: Optional[List[ResellerWelcomeCopyRequestGreetingItem]] = SENTINEL,
        intro: Optional[List[ResellerWelcomeCopyRequestIntroItem]] = SENTINEL,
        body: Optional[List[ResellerWelcomeCopyRequestBodyItem]] = SENTINEL,
        cta_label: Optional[List[ResellerWelcomeCopyRequestCtaLabelItem]] = SENTINEL,
        closing: Optional[List[ResellerWelcomeCopyRequestClosingItem]] = SENTINEL,
        language: Union[UpdateLanguage, None] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> Awaitable[ResellerWelcomeEmailResponse]:
        """
        Replace the welcome email sent to businesses you create, for `language` (the current email language when left out). Each language keeps its own text.

        Parameters
        ----------
        details_table : typing.Optional[typing.Sequence[BookingDetailRow]]

        subject : typing.Optional[typing.Sequence[ResellerWelcomeCopyRequestSubjectItem]]

        heading : typing.Optional[typing.Sequence[ResellerWelcomeCopyRequestHeadingItem]]

        greeting : typing.Optional[typing.Sequence[ResellerWelcomeCopyRequestGreetingItem]]

        intro : typing.Optional[typing.Sequence[ResellerWelcomeCopyRequestIntroItem]]

        body : typing.Optional[typing.Sequence[ResellerWelcomeCopyRequestBodyItem]]

        cta_label : typing.Optional[typing.Sequence[ResellerWelcomeCopyRequestCtaLabelItem]]

        closing : typing.Optional[typing.Sequence[ResellerWelcomeCopyRequestClosingItem]]

        language : typing.Optional[UpdateLanguage]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ResellerWelcomeEmailResponse
            Successful Response

        Examples
        --------
        import asyncio

        from elevenlabs import AsyncElevenLabs
        from elevenlabs.environment import ElevenLabsEnvironment
        from elevenlabs.types import UpdateLanguage

        client = AsyncElevenLabs(
            environment=ElevenLabsEnvironment.PRODUCTION,
        )


        async def main() -> None:
            await client.reception.welcome_email.update(
                language="en",
            )


        asyncio.run(main())
        """
        return to_async(super().update)(
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "details_table": details_table,
                        "subject": subject,
                        "heading": heading,
                        "greeting": greeting,
                        "intro": intro,
                        "body": body,
                        "cta_label": cta_label,
                        "closing": closing,
                        "language": language,
                    }.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )

    def reset(  # type: ignore[override]
        self,
        *,
        language: Union[ResetLanguage, None] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> Awaitable[ResellerWelcomeEmailResponse]:
        """
        Go back to the default welcome email for `language` (the current email language when left out)

        Parameters
        ----------
        language : typing.Optional[ResetLanguage]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ResellerWelcomeEmailResponse
            Successful Response

        Examples
        --------
        import asyncio

        from elevenlabs import AsyncElevenLabs
        from elevenlabs.environment import ElevenLabsEnvironment
        from elevenlabs.types import ResetLanguage

        client = AsyncElevenLabs(
            environment=ElevenLabsEnvironment.PRODUCTION,
        )


        async def main() -> None:
            await client.reception.welcome_email.reset(
                language="en",
            )


        asyncio.run(main())
        """
        return to_async(super().reset)(
            **dict[str, Any](
                {k: v for k, v in {"language": language}.items() if v is not SENTINEL}
            ),
            request_options=request_options,
        )


class AsyncRawWelcomeEmailClient:
    """
    Async raw-response client for AsyncWelcomeEmailClient.
    """

    def __init__(self, client: AsyncWelcomeEmailClient):
        self._client = client
        self._client_wrapper = client._client_wrapper

    async def get(
        self,
        *,
        language: Union[GetLanguage, None] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[ResellerWelcomeEmailResponse]:
        data = await AsyncWelcomeEmailClient.get(
            self._client,
            **dict[str, Any](
                {k: v for k, v in {"language": language}.items() if v is not SENTINEL}
            ),
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)

    async def update(
        self,
        *,
        details_table: Optional[List[BookingDetailRow]] = SENTINEL,
        subject: Optional[List[ResellerWelcomeCopyRequestSubjectItem]] = SENTINEL,
        heading: Optional[List[ResellerWelcomeCopyRequestHeadingItem]] = SENTINEL,
        greeting: Optional[List[ResellerWelcomeCopyRequestGreetingItem]] = SENTINEL,
        intro: Optional[List[ResellerWelcomeCopyRequestIntroItem]] = SENTINEL,
        body: Optional[List[ResellerWelcomeCopyRequestBodyItem]] = SENTINEL,
        cta_label: Optional[List[ResellerWelcomeCopyRequestCtaLabelItem]] = SENTINEL,
        closing: Optional[List[ResellerWelcomeCopyRequestClosingItem]] = SENTINEL,
        language: Union[UpdateLanguage, None] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[ResellerWelcomeEmailResponse]:
        data = await AsyncWelcomeEmailClient.update(
            self._client,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "details_table": details_table,
                        "subject": subject,
                        "heading": heading,
                        "greeting": greeting,
                        "intro": intro,
                        "body": body,
                        "cta_label": cta_label,
                        "closing": closing,
                        "language": language,
                    }.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)

    async def reset(
        self,
        *,
        language: Union[ResetLanguage, None] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[ResellerWelcomeEmailResponse]:
        data = await AsyncWelcomeEmailClient.reset(
            self._client,
            **dict[str, Any](
                {k: v for k, v in {"language": language}.items() if v is not SENTINEL}
            ),
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)
