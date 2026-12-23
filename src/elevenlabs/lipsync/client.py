from typing import Any, Optional, cast as _typing_cast, Union
from ..services.utils.validator import Validator
from ..services.utils.base_service import BaseService
from ..types.utils.sentinel import SENTINEL
from ..types.utils.cast_models import cast_models
from ..types.utils.base_model import construct_lenient
from ..types.utils.base_model import build_request_model
from ..types import (
    BodyCreateLipsyncJobV1LipsyncPost,
    BodyCreateLipsyncJobV1LipsyncPostModelId,
    HttpValidationError,
    LipsyncResponse,
)
from ..net.transport.serializer import Serializer
from ..net.transport.http_response import HttpResponse
from ..net.sdk_config import should_validate_response
from ..net.sdk_config import SdkConfig
from ..net.environment.environment import ElevenLabsEnvironment
from ..core.request_options import RequestOptions
from ..core.file import File as CoreFile
from ..services.async_.utils.to_async import to_async
from typing import Awaitable


class LipsyncClient(BaseService):
    """
    Fern-style resource client for LipsyncClient.
    Exposes this resource's endpoints and, when the resource has sub-resources, lazy
    accessors to its child clients (`client.<parent>.<child>.method(...)`).
    Inherits authentication, base-url and request handling from BaseService.
    """

    def __init__(self, *args, **kwargs):
        """Initialize the resource client, its child clients and method-level configs."""
        super().__init__(*args, **kwargs)
        self._raw_client = self.with_raw_response
        self._create_config: SdkConfig = {}
        self._get_config: SdkConfig = {}
        self._delete_config: SdkConfig = {}

    def set_create_config(self, config: SdkConfig):
        """
        Sets method-level configuration for create.

        :param SdkConfig config: Configuration dictionary to override service-level defaults.
        :return: The service instance for method chaining.
        """
        self._create_config = config
        return self

    def set_get_config(self, config: SdkConfig):
        """
        Sets method-level configuration for get.

        :param SdkConfig config: Configuration dictionary to override service-level defaults.
        :return: The service instance for method chaining.
        """
        self._get_config = config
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
    def with_raw_response(self) -> "RawLipsyncClient":
        """
        Returns a raw-response client whose methods mirror this resource but return
        ``HttpResponse[T]`` (parsed body plus the raw status code and headers) instead of
        the bare deserialized body.
        """
        return RawLipsyncClient(self)

    @cast_models
    def create(
        self,
        *,
        video_file: Union[CoreFile, None] = SENTINEL,
        video_url: Union[str, None] = SENTINEL,
        audio_file: Union[CoreFile, None] = SENTINEL,
        audio_url: Union[str, None] = SENTINEL,
        model_id: Optional[BodyCreateLipsyncJobV1LipsyncPostModelId] = SENTINEL,
        reference: Union[str, None] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> LipsyncResponse:
        """
        Create a lipsync job, which re-renders the speakers' lip movements in a video to match an audio track: the video's own audio, or separately supplied audio (`audio_file` or `audio_url`) that replaces it.

        Returns as soon as the job exists, before the media has been fetched. The job starts `preparing`, is `queued` until a lipsync worker picks it up, then `processing`; fetch it until it is `completed`, when `outputs.synced_video` holds the lipsynced video, `rejected` if the source can't be lipsynced, or `failed`.

        The video can be at most 60 minutes long. The lipsynced video keeps the source's resolution, up to 4K. Videos above 1080p can be at most 15 minutes long. A workspace can have at most 2 jobs in progress at once, or 5 on an enterprise plan.

        Parameters
        ----------
        video_file : typing.Optional[core.File]
            The video to lipsync, of at most 3 GiB and 60 minutes. Provide this or `video_url`, not both.

        video_url : typing.Optional[str]
            Public HTTP(S) URL the video is fetched from server-side, subject to the same limits as `video_file`. Provide this or `video_file`, not both.

        audio_file : typing.Optional[core.File]
            Optional audio to lipsync the video to, replacing its own audio track: an audio file, or a video file whose audio track is used, of at most 3 GiB. It must not be longer than the video. Provide at most one of this or `audio_url`.

        audio_url : typing.Optional[str]
            Public HTTP(S) URL of optional audio to lipsync the video to, fetched server-side, subject to the same limits as `audio_file`. Provide at most one of this or `audio_file`.

        model_id : typing.Optional[BodyCreateLipsyncJobV1LipsyncPostModelId]
            Identifier of the lipsync model to use.

        reference : typing.Optional[str]
            Optional free-form string (at most 500 characters) to identify the job on your end. Stored and echoed back verbatim; it does not affect the lipsync.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        LipsyncResponse
            Successful Response

        Examples
        --------
        from elevenlabs import ElevenLabs
        from elevenlabs.environment import ElevenLabsEnvironment

        client = ElevenLabs(
            environment=ElevenLabsEnvironment.PRODUCTION,
        )
        client.lipsync.create()
        """

        resolved_config = self._get_resolved_config(
            self._create_config, request_options
        )

        request_body = build_request_model(
            BodyCreateLipsyncJobV1LipsyncPost,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "video_file": video_file,
                        "video_url": video_url,
                        "audio_file": audio_file,
                        "audio_url": audio_url,
                        "model_id": model_id,
                        "reference": reference,
                    }.items()
                    if v is not SENTINEL
                }
            ),
        )
        Validator(BodyCreateLipsyncJobV1LipsyncPost).is_optional().validate(
            request_body, "request_body"
        )
        serialized_request = (
            Serializer(
                f"{self._resolve_base_url(resolved_config) or ElevenLabsEnvironment.DEFAULT.url}/v1/lipsync",
                [],
                resolved_config,
            )
            .add_header("xi-api-key", self._global_headers.get("xi-api-key"))
            .serialize()
            .set_method("POST")
            .set_body(request_body, "multipart/form-data")
        )

        response, status, _ = self.send_request(serialized_request)
        return _typing_cast(
            LipsyncResponse,
            (
                None
                if response in (b"", "")
                else (
                    LipsyncResponse.model_validate(response)
                    if should_validate_response(resolved_config)
                    else construct_lenient(LipsyncResponse, response)
                )
            ),
        )

    @cast_models
    def get(
        self, lipsync_id: str, *, request_options: Optional[RequestOptions] = None
    ) -> LipsyncResponse:
        """
        Get a lipsync job's status. Once it is `completed`, `outputs.synced_video` holds a signed download URL for the lipsynced video; if it `failed` or was `rejected`, `error` says why.

        Parameters
        ----------
        lipsync_id : str
            Identifier of the lipsync job to fetch.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        LipsyncResponse
            Successful Response

        Examples
        --------
        from elevenlabs import ElevenLabs
        from elevenlabs.environment import ElevenLabsEnvironment

        client = ElevenLabs(
            environment=ElevenLabsEnvironment.PRODUCTION,
        )
        client.lipsync.get(
            lipsync_id="lipsync_id",
        )
        """

        Validator(str).validate(lipsync_id, "lipsync_id")

        resolved_config = self._get_resolved_config(self._get_config, request_options)

        serialized_request = (
            Serializer(
                f"{self._resolve_base_url(resolved_config) or ElevenLabsEnvironment.DEFAULT.url}/v1/lipsync/{{lipsync_id}}",
                [],
                resolved_config,
            )
            .add_header("xi-api-key", self._global_headers.get("xi-api-key"))
            .add_path("lipsync_id", lipsync_id)
            .serialize()
            .set_method("GET")
        )

        response, status, _ = self.send_request(serialized_request)
        return _typing_cast(
            LipsyncResponse,
            (
                None
                if response in (b"", "")
                else (
                    LipsyncResponse.model_validate(response)
                    if should_validate_response(resolved_config)
                    else construct_lenient(LipsyncResponse, response)
                )
            ),
        )

    @cast_models
    def delete(
        self, lipsync_id: str, *, request_options: Optional[RequestOptions] = None
    ) -> None:
        """
        Delete a lipsync job and all of its media, including the lipsynced video. The job can no longer be fetched.

        Parameters
        ----------
        lipsync_id : str
            Identifier of the lipsync job to delete.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None
            Successful Response

        Examples
        --------
        from elevenlabs import ElevenLabs
        from elevenlabs.environment import ElevenLabsEnvironment

        client = ElevenLabs(
            environment=ElevenLabsEnvironment.PRODUCTION,
        )
        client.lipsync.delete(
            lipsync_id="lipsync_id",
        )
        """

        Validator(str).validate(lipsync_id, "lipsync_id")

        resolved_config = self._get_resolved_config(
            self._delete_config, request_options
        )

        serialized_request = (
            Serializer(
                f"{self._resolve_base_url(resolved_config) or ElevenLabsEnvironment.DEFAULT.url}/v1/lipsync/{{lipsync_id}}",
                [],
                resolved_config,
            )
            .add_header("xi-api-key", self._global_headers.get("xi-api-key"))
            .add_path("lipsync_id", lipsync_id)
            .serialize()
            .set_method("DELETE")
        )

        response, status, content = self.send_request(serialized_request)


