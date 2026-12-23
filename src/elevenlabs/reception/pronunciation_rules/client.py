from typing import Any, Optional, cast as _typing_cast, List, Union
from ...services.utils.validator import Validator
from ...services.utils.base_service import BaseService
from ...types.utils.cast_models import cast_models
from ...types.utils.base_model import construct_lenient
from ...types.utils.base_model import build_request_model
from ...types import (
    HttpValidationError,
    ReceptionPronunciationRule,
    ReceptionPronunciationRulesResponse,
    ReceptionSetPronunciationRulesRequest,
)
from ...net.transport.serializer import Serializer
from ...net.transport.http_response import HttpResponse
from ...net.sdk_config import should_validate_response
from ...net.sdk_config import SdkConfig
from ...net.environment.environment import ElevenLabsEnvironment
from ...core.request_options import RequestOptions
from ...services.async_.utils.to_async import to_async
from typing import Awaitable


class PronunciationRulesClient(BaseService):
    """
    Fern-style resource client for PronunciationRulesClient.
    Exposes this resource's endpoints and, when the resource has sub-resources, lazy
    accessors to its child clients (`client.<parent>.<child>.method(...)`).
    Inherits authentication, base-url and request handling from BaseService.
    """

    def __init__(self, *args, **kwargs):
        """Initialize the resource client, its child clients and method-level configs."""
        super().__init__(*args, **kwargs)
        self._raw_client = self.with_raw_response
        self._get_config: SdkConfig = {}
        self._set_config: SdkConfig = {}

    def set_get_config(self, config: SdkConfig):
        """
        Sets method-level configuration for get.

        :param SdkConfig config: Configuration dictionary to override service-level defaults.
        :return: The service instance for method chaining.
        """
        self._get_config = config
        return self

    def set_set_config(self, config: SdkConfig):
        """
        Sets method-level configuration for set.

        :param SdkConfig config: Configuration dictionary to override service-level defaults.
        :return: The service instance for method chaining.
        """
        self._set_config = config
        return self

    @property
    def with_raw_response(self) -> "RawPronunciationRulesClient":
        """
        Returns a raw-response client whose methods mirror this resource but return
        ``HttpResponse[T]`` (parsed body plus the raw status code and headers) instead of
        the bare deserialized body.
        """
        return RawPronunciationRulesClient(self)

    @cast_models
    def get(
        self, *, xi_workspace_id: str, request_options: Optional[RequestOptions] = None
    ) -> ReceptionPronunciationRulesResponse:
        """
        Get how the receptionists say this business's words on calls.

        Parameters
        ----------
        xi_workspace_id : str
            The customer workspace a reseller's API key acts on.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ReceptionPronunciationRulesResponse
            Successful Response

        Examples
        --------
        from elevenlabs import ElevenLabs
        from elevenlabs.environment import ElevenLabsEnvironment

        client = ElevenLabs(
            environment=ElevenLabsEnvironment.PRODUCTION,
        )
        client.reception.pronunciation_rules.get(
            xi_workspace_id="xi-workspace-id",
        )
        """

        Validator(str).validate(xi_workspace_id, "xi_workspace_id")

        resolved_config = self._get_resolved_config(self._get_config, request_options)

        serialized_request = (
            Serializer(
                f"{self._resolve_base_url(resolved_config) or ElevenLabsEnvironment.DEFAULT.url}/v1/reception/pronunciation-rules",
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
            ReceptionPronunciationRulesResponse,
            (
                None
                if response in (b"", "")
                else (
                    ReceptionPronunciationRulesResponse.model_validate(response)
                    if should_validate_response(resolved_config)
                    else construct_lenient(
                        ReceptionPronunciationRulesResponse, response
                    )
                )
            ),
        )

    @cast_models
    def set(
        self,
        *,
        rules: List[ReceptionPronunciationRule],
        xi_workspace_id: str,
        request_options: Optional[RequestOptions] = None,
    ) -> ReceptionPronunciationRulesResponse:
        """
        Replace how the receptionists say this business's words on calls. Send the full list; an empty list clears the rules.

        Parameters
        ----------
        rules : typing.Sequence[ReceptionPronunciationRule]
            The full list of pronunciation rules; sending it replaces the stored list.

        xi_workspace_id : str
            The customer workspace a reseller's API key acts on.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ReceptionPronunciationRulesResponse
            Successful Response

        Examples
        --------
        from elevenlabs import ElevenLabs
        from elevenlabs.environment import ElevenLabsEnvironment

        client = ElevenLabs(
            environment=ElevenLabsEnvironment.PRODUCTION,
        )
        client.reception.pronunciation_rules.set(
            xi_workspace_id="xi-workspace-id",
            rules=[
                {
                    "word": "minim elit",
                    "pronunciation": "suntLorem nisi"
                }
            ],
        )
        """

        Validator(str).validate(xi_workspace_id, "xi_workspace_id")

        resolved_config = self._get_resolved_config(self._set_config, request_options)

        request_body = build_request_model(
            ReceptionSetPronunciationRulesRequest, rules=rules
        )
        Validator(ReceptionSetPronunciationRulesRequest).validate(
            request_body, "request_body"
        )
        serialized_request = (
            Serializer(
                f"{self._resolve_base_url(resolved_config) or ElevenLabsEnvironment.DEFAULT.url}/v1/reception/pronunciation-rules",
                [],
                resolved_config,
            )
            .add_header("xi-api-key", self._global_headers.get("xi-api-key"))
            .add_header("xi-workspace-id", xi_workspace_id)
            .serialize()
            .set_method("PUT")
            .set_body(request_body)
        )

        response, status, _ = self.send_request(serialized_request)
        return _typing_cast(
            ReceptionPronunciationRulesResponse,
            (
                None
                if response in (b"", "")
                else (
                    ReceptionPronunciationRulesResponse.model_validate(response)
                    if should_validate_response(resolved_config)
                    else construct_lenient(
                        ReceptionPronunciationRulesResponse, response
                    )
                )
            ),
        )


class RawPronunciationRulesClient:
    """
    Raw-response client for PronunciationRulesClient.

    Each method delegates to the matching :class:`PronunciationRulesClient` method and wraps the result in
    an ``HttpResponse[T]`` so callers can read ``.data`` alongside ``.status_code`` and
    ``.headers``.
    """

    def __init__(self, client: PronunciationRulesClient):
        self._client = client
        self._client_wrapper = client._client_wrapper

    def get(
        self, *, xi_workspace_id: str, request_options: Optional[RequestOptions] = None
    ) -> HttpResponse[ReceptionPronunciationRulesResponse]:
        data = PronunciationRulesClient.get(
            self._client,
            xi_workspace_id=xi_workspace_id,
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)

    def set(
        self,
        *,
        rules: List[ReceptionPronunciationRule],
        xi_workspace_id: str,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[ReceptionPronunciationRulesResponse]:
        data = PronunciationRulesClient.set(
            self._client,
            rules=rules,
            xi_workspace_id=xi_workspace_id,
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)


class AsyncPronunciationRulesClient(PronunciationRulesClient):
    """
    Async wrapper for PronunciationRulesClient. Mirrors the sync client's endpoints (awaitable) and, for a
    resource with sub-resources, its lazy child accessors (returning the async child clients).
    """

    @property
    def with_raw_response(self) -> "AsyncRawPronunciationRulesClient":  # type: ignore[override]
        """
        Returns an async raw-response client whose methods mirror this resource but return
        ``HttpResponse[T]`` (parsed body plus the raw status code and headers).
        """
        return AsyncRawPronunciationRulesClient(self)

    def get(  # type: ignore[override]
        self, *, xi_workspace_id: str, request_options: Optional[RequestOptions] = None
    ) -> Awaitable[ReceptionPronunciationRulesResponse]:
        """
        Get how the receptionists say this business's words on calls.

        Parameters
        ----------
        xi_workspace_id : str
            The customer workspace a reseller's API key acts on.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ReceptionPronunciationRulesResponse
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
            await client.reception.pronunciation_rules.get(
                xi_workspace_id="xi-workspace-id",
            )


        asyncio.run(main())
        """
        return to_async(super().get)(
            xi_workspace_id=xi_workspace_id, request_options=request_options
        )

    def set(  # type: ignore[override]
        self,
        *,
        rules: List[ReceptionPronunciationRule],
        xi_workspace_id: str,
        request_options: Optional[RequestOptions] = None,
    ) -> Awaitable[ReceptionPronunciationRulesResponse]:
        """
        Replace how the receptionists say this business's words on calls. Send the full list; an empty list clears the rules.

        Parameters
        ----------
        rules : typing.Sequence[ReceptionPronunciationRule]
            The full list of pronunciation rules; sending it replaces the stored list.

        xi_workspace_id : str
            The customer workspace a reseller's API key acts on.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ReceptionPronunciationRulesResponse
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
            await client.reception.pronunciation_rules.set(
                xi_workspace_id="xi-workspace-id",
                rules=[
                    {
                        "word": "minim elit",
                        "pronunciation": "suntLorem nisi"
                    }
                ],
            )


        asyncio.run(main())
        """
        return to_async(super().set)(
            rules=rules,
            xi_workspace_id=xi_workspace_id,
            request_options=request_options,
        )


class AsyncRawPronunciationRulesClient:
    """
    Async raw-response client for AsyncPronunciationRulesClient.
    """

    def __init__(self, client: AsyncPronunciationRulesClient):
        self._client = client
        self._client_wrapper = client._client_wrapper

    async def get(
        self, *, xi_workspace_id: str, request_options: Optional[RequestOptions] = None
    ) -> HttpResponse[ReceptionPronunciationRulesResponse]:
        data = await AsyncPronunciationRulesClient.get(
            self._client,
            xi_workspace_id=xi_workspace_id,
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)

    async def set(
        self,
        *,
        rules: List[ReceptionPronunciationRule],
        xi_workspace_id: str,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[ReceptionPronunciationRulesResponse]:
        data = await AsyncPronunciationRulesClient.set(
            self._client,
            rules=rules,
            xi_workspace_id=xi_workspace_id,
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)
