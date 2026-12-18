from typing import Any, Optional, cast as _typing_cast, Union
from ...services.utils.validator import Validator
from ...services.utils.base_service import BaseService
from ...types.utils.sentinel import SENTINEL
from ...types.utils.cast_models import cast_models
from ...types.utils.base_model import construct_lenient
from ...types.media_generation_response import MediaGenerationResponse_adapter
from ...types import (
    HttpValidationError,
    ListStatusQueryParameter1,
    MediaGenerationCreateResponse,
    MediaGenerationListResponse,
    MediaGenerationResponse,
    TextToSpeechGenerationRequest,
)
from ...net.transport.serializer import Serializer
from ...net.transport.http_response import HttpResponse
from ...net.sdk_config import should_validate_response
from ...net.sdk_config import SdkConfig
from ...net.environment.environment import ElevenLabsEnvironment
from ...core.request_options import RequestOptions
from ...services.async_.utils.to_async import to_async
from typing import Awaitable


class TextToSpeechClient(BaseService):
    """
    Fern-style resource client for TextToSpeechClient.
    Exposes this resource's endpoints and, when the resource has sub-resources, lazy
    accessors to its child clients (`client.<parent>.<child>.method(...)`).
    Inherits authentication, base-url and request handling from BaseService.
    """

    def __init__(self, *args, **kwargs):
        """Initialize the resource client, its child clients and method-level configs."""
        super().__init__(*args, **kwargs)
        self._raw_client = self.with_raw_response
        self._list_config: SdkConfig = {}
        self._create_config: SdkConfig = {}
        self._get_config: SdkConfig = {}

    def set_list_config(self, config: SdkConfig):
        """
        Sets method-level configuration for list.

        :param SdkConfig config: Configuration dictionary to override service-level defaults.
        :return: The service instance for method chaining.
        """
        self._list_config = config
        return self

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

    @property
    def with_raw_response(self) -> "RawTextToSpeechClient":
        """
        Returns a raw-response client whose methods mirror this resource but return
        ``HttpResponse[T]`` (parsed body plus the raw status code and headers) instead of
        the bare deserialized body.
        """
        return RawTextToSpeechClient(self)

    @cast_models
    def list(
        self,
        *,
        cursor: Union[str, None] = SENTINEL,
        page_size: Union[int, None] = SENTINEL,
        status: Union[ListStatusQueryParameter1, None] = SENTINEL,
        model_id: Union[str, None] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> MediaGenerationListResponse:
        """
        List the speech generations created through this API, newest first.

        Parameters
        ----------
        cursor : typing.Optional[str]
            Pagination cursor: the `next_cursor` value of the previous page's response. Omit it for the first page.

        page_size : typing.Optional[int]
            How many generations to return per page.

        status : typing.Optional[ListStatusQueryParameter1]
            Only return generations with this lifecycle status.

        model_id : typing.Optional[str]
            Only return generations of this model.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        MediaGenerationListResponse
            Successful Response

        Examples
        --------
        from elevenlabs import ElevenLabs
        from elevenlabs.environment import ElevenLabsEnvironment
        from elevenlabs.types import ListStatusQueryParameter1

        client = ElevenLabs(
            environment=ElevenLabsEnvironment.PRODUCTION,
        )
        client.flows.text_to_speech.list(
            cursor="cursor",
            page_size=30,
            status="pending",
            model_id="model_id",
        )
        """

        Validator(str).is_optional().is_nullable().validate(cursor, "cursor")
        Validator(int).is_optional().is_nullable().validate(page_size, "page_size")
        Validator(ListStatusQueryParameter1).is_optional().is_nullable().validate(
            status, "status"
        )
        Validator(str).is_optional().is_nullable().validate(model_id, "model_id")

        resolved_config = self._get_resolved_config(self._list_config, request_options)

        serialized_request = (
            Serializer(
                f"{self._resolve_base_url(resolved_config) or ElevenLabsEnvironment.DEFAULT.url}/v1/flows/text-to-speech",
                [],
                resolved_config,
            )
            .add_header("xi-api-key", self._global_headers.get("xi-api-key"))
            .add_query("cursor", cursor)
            .add_query("page_size", page_size)
            .add_query("status", status)
            .add_query("model_id", model_id)
            .serialize()
            .set_method("GET")
        )

        response, _response_status, _ = self.send_request(serialized_request)
        return _typing_cast(
            MediaGenerationListResponse,
            (
                None
                if response in (b"", "")
                else (
                    MediaGenerationListResponse.model_validate(response)
                    if should_validate_response(resolved_config)
                    else construct_lenient(MediaGenerationListResponse, response)
                )
            ),
        )

    @cast_models
    def create(
        self,
        *,
        request: TextToSpeechGenerationRequest,
        request_options: Optional[RequestOptions] = None,
    ) -> MediaGenerationCreateResponse:
        """
        Start a speech generation with the selected model. Charged per character via text-to-speech billing. Use this over `/v1/text-to-speech` for the asynchronous generation lifecycle or for models not offered there; for direct, synchronous speech synthesis, prefer `/v1/text-to-speech`.

        Parameters
        ----------
        request : TextToSpeechGenerationRequest

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        MediaGenerationCreateResponse
            Successful Response

        Examples
        --------
        from elevenlabs import ElevenLabs
        from elevenlabs.environment import ElevenLabsEnvironment
        from elevenlabs.types import ElevenFlashV25Request

        client = ElevenLabs(
            environment=ElevenLabsEnvironment.PRODUCTION,
        )
        client.flows.text_to_speech.create(
            request=ElevenFlashV25Request(
                text="The first move is what sets everything in motion.",
                voice="JBFqnCBsd6RMkjVDRZzb",
                model_id="eleven_flash_v2_5"
            ),
        )
        """

        resolved_config = self._get_resolved_config(
            self._create_config, request_options
        )

        request_body = request
        Validator(TextToSpeechGenerationRequest).validate(request_body, "request_body")
        serialized_request = (
            Serializer(
                f"{self._resolve_base_url(resolved_config) or ElevenLabsEnvironment.DEFAULT.url}/v1/flows/text-to-speech",
                [],
                resolved_config,
            )
            .add_header("xi-api-key", self._global_headers.get("xi-api-key"))
            .serialize()
            .set_method("POST")
            .set_body(request_body)
        )

        response, status, _ = self.send_request(serialized_request)
        return _typing_cast(
            MediaGenerationCreateResponse,
            (
                None
                if response in (b"", "")
                else (
                    MediaGenerationCreateResponse.model_validate(response)
                    if should_validate_response(resolved_config)
                    else construct_lenient(MediaGenerationCreateResponse, response)
                )
            ),
        )

    @cast_models
    def get(
        self, generation_id: str, *, request_options: Optional[RequestOptions] = None
    ) -> MediaGenerationResponse:
        """
        Retrieve the status of a speech generation, and retrieve its output URL once completed.

        Parameters
        ----------
        generation_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        MediaGenerationResponse
            Successful Response

        Examples
        --------
        from elevenlabs import ElevenLabs
        from elevenlabs.environment import ElevenLabsEnvironment

        client = ElevenLabs(
            environment=ElevenLabsEnvironment.PRODUCTION,
        )
        client.flows.text_to_speech.get(
            generation_id="generation_id",
        )
        """

        Validator(str).validate(generation_id, "generation_id")

        resolved_config = self._get_resolved_config(self._get_config, request_options)

        serialized_request = (
            Serializer(
                f"{self._resolve_base_url(resolved_config) or ElevenLabsEnvironment.DEFAULT.url}/v1/flows/text-to-speech/{{generation_id}}",
                [],
                resolved_config,
            )
            .add_header("xi-api-key", self._global_headers.get("xi-api-key"))
            .add_path("generation_id", generation_id)
            .serialize()
            .set_method("GET")
        )

        response, status, _ = self.send_request(serialized_request)
        return _typing_cast(
            MediaGenerationResponse,
            (
                None
                if response in (b"", "")
                else (
                    MediaGenerationResponse_adapter.validate_python(response)
                    if should_validate_response(resolved_config)
                    else construct_lenient(MediaGenerationResponse, response)
                )
            ),
        )


class RawTextToSpeechClient:
    """
    Raw-response client for TextToSpeechClient.

    Each method delegates to the matching :class:`TextToSpeechClient` method and wraps the result in
    an ``HttpResponse[T]`` so callers can read ``.data`` alongside ``.status_code`` and
    ``.headers``.
    """

    def __init__(self, client: TextToSpeechClient):
        self._client = client
        self._client_wrapper = client._client_wrapper

    def list(
        self,
        *,
        cursor: Union[str, None] = SENTINEL,
        page_size: Union[int, None] = SENTINEL,
        status: Union[ListStatusQueryParameter1, None] = SENTINEL,
        model_id: Union[str, None] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[MediaGenerationListResponse]:
        data = TextToSpeechClient.list(
            self._client,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "cursor": cursor,
                        "page_size": page_size,
                        "status": status,
                        "model_id": model_id,
                    }.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)

    def create(
        self,
        *,
        request: TextToSpeechGenerationRequest,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[MediaGenerationCreateResponse]:
        data = TextToSpeechClient.create(
            self._client, request=request, request_options=request_options
        )
        return HttpResponse(data=data, response=self._client._last_response)

    def get(
        self, generation_id: str, *, request_options: Optional[RequestOptions] = None
    ) -> HttpResponse[MediaGenerationResponse]:
        data = TextToSpeechClient.get(
            self._client, generation_id, request_options=request_options
        )
        return HttpResponse(data=data, response=self._client._last_response)


class AsyncTextToSpeechClient(TextToSpeechClient):
    """
    Async wrapper for TextToSpeechClient. Mirrors the sync client's endpoints (awaitable) and, for a
    resource with sub-resources, its lazy child accessors (returning the async child clients).
    """

    @property
    def with_raw_response(self) -> "AsyncRawTextToSpeechClient":  # type: ignore[override]
        """
        Returns an async raw-response client whose methods mirror this resource but return
        ``HttpResponse[T]`` (parsed body plus the raw status code and headers).
        """
        return AsyncRawTextToSpeechClient(self)

    def list(  # type: ignore[override]
        self,
        *,
        cursor: Union[str, None] = SENTINEL,
        page_size: Union[int, None] = SENTINEL,
        status: Union[ListStatusQueryParameter1, None] = SENTINEL,
        model_id: Union[str, None] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> Awaitable[MediaGenerationListResponse]:
        """
        List the speech generations created through this API, newest first.

        Parameters
        ----------
        cursor : typing.Optional[str]
            Pagination cursor: the `next_cursor` value of the previous page's response. Omit it for the first page.

        page_size : typing.Optional[int]
            How many generations to return per page.

        status : typing.Optional[ListStatusQueryParameter1]
            Only return generations with this lifecycle status.

        model_id : typing.Optional[str]
            Only return generations of this model.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        MediaGenerationListResponse
            Successful Response

        Examples
        --------
        import asyncio

        from elevenlabs import AsyncElevenLabs
        from elevenlabs.environment import ElevenLabsEnvironment
        from elevenlabs.types import ListStatusQueryParameter1

        client = AsyncElevenLabs(
            environment=ElevenLabsEnvironment.PRODUCTION,
        )


        async def main() -> None:
            await client.flows.text_to_speech.list(
                cursor="cursor",
                page_size=30,
                status="pending",
                model_id="model_id",
            )


        asyncio.run(main())
        """
        return to_async(super().list)(
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "cursor": cursor,
                        "page_size": page_size,
                        "status": status,
                        "model_id": model_id,
                    }.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )

    def create(  # type: ignore[override]
        self,
        *,
        request: TextToSpeechGenerationRequest,
        request_options: Optional[RequestOptions] = None,
    ) -> Awaitable[MediaGenerationCreateResponse]:
        """
        Start a speech generation with the selected model. Charged per character via text-to-speech billing. Use this over `/v1/text-to-speech` for the asynchronous generation lifecycle or for models not offered there; for direct, synchronous speech synthesis, prefer `/v1/text-to-speech`.

        Parameters
        ----------
        request : TextToSpeechGenerationRequest

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        MediaGenerationCreateResponse
            Successful Response

        Examples
        --------
        import asyncio

        from elevenlabs import AsyncElevenLabs
        from elevenlabs.environment import ElevenLabsEnvironment
        from elevenlabs.types import ElevenFlashV25Request

        client = AsyncElevenLabs(
            environment=ElevenLabsEnvironment.PRODUCTION,
        )


        async def main() -> None:
            await client.flows.text_to_speech.create(
                request=ElevenFlashV25Request(
                    text="The first move is what sets everything in motion.",
                    voice="JBFqnCBsd6RMkjVDRZzb",
                    model_id="eleven_flash_v2_5"
                ),
            )


        asyncio.run(main())
        """
        return to_async(super().create)(
            request=request, request_options=request_options
        )

    def get(  # type: ignore[override]
        self, generation_id: str, *, request_options: Optional[RequestOptions] = None
    ) -> Awaitable[MediaGenerationResponse]:
        """
        Retrieve the status of a speech generation, and retrieve its output URL once completed.

        Parameters
        ----------
        generation_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        MediaGenerationResponse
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
            await client.flows.text_to_speech.get(
                generation_id="generation_id",
            )


        asyncio.run(main())
        """
        return to_async(super().get)(generation_id, request_options=request_options)


class AsyncRawTextToSpeechClient:
    """
    Async raw-response client for AsyncTextToSpeechClient.
    """

    def __init__(self, client: AsyncTextToSpeechClient):
        self._client = client
        self._client_wrapper = client._client_wrapper

    async def list(
        self,
        *,
        cursor: Union[str, None] = SENTINEL,
        page_size: Union[int, None] = SENTINEL,
        status: Union[ListStatusQueryParameter1, None] = SENTINEL,
        model_id: Union[str, None] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[MediaGenerationListResponse]:
        data = await AsyncTextToSpeechClient.list(
            self._client,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "cursor": cursor,
                        "page_size": page_size,
                        "status": status,
                        "model_id": model_id,
                    }.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)

    async def create(
        self,
        *,
        request: TextToSpeechGenerationRequest,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[MediaGenerationCreateResponse]:
        data = await AsyncTextToSpeechClient.create(
            self._client, request=request, request_options=request_options
        )
        return HttpResponse(data=data, response=self._client._last_response)

    async def get(
        self, generation_id: str, *, request_options: Optional[RequestOptions] = None
    ) -> HttpResponse[MediaGenerationResponse]:
        data = await AsyncTextToSpeechClient.get(
            self._client, generation_id, request_options=request_options
        )
        return HttpResponse(data=data, response=self._client._last_response)