class RawLipsyncClient:
    """
    Raw-response client for LipsyncClient.

    Each method delegates to the matching :class:`LipsyncClient` method and wraps the result in
    an ``HttpResponse[T]`` so callers can read ``.data`` alongside ``.status_code`` and
    ``.headers``.
    """

    def __init__(self, client: LipsyncClient):
        self._client = client
        self._client_wrapper = client._client_wrapper

    def create(
        self,
        *,
        video_file: Union[CoreFile, None] = SENTINEL,
        video_url: Union[str, None] = SENTINEL,
        audio_file: Union[CoreFile, None] = SENTINEL,
        audio_url: Union[str, None] = SENTINEL,
        model_id: Optional[BodyCreateLipsyncJobV1LipsyncPostModelId] = SENTINEL,
        reference: Union[str, None] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[LipsyncResponse]:
        data = LipsyncClient.create(
            self._client,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "video_file": video_file,
                        "video_url": video_url,
                        "audio_file": audio_file,
                        "audio_url": audio_url,
                        "model_id": model_id,
                        "reference": reference,
                    }.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)

    def get(
        self, lipsync_id: str, *, request_options: Optional[RequestOptions] = None
    ) -> HttpResponse[LipsyncResponse]:
        data = LipsyncClient.get(
            self._client, lipsync_id, request_options=request_options
        )
        return HttpResponse(data=data, response=self._client._last_response)

    def delete(
        self, lipsync_id: str, *, request_options: Optional[RequestOptions] = None
    ) -> HttpResponse[None]:
        LipsyncClient.delete(self._client, lipsync_id, request_options=request_options)
        return HttpResponse(data=None, response=self._client._last_response)


