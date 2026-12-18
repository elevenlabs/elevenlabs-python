from typing import Any, Optional, cast as _typing_cast, Union
from ..services.utils.validator import Validator
from ..services.utils.base_service import BaseService
from ..types.utils.cast_models import cast_models
from ..types.utils.base_model import construct_lenient
from ..types import AudioEffectsCatalogResponseModel, HttpValidationError
from ..net.transport.serializer import Serializer
from ..net.transport.http_response import HttpResponse
from ..net.sdk_config import should_validate_response
from ..net.sdk_config import SdkConfig
from ..net.environment.environment import ElevenLabsEnvironment
from ..core.request_options import RequestOptions
from ..services.async_.utils.to_async import to_async
from typing import Awaitable


class AudioEffectsClient(BaseService):
    """
    Fern-style resource client for AudioEffectsClient.
    Exposes this resource's endpoints and, when the resource has sub-resources, lazy
    accessors to its child clients (`client.<parent>.<child>.method(...)`).
    Inherits authentication, base-url and request handling from BaseService.
    """

    def __init__(self, *args, **kwargs):
        """Initialize the resource client, its child clients and method-level configs."""
        super().__init__(*args, **kwargs)
        self._raw_client = self.with_raw_response
        self._get_catalog_config: SdkConfig = {}

    def set_get_catalog_config(self, config: SdkConfig):
        """
        Sets method-level configuration for get_catalog.

        :param SdkConfig config: Configuration dictionary to override service-level defaults.
        :return: The service instance for method chaining.
        """
        self._get_catalog_config = config
        return self

    @property
    def with_raw_response(self) -> "RawAudioEffectsClient":
        """
        Returns a raw-response client whose methods mirror this resource but return
        ``HttpResponse[T]`` (parsed body plus the raw status code and headers) instead of
        the bare deserialized body.
        """
        return RawAudioEffectsClient(self)

    @cast_models
    def get_catalog(
        self, *, request_options: Optional[RequestOptions] = None
    ) -> AudioEffectsCatalogResponseModel:
        """
        Lists the filter presets, reverb environments, and background noises that `audio_effects` can reference in Text to Speech, Text to Dialogue, and agent configurations.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AudioEffectsCatalogResponseModel
            Successful Response

        Examples
        --------
        from elevenlabs import ElevenLabs
        from elevenlabs.environment import ElevenLabsEnvironment

        client = ElevenLabs(
            environment=ElevenLabsEnvironment.PRODUCTION,
        )
        client.audio_effects.get_catalog()
        """

        resolved_config = self._get_resolved_config(
            self._get_catalog_config, request_options
        )

        serialized_request = (
            Serializer(
                f"{self._resolve_base_url(resolved_config) or ElevenLabsEnvironment.DEFAULT.url}/v1/audio-effects/catalog",
                [],
                resolved_config,
            )
            .add_header("xi-api-key", self._global_headers.get("xi-api-key"))
            .serialize()
            .set_method("GET")
        )

        response, status, _ = self.send_request(serialized_request)
        return _typing_cast(
            AudioEffectsCatalogResponseModel,
            (
                None
                if response in (b"", "")
                else (
                    AudioEffectsCatalogResponseModel.model_validate(response)
                    if should_validate_response(resolved_config)
                    else construct_lenient(AudioEffectsCatalogResponseModel, response)
                )
            ),
        )


class RawAudioEffectsClient:
    """
    Raw-response client for AudioEffectsClient.

    Each method delegates to the matching :class:`AudioEffectsClient` method and wraps the result in
    an ``HttpResponse[T]`` so callers can read ``.data`` alongside ``.status_code`` and
    ``.headers``.
    """

    def __init__(self, client: AudioEffectsClient):
        self._client = client
        self._client_wrapper = client._client_wrapper

    def get_catalog(
        self, *, request_options: Optional[RequestOptions] = None
    ) -> HttpResponse[AudioEffectsCatalogResponseModel]:
        data = AudioEffectsClient.get_catalog(
            self._client, request_options=request_options
        )
        return HttpResponse(data=data, response=self._client._last_response)


class AsyncAudioEffectsClient(AudioEffectsClient):
    """
    Async wrapper for AudioEffectsClient. Mirrors the sync client's endpoints (awaitable) and, for a
    resource with sub-resources, its lazy child accessors (returning the async child clients).
    """

    @property
    def with_raw_response(self) -> "AsyncRawAudioEffectsClient":  # type: ignore[override]
        """
        Returns an async raw-response client whose methods mirror this resource but return
        ``HttpResponse[T]`` (parsed body plus the raw status code and headers).
        """
        return AsyncRawAudioEffectsClient(self)

    def get_catalog(  # type: ignore[override]
        self, *, request_options: Optional[RequestOptions] = None
    ) -> Awaitable[AudioEffectsCatalogResponseModel]:
        """
        Lists the filter presets, reverb environments, and background noises that `audio_effects` can reference in Text to Speech, Text to Dialogue, and agent configurations.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AudioEffectsCatalogResponseModel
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
            await client.audio_effects.get_catalog()


        asyncio.run(main())
        """
        return to_async(super().get_catalog)(request_options=request_options)


class AsyncRawAudioEffectsClient:
    """
    Async raw-response client for AsyncAudioEffectsClient.
    """

    def __init__(self, client: AsyncAudioEffectsClient):
        self._client = client
        self._client_wrapper = client._client_wrapper

    async def get_catalog(
        self, *, request_options: Optional[RequestOptions] = None
    ) -> HttpResponse[AudioEffectsCatalogResponseModel]:
        data = await AsyncAudioEffectsClient.get_catalog(
            self._client, request_options=request_options
        )
        return HttpResponse(data=data, response=self._client._last_response)
