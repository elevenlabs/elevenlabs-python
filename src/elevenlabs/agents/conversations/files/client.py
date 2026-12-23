from typing import Any, Optional, cast as _typing_cast, Generator, Union
from ....services.utils.validator import Validator
from ....services.utils.base_service import BaseService
from ....types.utils.cast_models import cast_models
from ....types.utils.base_model import construct_lenient
from ....types.utils.base_model import build_request_model
from ....types import (
    BodyUploadFileV1ConvaiConversationsConversationIdFilesPost,
    ConvAiFileUploadResponseModel,
    HttpValidationError,
)
from ....net.transport.serializer import Serializer
from ....net.transport.http_response import HttpResponse
from ....net.sdk_config import should_validate_response
from ....net.sdk_config import SdkConfig
from ....net.environment.environment import ElevenLabsEnvironment
from ....core.request_options import RequestOptions
from ....core.file import File as CoreFile
from ....services.async_.utils.to_async import to_async
from typing import Awaitable, AsyncGenerator
import asyncio
import threading


class FilesClient(BaseService):
    """
    Fern-style resource client for FilesClient.
    Exposes this resource's endpoints and, when the resource has sub-resources, lazy
    accessors to its child clients (`client.<parent>.<child>.method(...)`).
    Inherits authentication, base-url and request handling from BaseService.
    """

    def __init__(self, *args, **kwargs):
        """Initialize the resource client, its child clients and method-level configs."""
        super().__init__(*args, **kwargs)
        self._raw_client = self.with_raw_response
        self._get_config: SdkConfig = {}
        self._delete_config: SdkConfig = {}
        self._create_config: SdkConfig = {}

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

    def set_create_config(self, config: SdkConfig):
        """
        Sets method-level configuration for create.

        :param SdkConfig config: Configuration dictionary to override service-level defaults.
        :return: The service instance for method chaining.
        """
        self._create_config = config
        return self

    @property
    def with_raw_response(self) -> "RawFilesClient":
        """
        Returns a raw-response client whose methods mirror this resource but return
        ``HttpResponse[T]`` (parsed body plus the raw status code and headers) instead of
        the bare deserialized body.
        """
        return RawFilesClient(self)

    @cast_models
    def get(
        self,
        conversation_id: str,
        file_id: str,
        *,
        request_options: Optional[RequestOptions] = None,
    ) -> Generator[bytes, None, None]:
        """
        Download a file the user attached to a conversation, including while the conversation is still active.

        Parameters
        ----------
        conversation_id : str
            The id of the conversation you're taking the action on.

        file_id : str
            The file ID returned when it was uploaded.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Iterator[bytes]
            Successful Response

        Examples
        --------
        from elevenlabs import ElevenLabs
        from elevenlabs.environment import ElevenLabsEnvironment

        client = ElevenLabs(
            environment=ElevenLabsEnvironment.PRODUCTION,
        )
        response = client.agents.conversations.files.get(
            conversation_id="21m00Tcm4TlvDq8ikWAM",
            file_id="file_id",
        )
        for chunk in response:
            print(chunk)
        """

        Validator(str).validate(conversation_id, "conversation_id")
        Validator(str).validate(file_id, "file_id")

        resolved_config = self._get_resolved_config(self._get_config, request_options)

        serialized_request = (
            Serializer(
                f"{self._resolve_base_url(resolved_config) or ElevenLabsEnvironment.DEFAULT.url}/v1/convai/conversations/{{conversation_id}}/files/{{file_id}}",
                [],
                resolved_config,
            )
            .add_header("xi-api-key", self._global_headers.get("xi-api-key"))
            .add_path("conversation_id", conversation_id)
            .add_path("file_id", file_id)
            .serialize()
            .set_method("GET")
            .set_binary_download()
        )

        for response, _, _ in self.stream_request(serialized_request):
            yield response

    @cast_models
    def delete(
        self,
        conversation_id: str,
        file_id: str,
        *,
        request_options: Optional[RequestOptions] = None,
    ) -> ConvAiFileUploadResponseModel:
        """
        Remove a file upload from a conversation. Only possible if the file hasn't already been used in the conversation.

        Parameters
        ----------
        conversation_id : str

        file_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ConvAiFileUploadResponseModel
            Successful Response

        Examples
        --------
        from elevenlabs import ElevenLabs
        from elevenlabs.environment import ElevenLabsEnvironment

        client = ElevenLabs(
            environment=ElevenLabsEnvironment.PRODUCTION,
        )
        client.agents.conversations.files.delete(
            file_id="file_id",
            conversation_id="conversation_id",
        )
        """

        Validator(str).validate(file_id, "file_id")
        Validator(str).validate(conversation_id, "conversation_id")

        resolved_config = self._get_resolved_config(
            self._delete_config, request_options
        )

        serialized_request = (
            Serializer(
                f"{self._resolve_base_url(resolved_config) or ElevenLabsEnvironment.DEFAULT.url}/v1/convai/conversations/{{conversation_id}}/files/{{file_id}}",
                [],
                resolved_config,
            )
            .add_header("xi-api-key", self._global_headers.get("xi-api-key"))
            .add_path("file_id", file_id)
            .add_path("conversation_id", conversation_id)
            .serialize()
            .set_method("DELETE")
        )

        response, status, _ = self.send_request(serialized_request)
        return _typing_cast(
            ConvAiFileUploadResponseModel,
            (
                None
                if response in (b"", "")
                else (
                    ConvAiFileUploadResponseModel.model_validate(response)
                    if should_validate_response(resolved_config)
                    else construct_lenient(ConvAiFileUploadResponseModel, response)
                )
            ),
        )

    @cast_models
    def create(
        self,
        conversation_id: str,
        *,
        file: CoreFile,
        request_options: Optional[RequestOptions] = None,
    ) -> ConvAiFileUploadResponseModel:
        """
        Upload an image, PDF, or text file for a conversation. Returns a unique file ID that can be used to reference the file in the conversation.

        Parameters
        ----------
        conversation_id : str

        file : core.File
            Image, PDF, or text file to upload

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ConvAiFileUploadResponseModel
            Successful Response

        Examples
        --------
        from elevenlabs import ElevenLabs
        from elevenlabs.environment import ElevenLabsEnvironment

        client = ElevenLabs(
            environment=ElevenLabsEnvironment.PRODUCTION,
        )
        client.agents.conversations.files.create(
            conversation_id="conversation_id",
            file="file",
        )
        """

        Validator(str).validate(conversation_id, "conversation_id")

        resolved_config = self._get_resolved_config(
            self._create_config, request_options
        )

        request_body = build_request_model(
            BodyUploadFileV1ConvaiConversationsConversationIdFilesPost, file=file
        )
        Validator(BodyUploadFileV1ConvaiConversationsConversationIdFilesPost).validate(
            request_body, "request_body"
        )
        serialized_request = (
            Serializer(
                f"{self._resolve_base_url(resolved_config) or ElevenLabsEnvironment.DEFAULT.url}/v1/convai/conversations/{{conversation_id}}/files",
                [],
                resolved_config,
            )
            .add_header("xi-api-key", self._global_headers.get("xi-api-key"))
            .add_path("conversation_id", conversation_id)
            .serialize()
            .set_method("POST")
            .set_body(request_body, "multipart/form-data")
        )

        response, status, _ = self.send_request(serialized_request)
        return _typing_cast(
            ConvAiFileUploadResponseModel,
            (
                None
                if response in (b"", "")
                else (
                    ConvAiFileUploadResponseModel.model_validate(response)
                    if should_validate_response(resolved_config)
                    else construct_lenient(ConvAiFileUploadResponseModel, response)
                )
            ),
        )


