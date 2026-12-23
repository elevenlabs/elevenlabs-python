from typing import Any, Optional, cast as _typing_cast, Union
from ...services.utils.validator import Validator
from ...services.utils.base_service import BaseService
from ...types.utils.cast_models import cast_models
from ...types.utils.base_model import construct_lenient
from ...types.utils.base_model import build_request_model
from ...types import (
    BodyPostAgentHoldAudioV1ConvaiAgentsAgentIdHoldAudioPost,
    DeleteAgentHoldAudioResponseModel,
    HttpValidationError,
    PostAgentHoldAudioResponseModel,
)
from ...net.transport.serializer import Serializer
from ...net.transport.http_response import HttpResponse
from ...net.sdk_config import should_validate_response
from ...net.sdk_config import SdkConfig
from ...net.environment.environment import ElevenLabsEnvironment
from ...core.request_options import RequestOptions
from ...core.file import File as CoreFile
from ...services.async_.utils.to_async import to_async
from typing import Awaitable


class HoldAudioClient(BaseService):
    """
    Fern-style resource client for HoldAudioClient.
    Exposes this resource's endpoints and, when the resource has sub-resources, lazy
    accessors to its child clients (`client.<parent>.<child>.method(...)`).
    Inherits authentication, base-url and request handling from BaseService.
    """

    def __init__(self, *args, **kwargs):
        """Initialize the resource client, its child clients and method-level configs."""
        super().__init__(*args, **kwargs)
        self._raw_client = self.with_raw_response
        self._create_config: SdkConfig = {}
        self._delete_config: SdkConfig = {}

    def set_create_config(self, config: SdkConfig):
        """
        Sets method-level configuration for create.

        :param SdkConfig config: Configuration dictionary to override service-level defaults.
        :return: The service instance for method chaining.
        """
        self._create_config = config
        return self

    def set_delete_config(self, config: SdkConfig):
        """
        Sets method-level configuration for delete.

        :param SdkConfig config: Configuration dictionary to override service-level defaults.
        :return: The service instance for method chaining.
        """
        self._delete_config = config
        return self

    @property
    def with_raw_response(self) -> "RawHoldAudioClient":
        """
        Returns a raw-response client whose methods mirror this resource but return
        ``HttpResponse[T]`` (parsed body plus the raw status code and headers) instead of
        the bare deserialized body.
        """
        return RawHoldAudioClient(self)

    @cast_models
    def create(
        self,
        agent_id: str,
        *,
        hold_audio_file: CoreFile,
        request_options: Optional[RequestOptions] = None,
    ) -> PostAgentHoldAudioResponseModel:
        """
        Sets the custom hold audio played on loop to callers waiting in the agent's concurrency wait queue. Replaces any previously uploaded clip.

        Parameters
        ----------
        agent_id : str
            The id of an agent. This is returned on agent creation.

        hold_audio_file : core.File
            An MP3 or WAV file played on loop to callers waiting in the agent's concurrency wait queue. Maximum size 40 MB, maximum duration 180 seconds.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PostAgentHoldAudioResponseModel
            Successful Response

        Examples
        --------
        from elevenlabs import ElevenLabs
        from elevenlabs.environment import ElevenLabsEnvironment

        client = ElevenLabs(
            environment=ElevenLabsEnvironment.PRODUCTION,
        )
        client.agents.hold_audio.create(
            agent_id="agent_3701k3ttaq12ewp8b7qv5rfyszkz",
            hold_audio_file="hold_audio_file",
        )
        """

        Validator(str).validate(agent_id, "agent_id")

        resolved_config = self._get_resolved_config(
            self._create_config, request_options
        )

        request_body = build_request_model(
            BodyPostAgentHoldAudioV1ConvaiAgentsAgentIdHoldAudioPost,
            hold_audio_file=hold_audio_file,
        )
        Validator(BodyPostAgentHoldAudioV1ConvaiAgentsAgentIdHoldAudioPost).validate(
            request_body, "request_body"
        )
        serialized_request = (
            Serializer(
                f"{self._resolve_base_url(resolved_config) or ElevenLabsEnvironment.DEFAULT.url}/v1/convai/agents/{{agent_id}}/hold-audio",
                [],
                resolved_config,
            )
            .add_header("xi-api-key", self._global_headers.get("xi-api-key"))
            .add_path("agent_id", agent_id)
            .serialize()
            .set_method("POST")
            .set_body(request_body, "multipart/form-data")
        )

        response, status, _ = self.send_request(serialized_request)
        return _typing_cast(
            PostAgentHoldAudioResponseModel,
            (
                None
                if response in (b"", "")
                else (
                    PostAgentHoldAudioResponseModel.model_validate(response)
                    if should_validate_response(resolved_config)
                    else construct_lenient(PostAgentHoldAudioResponseModel, response)
                )
            ),
        )

    @cast_models
    def delete(
        self, agent_id: str, *, request_options: Optional[RequestOptions] = None
    ) -> DeleteAgentHoldAudioResponseModel:
        """
        Removes the agent's custom hold audio; queued callers hear the default hold tone again.

        Parameters
        ----------
        agent_id : str
            The id of an agent. This is returned on agent creation.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        DeleteAgentHoldAudioResponseModel
            Successful Response

        Examples
        --------
        from elevenlabs import ElevenLabs
        from elevenlabs.environment import ElevenLabsEnvironment

        client = ElevenLabs(
            environment=ElevenLabsEnvironment.PRODUCTION,
        )
        client.agents.hold_audio.delete(
            agent_id="agent_3701k3ttaq12ewp8b7qv5rfyszkz",
        )
        """

        Validator(str).validate(agent_id, "agent_id")

        resolved_config = self._get_resolved_config(
            self._delete_config, request_options
        )

        serialized_request = (
            Serializer(
                f"{self._resolve_base_url(resolved_config) or ElevenLabsEnvironment.DEFAULT.url}/v1/convai/agents/{{agent_id}}/hold-audio",
                [],
                resolved_config,
            )
            .add_header("xi-api-key", self._global_headers.get("xi-api-key"))
            .add_path("agent_id", agent_id)
            .serialize()
            .set_method("DELETE")
        )

        response, status, _ = self.send_request(serialized_request)
        return _typing_cast(
            DeleteAgentHoldAudioResponseModel,
            (
                None
                if response in (b"", "")
                else (
                    DeleteAgentHoldAudioResponseModel.model_validate(response)
                    if should_validate_response(resolved_config)
                    else construct_lenient(DeleteAgentHoldAudioResponseModel, response)
                )
            ),
        )