class AsyncLipsyncClient(LipsyncClient):
    """
    Async wrapper for LipsyncClient. Mirrors the sync client's endpoints (awaitable) and, for a
    resource with sub-resources, its lazy child accessors (returning the async child clients).
    """

    @property
    def with_raw_response(self) -> "AsyncRawLipsyncClient":  # type: ignore[override]
        """
        Returns an async raw-response client whose methods mirror this resource but return
        ``HttpResponse[T]`` (parsed body plus the raw status code and headers).
        """
        return AsyncRawLipsyncClient(self)

    def create(  # type: ignore[override]
        self,
        *,
        video_file: Union[CoreFile, None] = SENTINEL,
        video_url: Union[str, None] = SENTINEL,
        audio_file: Union[CoreFile, None] = SENTINEL,
        audio_url: Union[str, None] = SENTINEL,
        model_id: Optional[BodyCreateLipsyncJobV1LipsyncPostModelId] = SENTINEL,
        reference: Union[str, None] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> Awaitable[LipsyncResponse]:
        """
        Create a lipsync job, which re-renders the speakers' lip movements in a video to match an audio track: the video's own audio, or separately supplied audio (`audio_file` or `audio_url`) that replaces it.

        Returns as soon as the job exists, before the media has been fetched. The job starts `preparing`, is `queued` until a lipsync worker picks it up, then `processing`; fetch it until it is `completed`, when `outputs.synced_video` holds the lipsynced video, `rejected` if the source can't be lipsynced, or `failed`.

        The video can be at most 60 minutes long. The lipsynced video keeps the source's resolution, up to 4K. Videos above 1080p can be at most 15 minutes long. A workspace can have at most 2 jobs in progress at once, or 5 on an enterprise plan.

        Parameters
        ----------
        video_file : typing.Optional[core.File]
            The video to lipsync, of at most 3 GiB and 60 minutes. Provide this or `video_url`, not both.

        video_url : typing.Optional[str]
            Public HTTP(S) URL the video is fetched from server-side, subject to the same limits as `video_file`. Provide this or `video_file`, not both.

        audio_file : typing.Optional[core.File]
            Optional audio to lipsync the video to, replacing its own audio track: an audio file, or a video file whose audio track is used, of at most 3 GiB. It must not be longer than the video. Provide at most one of this or `audio_url`.

        audio_url : typing.Optional[str]
            Public HTTP(S) URL of optional audio to lipsync the video to, fetched server-side, subject to the same limits as `audio_file`. Provide at most one of this or `audio_file`.

        model_id : typing.Optional[BodyCreateLipsyncJobV1LipsyncPostModelId]
            Identifier of the lipsync model to use.

        reference : typing.Optional[str]
            Optional free-form string (at most 500 characters) to identify the job on your end. Stored and echoed back verbatim; it does not affect the lipsync.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        LipsyncResponse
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
            await client.lipsync.create()


        asyncio.run(main())
        """
        return to_async(super().create)(
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "video_file": video_file,
                        "video_url": video_url,
                        "audio_file": audio_file,
                        "audio_url": audio_url,
                        "model_id": model_id,
                        "reference": reference,
                    }.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )

    def get(  # type: ignore[override]
        self, lipsync_id: str, *, request_options: Optional[RequestOptions] = None
    ) -> Awaitable[LipsyncResponse]:
        """
        Get a lipsync job's status. Once it is `completed`, `outputs.synced_video` holds a signed download URL for the lipsynced video; if it `failed` or was `rejected`, `error` says why.

        Parameters
        ----------
        lipsync_id : str
            Identifier of the lipsync job to fetch.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        LipsyncResponse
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
            await client.lipsync.get(
                lipsync_id="lipsync_id",
            )


        asyncio.run(main())
        """
        return to_async(super().get)(lipsync_id, request_options=request_options)

    def delete(  # type: ignore[override]
        self, lipsync_id: str, *, request_options: Optional[RequestOptions] = None
    ) -> Awaitable[None]:
        """
        Delete a lipsync job and all of its media, including the lipsynced video. The job can no longer be fetched.

        Parameters
        ----------
        lipsync_id : str
            Identifier of the lipsync job to delete.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None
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
            await client.lipsync.delete(
                lipsync_id="lipsync_id",
            )


        asyncio.run(main())
        """
        return to_async(super().delete)(lipsync_id, request_options=request_options)


