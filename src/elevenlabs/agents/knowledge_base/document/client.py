from typing import Any, Optional, cast as _typing_cast, Union
from ....services.utils.validator import Validator
from ....services.utils.base_service import BaseService
from ....types.utils.cast_models import cast_models
from ....types.utils.base_model import construct_lenient
from ....types.utils.base_model import build_request_model
from ....types.update_file_document_response import UpdateFileDocumentResponse_adapter
from ....types.refresh_document_response import RefreshDocumentResponse_adapter
from ....types import (
    BodyUpdateFileDocumentV1ConvaiKnowledgeBaseDocumentationIdUpdateFilePatch,
    EmbeddingModelEnum,
    HttpValidationError,
    RagDocumentIndexResponseModel,
    RagIndexRequestModel,
    RefreshDocumentResponse,
    UpdateFileDocumentResponse,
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


class DocumentClient(BaseService):
    """
    Fern-style resource client for DocumentClient.
    Exposes this resource's endpoints and, when the resource has sub-resources, lazy
    accessors to its child clients (`client.<parent>.<child>.method(...)`).
    Inherits authentication, base-url and request handling from BaseService.
    """

    def __init__(self, *args, **kwargs):
        """Initialize the resource client, its child clients and method-level configs."""
        super().__init__(*args, **kwargs)
        self._raw_client = self.with_raw_response
        self._update_file_config: SdkConfig = {}
        self._refresh_config: SdkConfig = {}
        self._compute_rag_index_config: SdkConfig = {}

    def set_update_file_config(self, config: SdkConfig):
        """
        Sets method-level configuration for update_file.

        :param SdkConfig config: Configuration dictionary to override service-level defaults.
        :return: The service instance for method chaining.
        """
        self._update_file_config = config
        return self

    def set_refresh_config(self, config: SdkConfig):
        """
        Sets method-level configuration for refresh.

        :param SdkConfig config: Configuration dictionary to override service-level defaults.
        :return: The service instance for method chaining.
        """
        self._refresh_config = config
        return self

    def set_compute_rag_index_config(self, config: SdkConfig):
        """
        Sets method-level configuration for compute_rag_index.

        :param SdkConfig config: Configuration dictionary to override service-level defaults.
        :return: The service instance for method chaining.
        """
        self._compute_rag_index_config = config
        return self

    @property
    def with_raw_response(self) -> "RawDocumentClient":
        """
        Returns a raw-response client whose methods mirror this resource but return
        ``HttpResponse[T]`` (parsed body plus the raw status code and headers) instead of
        the bare deserialized body.
        """
        return RawDocumentClient(self)

    @cast_models
    def update_file(
        self,
        documentation_id: str,
        *,
        file: CoreFile,
        request_options: Optional[RequestOptions] = None,
    ) -> UpdateFileDocumentResponse:
        """
        Update the source file of a file document. The document name, content, and metadata are updated to reflect the new file. Any manual content edits will be overwritten.

        Parameters
        ----------
        documentation_id : str
            The id of a document from the knowledge base. This is returned on document addition.

        file : core.File
            Documentation that the agent will have access to in order to interact with users.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        UpdateFileDocumentResponse
            Successful Response

        Examples
        --------
        from elevenlabs import ElevenLabs
        from elevenlabs.environment import ElevenLabsEnvironment

        client = ElevenLabs(
            environment=ElevenLabsEnvironment.PRODUCTION,
        )
        client.agents.knowledge_base.document.update_file(
            documentation_id="21m00Tcm4TlvDq8ikWAM",
            file="file",
        )
        """

        Validator(str).validate(documentation_id, "documentation_id")

        resolved_config = self._get_resolved_config(
            self._update_file_config, request_options
        )

        request_body = build_request_model(
            BodyUpdateFileDocumentV1ConvaiKnowledgeBaseDocumentationIdUpdateFilePatch,
            file=file,
        )
        Validator(
            BodyUpdateFileDocumentV1ConvaiKnowledgeBaseDocumentationIdUpdateFilePatch
        ).validate(request_body, "request_body")
        serialized_request = (
            Serializer(
                f"{self._resolve_base_url(resolved_config) or ElevenLabsEnvironment.DEFAULT.url}/v1/convai/knowledge-base/{{documentation_id}}/update-file",
                [],
                resolved_config,
            )
            .add_header("xi-api-key", self._global_headers.get("xi-api-key"))
            .add_path("documentation_id", documentation_id)
            .serialize()
            .set_method("PATCH")
            .set_body(request_body, "multipart/form-data")
        )

        response, status, _ = self.send_request(serialized_request)
        return _typing_cast(
            UpdateFileDocumentResponse,
            (
                None
                if response in (b"", "")
                else (
                    UpdateFileDocumentResponse_adapter.validate_python(response)
                    if should_validate_response(resolved_config)
                    else construct_lenient(UpdateFileDocumentResponse, response)
                )
            ),
        )

    @cast_models
    def refresh(
        self, documentation_id: str, *, request_options: Optional[RequestOptions] = None
    ) -> RefreshDocumentResponse:
        """
        Manually refresh a URL document by re-fetching its content from the source URL.

        Parameters
        ----------
        documentation_id : str
            The id of a document from the knowledge base. This is returned on document addition.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        RefreshDocumentResponse
            Successful Response

        Examples
        --------
        from elevenlabs import ElevenLabs
        from elevenlabs.environment import ElevenLabsEnvironment

        client = ElevenLabs(
            environment=ElevenLabsEnvironment.PRODUCTION,
        )
        client.agents.knowledge_base.document.refresh(
            documentation_id="21m00Tcm4TlvDq8ikWAM",
        )
        """

        Validator(str).validate(documentation_id, "documentation_id")

        resolved_config = self._get_resolved_config(
            self._refresh_config, request_options
        )

        serialized_request = (
            Serializer(
                f"{self._resolve_base_url(resolved_config) or ElevenLabsEnvironment.DEFAULT.url}/v1/convai/knowledge-base/{{documentation_id}}/refresh",
                [],
                resolved_config,
            )
            .add_header("xi-api-key", self._global_headers.get("xi-api-key"))
            .add_path("documentation_id", documentation_id)
            .serialize()
            .set_method("POST")
        )

        response, status, _ = self.send_request(serialized_request)
        return _typing_cast(
            RefreshDocumentResponse,
            (
                None
                if response in (b"", "")
                else (
                    RefreshDocumentResponse_adapter.validate_python(response)
                    if should_validate_response(resolved_config)
                    else construct_lenient(RefreshDocumentResponse, response)
                )
            ),
        )

    @cast_models
    def compute_rag_index(
        self,
        documentation_id: str,
        *,
        model: EmbeddingModelEnum,
        request_options: Optional[RequestOptions] = None,
    ) -> RagDocumentIndexResponseModel:
        """
        In case the document is not RAG indexed, it triggers rag indexing task, otherwise it just returns the current status.

        Parameters
        ----------
        documentation_id : str
            The id of a document from the knowledge base. This is returned on document addition.

        model : EmbeddingModelEnum

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        RagDocumentIndexResponseModel
            Successful Response

        Examples
        --------
        from elevenlabs import ElevenLabs
        from elevenlabs.environment import ElevenLabsEnvironment

        client = ElevenLabs(
            environment=ElevenLabsEnvironment.PRODUCTION,
        )
        client.agents.knowledge_base.document.compute_rag_index(
            documentation_id="21m00Tcm4TlvDq8ikWAM",
            model="e5_mistral_7b_instruct",
        )
        """

        Validator(str).validate(documentation_id, "documentation_id")

        resolved_config = self._get_resolved_config(
            self._compute_rag_index_config, request_options
        )

        request_body = build_request_model(RagIndexRequestModel, model=model)
        Validator(RagIndexRequestModel).validate(request_body, "request_body")
        serialized_request = (
            Serializer(
                f"{self._resolve_base_url(resolved_config) or ElevenLabsEnvironment.DEFAULT.url}/v1/convai/knowledge-base/{{documentation_id}}/rag-index",
                [],
                resolved_config,
            )
            .add_header("xi-api-key", self._global_headers.get("xi-api-key"))
            .add_path("documentation_id", documentation_id)
            .serialize()
            .set_method("POST")
            .set_body(request_body)
        )

        response, status, _ = self.send_request(serialized_request)
        return _typing_cast(
            RagDocumentIndexResponseModel,
            (
                None
                if response in (b"", "")
                else (
                    RagDocumentIndexResponseModel.model_validate(response)
                    if should_validate_response(resolved_config)
                    else construct_lenient(RagDocumentIndexResponseModel, response)
                )
            ),
        )


class RawDocumentClient:
    """
    Raw-response client for DocumentClient.

    Each method delegates to the matching :class:`DocumentClient` method and wraps the result in
    an ``HttpResponse[T]`` so callers can read ``.data`` alongside ``.status_code`` and
    ``.headers``.
    """

    def __init__(self, client: DocumentClient):
        self._client = client
        self._client_wrapper = client._client_wrapper

    def update_file(
        self,
        documentation_id: str,
        *,
        file: CoreFile,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[UpdateFileDocumentResponse]:
        data = DocumentClient.update_file(
            self._client, documentation_id, file=file, request_options=request_options
        )
        return HttpResponse(data=data, response=self._client._last_response)

    def refresh(
        self, documentation_id: str, *, request_options: Optional[RequestOptions] = None
    ) -> HttpResponse[RefreshDocumentResponse]:
        data = DocumentClient.refresh(
            self._client, documentation_id, request_options=request_options
        )
        return HttpResponse(data=data, response=self._client._last_response)

    def compute_rag_index(
        self,
        documentation_id: str,
        *,
        model: EmbeddingModelEnum,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[RagDocumentIndexResponseModel]:
        data = DocumentClient.compute_rag_index(
            self._client, documentation_id, model=model, request_options=request_options
        )
        return HttpResponse(data=data, response=self._client._last_response)


class AsyncDocumentClient(DocumentClient):
    """
    Async wrapper for DocumentClient. Mirrors the sync client's endpoints (awaitable) and, for a
    resource with sub-resources, its lazy child accessors (returning the async child clients).
    """

    @property
    def with_raw_response(self) -> "AsyncRawDocumentClient":  # type: ignore[override]
        """
        Returns an async raw-response client whose methods mirror this resource but return
        ``HttpResponse[T]`` (parsed body plus the raw status code and headers).
        """
        return AsyncRawDocumentClient(self)

    def update_file(  # type: ignore[override]
        self,
        documentation_id: str,
        *,
        file: CoreFile,
        request_options: Optional[RequestOptions] = None,
    ) -> Awaitable[UpdateFileDocumentResponse]:
        """
        Update the source file of a file document. The document name, content, and metadata are updated to reflect the new file. Any manual content edits will be overwritten.

        Parameters
        ----------
        documentation_id : str
            The id of a document from the knowledge base. This is returned on document addition.

        file : core.File
            Documentation that the agent will have access to in order to interact with users.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        UpdateFileDocumentResponse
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
            await client.agents.knowledge_base.document.update_file(
                documentation_id="21m00Tcm4TlvDq8ikWAM",
                file="file",
            )


        asyncio.run(main())
        """
        return to_async(super().update_file)(
            documentation_id, file=file, request_options=request_options
        )

    def refresh(  # type: ignore[override]
        self, documentation_id: str, *, request_options: Optional[RequestOptions] = None
    ) -> Awaitable[RefreshDocumentResponse]:
        """
        Manually refresh a URL document by re-fetching its content from the source URL.

        Parameters
        ----------
        documentation_id : str
            The id of a document from the knowledge base. This is returned on document addition.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        RefreshDocumentResponse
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
            await client.agents.knowledge_base.document.refresh(
                documentation_id="21m00Tcm4TlvDq8ikWAM",
            )


        asyncio.run(main())
        """
        return to_async(super().refresh)(
            documentation_id, request_options=request_options
        )

    def compute_rag_index(  # type: ignore[override]
        self,
        documentation_id: str,
        *,
        model: EmbeddingModelEnum,
        request_options: Optional[RequestOptions] = None,
    ) -> Awaitable[RagDocumentIndexResponseModel]:
        """
        In case the document is not RAG indexed, it triggers rag indexing task, otherwise it just returns the current status.

        Parameters
        ----------
        documentation_id : str
            The id of a document from the knowledge base. This is returned on document addition.

        model : EmbeddingModelEnum

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        RagDocumentIndexResponseModel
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
            await client.agents.knowledge_base.document.compute_rag_index(
                documentation_id="21m00Tcm4TlvDq8ikWAM",
                model="e5_mistral_7b_instruct",
            )


        asyncio.run(main())
        """
        return to_async(super().compute_rag_index)(
            documentation_id, model=model, request_options=request_options
        )


class AsyncRawDocumentClient:
    """
    Async raw-response client for AsyncDocumentClient.
    """

    def __init__(self, client: AsyncDocumentClient):
        self._client = client
        self._client_wrapper = client._client_wrapper

    async def update_file(
        self,
        documentation_id: str,
        *,
        file: CoreFile,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[UpdateFileDocumentResponse]:
        data = await AsyncDocumentClient.update_file(
            self._client, documentation_id, file=file, request_options=request_options
        )
        return HttpResponse(data=data, response=self._client._last_response)

    async def refresh(
        self, documentation_id: str, *, request_options: Optional[RequestOptions] = None
    ) -> HttpResponse[RefreshDocumentResponse]:
        data = await AsyncDocumentClient.refresh(
            self._client, documentation_id, request_options=request_options
        )
        return HttpResponse(data=data, response=self._client._last_response)

    async def compute_rag_index(
        self,
        documentation_id: str,
        *,
        model: EmbeddingModelEnum,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[RagDocumentIndexResponseModel]:
        data = await AsyncDocumentClient.compute_rag_index(
            self._client, documentation_id, model=model, request_options=request_options
        )
        return HttpResponse(data=data, response=self._client._last_response)