class RawHoldAudioClient:
    """
    Raw-response client for HoldAudioClient.

    Each method delegates to the matching :class:`HoldAudioClient` method and wraps the result in
    an ``HttpResponse[T]`` so callers can read ``.data`` alongside ``.status_code`` and
    ``.headers``.
    """

    def __init__(self, client: HoldAudioClient):
        self._client = client
        self._client_wrapper = client._client_wrapper

    def create(
        self,
        agent_id: str,
        *,
        hold_audio_file: CoreFile,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[PostAgentHoldAudioResponseModel]:
        data = HoldAudioClient.create(
            self._client,
            agent_id,
            hold_audio_file=hold_audio_file,
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)

    def delete(
        self, agent_id: str, *, request_options: Optional[RequestOptions] = None
    ) -> HttpResponse[DeleteAgentHoldAudioResponseModel]:
        data = HoldAudioClient.delete(
            self._client, agent_id, request_options=request_options
        )
        return HttpResponse(data=data, response=self._client._last_response)


class AsyncHoldAudioClient(HoldAudioClient):
    """
    Async wrapper for HoldAudioClient. Mirrors the sync client's endpoints (awaitable) and, for a
    resource with sub-resources, its lazy child accessors (returning the async child clients).
    """

    @property
    def with_raw_response(self) -> "AsyncRawHoldAudioClient":  # type: ignore[override]
        """
        Returns an async raw-response client whose methods mirror this resource but return
        ``HttpResponse[T]`` (parsed body plus the raw status code and headers).
        """
        return AsyncRawHoldAudioClient(self)

    def create(  # type: ignore[override]
        self,
        agent_id: str,
        *,
        hold_audio_file: CoreFile,
        request_options: Optional[RequestOptions] = None,
    ) -> Awaitable[PostAgentHoldAudioResponseModel]:
        """
        Sets the custom hold audio played on loop to callers waiting in the agent's concurrency wait queue. Replaces any previously uploaded clip.

        Parameters
        ----------
        agent_id : str
            The id of an agent. This is returned on agent creation.

        hold_audio_file : core.File
            An MP3 or WAV file played on loop to callers waiting in the agent's concurrency wait queue. Maximum size 40 MB, maximum duration 180 seconds.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PostAgentHoldAudioResponseModel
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
            await client.agents.hold_audio.create(
                agent_id="agent_3701k3ttaq12ewp8b7qv5rfyszkz",
                hold_audio_file="hold_audio_file",
            )


        asyncio.run(main())
        """
        return to_async(super().create)(
            agent_id, hold_audio_file=hold_audio_file, request_options=request_options
        )

    def delete(  # type: ignore[override]
        self, agent_id: str, *, request_options: Optional[RequestOptions] = None
    ) -> Awaitable[DeleteAgentHoldAudioResponseModel]:
        """
        Removes the agent's custom hold audio; queued callers hear the default hold tone again.

        Parameters
        ----------
        agent_id : str
            The id of an agent. This is returned on agent creation.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        DeleteAgentHoldAudioResponseModel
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
            await client.agents.hold_audio.delete(
                agent_id="agent_3701k3ttaq12ewp8b7qv5rfyszkz",
            )


        asyncio.run(main())
        """
        return to_async(super().delete)(agent_id, request_options=request_options)


class AsyncRawHoldAudioClient:
    """
    Async raw-response client for AsyncHoldAudioClient.
    """

    def __init__(self, client: AsyncHoldAudioClient):
        self._client = client
        self._client_wrapper = client._client_wrapper

    async def create(
        self,
        agent_id: str,
        *,
        hold_audio_file: CoreFile,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[PostAgentHoldAudioResponseModel]:
        data = await AsyncHoldAudioClient.create(
            self._client,
            agent_id,
            hold_audio_file=hold_audio_file,
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)

    async def delete(
        self, agent_id: str, *, request_options: Optional[RequestOptions] = None
    ) -> HttpResponse[DeleteAgentHoldAudioResponseModel]:
        data = await AsyncHoldAudioClient.delete(
            self._client, agent_id, request_options=request_options
        )
        return HttpResponse(data=data, response=self._client._last_response)