class RawFilesClient:
    """
    Raw-response client for FilesClient.

    Each method delegates to the matching :class:`FilesClient` method and wraps the result in
    an ``HttpResponse[T]`` so callers can read ``.data`` alongside ``.status_code`` and
    ``.headers``.
    """

    def __init__(self, client: FilesClient):
        self._client = client
        self._client_wrapper = client._client_wrapper

    def get(
        self,
        conversation_id: str,
        file_id: str,
        *,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[Generator[bytes, None, None]]:
        _call_client = self._client._for_one_call()
        data = FilesClient.get(
            _call_client, conversation_id, file_id, request_options=request_options
        )
        return HttpResponse(
            data=data, response_source=lambda: _call_client._last_response
        )

    def delete(
        self,
        conversation_id: str,
        file_id: str,
        *,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[ConvAiFileUploadResponseModel]:
        data = FilesClient.delete(
            self._client, conversation_id, file_id, request_options=request_options
        )
        return HttpResponse(data=data, response=self._client._last_response)

    def create(
        self,
        conversation_id: str,
        *,
        file: CoreFile,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[ConvAiFileUploadResponseModel]:
        data = FilesClient.create(
            self._client, conversation_id, file=file, request_options=request_options
        )
        return HttpResponse(data=data, response=self._client._last_response)


class AsyncFilesClient(FilesClient):
    """
    Async wrapper for FilesClient. Mirrors the sync client's endpoints (awaitable) and, for a
    resource with sub-resources, its lazy child accessors (returning the async child clients).
    """

    @property
    def with_raw_response(self) -> "AsyncRawFilesClient":  # type: ignore[override]
        """
        Returns an async raw-response client whose methods mirror this resource but return
        ``HttpResponse[T]`` (parsed body plus the raw status code and headers).
        """
        return AsyncRawFilesClient(self)

    def get(  # type: ignore[override]
        self,
        conversation_id: str,
        file_id: str,
        *,
        request_options: Optional[RequestOptions] = None,
    ) -> AsyncGenerator[bytes, None]:
        """
        Download a file the user attached to a conversation, including while the conversation is still active.

        Parameters
        ----------
        conversation_id : str
            The id of the conversation you're taking the action on.

        file_id : str
            The file ID returned when it was uploaded.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.AsyncIterator[bytes]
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
            async for chunk in client.agents.conversations.files.get(
                conversation_id="21m00Tcm4TlvDq8ikWAM",
                file_id="file_id",
            ):
                print(chunk)


        asyncio.run(main())
        """
        sync_generator = super().get(
            conversation_id, file_id, request_options=request_options
        )

        async def async_generator():
            exhausted = object()
            closing = threading.Event()

            def pull():
                try:
                    return next(sync_generator, exhausted)
                finally:
                    if closing.is_set():
                        sync_generator.close()

            try:
                while True:
                    item = await asyncio.to_thread(pull)
                    if item is exhausted:
                        return
                    yield item
            finally:
                closing.set()
                try:
                    sync_generator.close()
                except ValueError as error:
                    if "already executing" not in str(error):
                        raise

        return async_generator()

    def delete(  # type: ignore[override]
        self,
        conversation_id: str,
        file_id: str,
        *,
        request_options: Optional[RequestOptions] = None,
    ) -> Awaitable[ConvAiFileUploadResponseModel]:
        """
        Remove a file upload from a conversation. Only possible if the file hasn't already been used in the conversation.

        Parameters
        ----------
        conversation_id : str

        file_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ConvAiFileUploadResponseModel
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
            await client.agents.conversations.files.delete(
                file_id="file_id",
                conversation_id="conversation_id",
            )


        asyncio.run(main())
        """
        return to_async(super().delete)(
            conversation_id, file_id, request_options=request_options
        )

    def create(  # type: ignore[override]
        self,
        conversation_id: str,
        *,
        file: CoreFile,
        request_options: Optional[RequestOptions] = None,
    ) -> Awaitable[ConvAiFileUploadResponseModel]:
        """
        Upload an image, PDF, or text file for a conversation. Returns a unique file ID that can be used to reference the file in the conversation.

        Parameters
        ----------
        conversation_id : str

        file : core.File
            Image, PDF, or text file to upload

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ConvAiFileUploadResponseModel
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
            await client.agents.conversations.files.create(
                conversation_id="conversation_id",
                file="file",
            )


        asyncio.run(main())
        """
        return to_async(super().create)(
            conversation_id, file=file, request_options=request_options
        )


class AsyncRawFilesClient:
    """
    Async raw-response client for AsyncFilesClient.
    """

    def __init__(self, client: AsyncFilesClient):
        self._client = client
        self._client_wrapper = client._client_wrapper

    def get(
        self,
        conversation_id: str,
        file_id: str,
        *,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[AsyncGenerator[bytes, None]]:
        _call_client = self._client._for_one_call()
        data = AsyncFilesClient.get(
            _call_client, conversation_id, file_id, request_options=request_options
        )
        return HttpResponse(
            data=data, response_source=lambda: _call_client._last_response
        )

    async def delete(
        self,
        conversation_id: str,
        file_id: str,
        *,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[ConvAiFileUploadResponseModel]:
        data = await AsyncFilesClient.delete(
            self._client, conversation_id, file_id, request_options=request_options
        )
        return HttpResponse(data=data, response=self._client._last_response)

    async def create(
        self,
        conversation_id: str,
        *,
        file: CoreFile,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[ConvAiFileUploadResponseModel]:
        data = await AsyncFilesClient.create(
            self._client, conversation_id, file=file, request_options=request_options
        )
        return HttpResponse(data=data, response=self._client._last_response)