class AsyncRawLipsyncClient:
    """
    Async raw-response client for AsyncLipsyncClient.
    """

    def __init__(self, client: AsyncLipsyncClient):
        self._client = client
        self._client_wrapper = client._client_wrapper

    async def create(
        self,
        *,
        video_file: Union[CoreFile, None] = SENTINEL,
        video_url: Union[str, None] = SENTINEL,
        audio_file: Union[CoreFile, None] = SENTINEL,
        audio_url: Union[str, None] = SENTINEL,
        model_id: Optional[BodyCreateLipsyncJobV1LipsyncPostModelId] = SENTINEL,
        reference: Union[str, None] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[LipsyncResponse]:
        data = await AsyncLipsyncClient.create(
            self._client,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "video_file": video_file,
                        "video_url": video_url,
                        "audio_file": audio_file,
                        "audio_url": audio_url,
                        "model_id": model_id,
                        "reference": reference,
                    }.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)

    async def get(
        self, lipsync_id: str, *, request_options: Optional[RequestOptions] = None
    ) -> HttpResponse[LipsyncResponse]:
        data = await AsyncLipsyncClient.get(
            self._client, lipsync_id, request_options=request_options
        )
        return HttpResponse(data=data, response=self._client._last_response)

    async def delete(
        self, lipsync_id: str, *, request_options: Optional[RequestOptions] = None
    ) -> HttpResponse[None]:
        await AsyncLipsyncClient.delete(
            self._client, lipsync_id, request_options=request_options
        )
        return HttpResponse(data=None, response=self._client._last_response)
