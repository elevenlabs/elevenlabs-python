from typing import Any, Optional, cast as _typing_cast, List, Union
from ...services.utils.validator import Validator
from ...services.utils.base_service import BaseService
from ...types.utils.sentinel import SENTINEL
from ...types.utils.cast_models import cast_models
from ...types.utils.base_model import construct_lenient
from ...types.utils.base_model import build_request_model
from ...types import (
    AddUrlRequest,
    BodySmbUploadKnowledgeSource,
    HttpValidationError,
    ReceptionKnowledgeSource,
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


class KnowledgeSourcesClient(BaseService):
    """
    Fern-style resource client for KnowledgeSourcesClient.
    Exposes this resource's endpoints and, when the resource has sub-resources, lazy
    accessors to its child clients (`client.<parent>.<child>.method(...)`).
    Inherits authentication, base-url and request handling from BaseService.
    """

    def __init__(self, *args, **kwargs):
        """Initialize the resource client, its child clients and method-level configs."""
        super().__init__(*args, **kwargs)
        self._raw_client = self.with_raw_response
        self._list_config: SdkConfig = {}
        self._upload_config: SdkConfig = {}
        self._get_config: SdkConfig = {}
        self._delete_config: SdkConfig = {}
        self._add_url_config: SdkConfig = {}

    def set_list_config(self, config: SdkConfig):
        """
        Sets method-level configuration for list.

        :param SdkConfig config: Configuration dictionary to override service-level defaults.
        :return: The service instance for method chaining.
        """
        self._list_config = config
        return self

    def set_upload_config(self, config: SdkConfig):
        """
        Sets method-level configuration for upload.

        :param SdkConfig config: Configuration dictionary to override service-level defaults.
        :return: The service instance for method chaining.
        """
        self._upload_config = config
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

    def set_add_url_config(self, config: SdkConfig):
        """
        Sets method-level configuration for add_url.

        :param SdkConfig config: Configuration dictionary to override service-level defaults.
        :return: The service instance for method chaining.
        """
        self._add_url_config = config
        return self

    @property
    def with_raw_response(self) -> "RawKnowledgeSourcesClient":
        """
        Returns a raw-response client whose methods mirror this resource but return
        ``HttpResponse[T]`` (parsed body plus the raw status code and headers) instead of
        the bare deserialized body.
        """
        return RawKnowledgeSourcesClient(self)

    @cast_models
    def list(
        self, *, xi_workspace_id: str, request_options: Optional[RequestOptions] = None
    ) -> List[ReceptionKnowledgeSource]:
        """
        List all knowledge sources for the current workspace

        Parameters
        ----------
        xi_workspace_id : str
            The customer workspace a reseller's API key acts on.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[ReceptionKnowledgeSource]
            Successful Response

        Examples
        --------
        from elevenlabs import ElevenLabs
        from elevenlabs.environment import ElevenLabsEnvironment

        client = ElevenLabs(
            environment=ElevenLabsEnvironment.PRODUCTION,
        )
        client.reception.knowledge_sources.list(
            xi_workspace_id="xi-workspace-id",
        )
        """

        Validator(str).validate(xi_workspace_id, "xi_workspace_id")

        resolved_config = self._get_resolved_config(self._list_config, request_options)

        serialized_request = (
            Serializer(
                f"{self._resolve_base_url(resolved_config) or ElevenLabsEnvironment.DEFAULT.url}/v1/reception/knowledge-sources",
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
            List[ReceptionKnowledgeSource],
            (
                [
                    ReceptionKnowledgeSource.model_validate(item)
                    for item in (response if isinstance(response, list) else [])
                ]
                if should_validate_response(resolved_config)
                else construct_lenient(
                    List[ReceptionKnowledgeSource],
                    (response if isinstance(response, list) else []),
                )
            ),
        )

    @cast_models
    def upload(
        self,
        *,
        file: CoreFile,
        xi_workspace_id: str,
        request_options: Optional[RequestOptions] = None,
    ) -> ReceptionKnowledgeSource:
        """
        Upload a file as a knowledge source

        Parameters
        ----------
        file : core.File
            The document the receptionist should learn from.

        xi_workspace_id : str
            The customer workspace a reseller's API key acts on.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ReceptionKnowledgeSource
            Successful Response

        Examples
        --------
        from elevenlabs import ElevenLabs
        from elevenlabs.environment import ElevenLabsEnvironment

        client = ElevenLabs(
            environment=ElevenLabsEnvironment.PRODUCTION,
        )
        client.reception.knowledge_sources.upload(
            xi_workspace_id="xi-workspace-id",
            file="file",
        )
        """

        Validator(str).validate(xi_workspace_id, "xi_workspace_id")

        resolved_config = self._get_resolved_config(
            self._upload_config, request_options
        )

        request_body = build_request_model(BodySmbUploadKnowledgeSource, file=file)
        Validator(BodySmbUploadKnowledgeSource).validate(request_body, "request_body")
        serialized_request = (
            Serializer(
                f"{self._resolve_base_url(resolved_config) or ElevenLabsEnvironment.DEFAULT.url}/v1/reception/knowledge-sources",
                [],
                resolved_config,
            )
            .add_header("xi-api-key", self._global_headers.get("xi-api-key"))
            .add_header("xi-workspace-id", xi_workspace_id)
            .serialize()
            .set_method("POST")
            .set_body(request_body, "multipart/form-data")
        )

        response, status, _ = self.send_request(serialized_request)
        return _typing_cast(
            ReceptionKnowledgeSource,
            (
                None
                if response in (b"", "")
                else (
                    ReceptionKnowledgeSource.model_validate(response)
                    if should_validate_response(resolved_config)
                    else construct_lenient(ReceptionKnowledgeSource, response)
                )
            ),
        )

    @cast_models
    def get(
        self,
        source_id: str,
        *,
        xi_workspace_id: str,
        request_options: Optional[RequestOptions] = None,
    ) -> ReceptionKnowledgeSource:
        """
        Get a specific knowledge source by ID

        Parameters
        ----------
        source_id : str
            ID of the knowledge source. Returned when you add one; list them with `GET /v1/reception/knowledge-sources`.

        xi_workspace_id : str
            The customer workspace a reseller's API key acts on.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ReceptionKnowledgeSource
            Successful Response

        Examples
        --------
        from elevenlabs import ElevenLabs
        from elevenlabs.environment import ElevenLabsEnvironment

        client = ElevenLabs(
            environment=ElevenLabsEnvironment.PRODUCTION,
        )
        client.reception.knowledge_sources.get(
            source_id="ksource_4801jx8k3m5n7p9q2r4s6t8v0w2y",
            xi_workspace_id="xi-workspace-id",
        )
        """

        Validator(str).validate(source_id, "source_id")
        Validator(str).validate(xi_workspace_id, "xi_workspace_id")

        resolved_config = self._get_resolved_config(self._get_config, request_options)

        serialized_request = (
            Serializer(
                f"{self._resolve_base_url(resolved_config) or ElevenLabsEnvironment.DEFAULT.url}/v1/reception/knowledge-sources/{{source_id}}",
                [],
                resolved_config,
            )
            .add_header("xi-api-key", self._global_headers.get("xi-api-key"))
            .add_header("xi-workspace-id", xi_workspace_id)
            .add_path("source_id", source_id)
            .serialize()
            .set_method("GET")
        )

        response, status, _ = self.send_request(serialized_request)
        return _typing_cast(
            ReceptionKnowledgeSource,
            (
                None
                if response in (b"", "")
                else (
                    ReceptionKnowledgeSource.model_validate(response)
                    if should_validate_response(resolved_config)
                    else construct_lenient(ReceptionKnowledgeSource, response)
                )
            ),
        )

    @cast_models
    def delete(
        self,
        source_id: str,
        *,
        xi_workspace_id: str,
        request_options: Optional[RequestOptions] = None,
    ) -> dict:
        """
        Delete a knowledge source

        Parameters
        ----------
        source_id : str
            ID of the knowledge source. Returned when you add one; list them with `GET /v1/reception/knowledge-sources`.

        xi_workspace_id : str
            The customer workspace a reseller's API key acts on.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        dict
            Successful Response

        Examples
        --------
        from elevenlabs import ElevenLabs
        from elevenlabs.environment import ElevenLabsEnvironment

        client = ElevenLabs(
            environment=ElevenLabsEnvironment.PRODUCTION,
        )
        client.reception.knowledge_sources.delete(
            source_id="ksource_4801jx8k3m5n7p9q2r4s6t8v0w2y",
            xi_workspace_id="xi-workspace-id",
        )
        """

        Validator(str).validate(source_id, "source_id")
        Validator(str).validate(xi_workspace_id, "xi_workspace_id")

        resolved_config = self._get_resolved_config(
            self._delete_config, request_options
        )

        serialized_request = (
            Serializer(
                f"{self._resolve_base_url(resolved_config) or ElevenLabsEnvironment.DEFAULT.url}/v1/reception/knowledge-sources/{{source_id}}",
                [],
                resolved_config,
            )
            .add_header("xi-api-key", self._global_headers.get("xi-api-key"))
            .add_header("xi-workspace-id", xi_workspace_id)
            .add_path("source_id", source_id)
            .serialize()
            .set_method("DELETE")
        )

        response, status, _ = self.send_request(serialized_request)
        return _typing_cast(dict, response)

    @cast_models
    def add_url(
        self,
        *,
        url: str,
        xi_workspace_id: str,
        crawl_entire_site: Optional[bool] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> ReceptionKnowledgeSource:
        """
        Add a URL as a knowledge source

        Parameters
        ----------
        url : str
            The HTTPS page or site to read.

        xi_workspace_id : str
            The customer workspace a reseller's API key acts on.

        crawl_entire_site : typing.Optional[bool]
            Crawl the whole site instead of only the page at url.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ReceptionKnowledgeSource
            Successful Response

        Examples
        --------
        from elevenlabs import ElevenLabs
        from elevenlabs.environment import ElevenLabsEnvironment

        client = ElevenLabs(
            environment=ElevenLabsEnvironment.PRODUCTION,
        )
        client.reception.knowledge_sources.add_url(
            xi_workspace_id="xi-workspace-id",
            url="https://example.com",
        )
        """

        Validator(str).validate(xi_workspace_id, "xi_workspace_id")

        resolved_config = self._get_resolved_config(
            self._add_url_config, request_options
        )

        request_body = build_request_model(
            AddUrlRequest,
            url=url,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {"crawl_entire_site": crawl_entire_site}.items()
                    if v is not SENTINEL
                }
            ),
        )
        Validator(AddUrlRequest).validate(request_body, "request_body")
        serialized_request = (
            Serializer(
                f"{self._resolve_base_url(resolved_config) or ElevenLabsEnvironment.DEFAULT.url}/v1/reception/knowledge-sources/urls",
                [],
                resolved_config,
            )
            .add_header("xi-api-key", self._global_headers.get("xi-api-key"))
            .add_header("xi-workspace-id", xi_workspace_id)
            .serialize()
            .set_method("POST")
            .set_body(request_body)
        )

        response, status, _ = self.send_request(serialized_request)
        return _typing_cast(
            ReceptionKnowledgeSource,
            (
                None
                if response in (b"", "")
                else (
                    ReceptionKnowledgeSource.model_validate(response)
                    if should_validate_response(resolved_config)
                    else construct_lenient(ReceptionKnowledgeSource, response)
                )
            ),
        )


class RawKnowledgeSourcesClient:
    """
    Raw-response client for KnowledgeSourcesClient.

    Each method delegates to the matching :class:`KnowledgeSourcesClient` method and wraps the result in
    an ``HttpResponse[T]`` so callers can read ``.data`` alongside ``.status_code`` and
    ``.headers``.
    """

    def __init__(self, client: KnowledgeSourcesClient):
        self._client = client
        self._client_wrapper = client._client_wrapper

    def list(
        self, *, xi_workspace_id: str, request_options: Optional[RequestOptions] = None
    ) -> HttpResponse[List[ReceptionKnowledgeSource]]:
        data = KnowledgeSourcesClient.list(
            self._client,
            xi_workspace_id=xi_workspace_id,
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)

    def upload(
        self,
        *,
        file: CoreFile,
        xi_workspace_id: str,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[ReceptionKnowledgeSource]:
        data = KnowledgeSourcesClient.upload(
            self._client,
            file=file,
            xi_workspace_id=xi_workspace_id,
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)

    def get(
        self,
        source_id: str,
        *,
        xi_workspace_id: str,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[ReceptionKnowledgeSource]:
        data = KnowledgeSourcesClient.get(
            self._client,
            source_id,
            xi_workspace_id=xi_workspace_id,
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)

    def delete(
        self,
        source_id: str,
        *,
        xi_workspace_id: str,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[dict]:
        data = KnowledgeSourcesClient.delete(
            self._client,
            source_id,
            xi_workspace_id=xi_workspace_id,
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)

    def add_url(
        self,
        *,
        url: str,
        xi_workspace_id: str,
        crawl_entire_site: Optional[bool] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[ReceptionKnowledgeSource]:
        data = KnowledgeSourcesClient.add_url(
            self._client,
            url=url,
            xi_workspace_id=xi_workspace_id,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {"crawl_entire_site": crawl_entire_site}.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)


class AsyncKnowledgeSourcesClient(KnowledgeSourcesClient):
    """
    Async wrapper for KnowledgeSourcesClient. Mirrors the sync client's endpoints (awaitable) and, for a
    resource with sub-resources, its lazy child accessors (returning the async child clients).
    """

    @property
    def with_raw_response(self) -> "AsyncRawKnowledgeSourcesClient":  # type: ignore[override]
        """
        Returns an async raw-response client whose methods mirror this resource but return
        ``HttpResponse[T]`` (parsed body plus the raw status code and headers).
        """
        return AsyncRawKnowledgeSourcesClient(self)

    def list(  # type: ignore[override]
        self, *, xi_workspace_id: str, request_options: Optional[RequestOptions] = None
    ) -> Awaitable[List[ReceptionKnowledgeSource]]:
        """
        List all knowledge sources for the current workspace

        Parameters
        ----------
        xi_workspace_id : str
            The customer workspace a reseller's API key acts on.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[ReceptionKnowledgeSource]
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
            await client.reception.knowledge_sources.list(
                xi_workspace_id="xi-workspace-id",
            )


        asyncio.run(main())
        """
        return to_async(super().list)(
            xi_workspace_id=xi_workspace_id, request_options=request_options
        )

    def upload(  # type: ignore[override]
        self,
        *,
        file: CoreFile,
        xi_workspace_id: str,
        request_options: Optional[RequestOptions] = None,
    ) -> Awaitable[ReceptionKnowledgeSource]:
        """
        Upload a file as a knowledge source

        Parameters
        ----------
        file : core.File
            The document the receptionist should learn from.

        xi_workspace_id : str
            The customer workspace a reseller's API key acts on.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ReceptionKnowledgeSource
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
            await client.reception.knowledge_sources.upload(
                xi_workspace_id="xi-workspace-id",
                file="file",
            )


        asyncio.run(main())
        """
        return to_async(super().upload)(
            file=file, xi_workspace_id=xi_workspace_id, request_options=request_options
        )

    def get(  # type: ignore[override]
        self,
        source_id: str,
        *,
        xi_workspace_id: str,
        request_options: Optional[RequestOptions] = None,
    ) -> Awaitable[ReceptionKnowledgeSource]:
        """
        Get a specific knowledge source by ID

        Parameters
        ----------
        source_id : str
            ID of the knowledge source. Returned when you add one; list them with `GET /v1/reception/knowledge-sources`.

        xi_workspace_id : str
            The customer workspace a reseller's API key acts on.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ReceptionKnowledgeSource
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
            await client.reception.knowledge_sources.get(
                source_id="ksource_4801jx8k3m5n7p9q2r4s6t8v0w2y",
                xi_workspace_id="xi-workspace-id",
            )


        asyncio.run(main())
        """
        return to_async(super().get)(
            source_id, xi_workspace_id=xi_workspace_id, request_options=request_options
        )

    def delete(  # type: ignore[override]
        self,
        source_id: str,
        *,
        xi_workspace_id: str,
        request_options: Optional[RequestOptions] = None,
    ) -> Awaitable[dict]:
        """
        Delete a knowledge source

        Parameters
        ----------
        source_id : str
            ID of the knowledge source. Returned when you add one; list them with `GET /v1/reception/knowledge-sources`.

        xi_workspace_id : str
            The customer workspace a reseller's API key acts on.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        dict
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
            await client.reception.knowledge_sources.delete(
                source_id="ksource_4801jx8k3m5n7p9q2r4s6t8v0w2y",
                xi_workspace_id="xi-workspace-id",
            )


        asyncio.run(main())
        """
        return to_async(super().delete)(
            source_id, xi_workspace_id=xi_workspace_id, request_options=request_options
        )

    def add_url(  # type: ignore[override]
        self,
        *,
        url: str,
        xi_workspace_id: str,
        crawl_entire_site: Optional[bool] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> Awaitable[ReceptionKnowledgeSource]:
        """
        Add a URL as a knowledge source

        Parameters
        ----------
        url : str
            The HTTPS page or site to read.

        xi_workspace_id : str
            The customer workspace a reseller's API key acts on.

        crawl_entire_site : typing.Optional[bool]
            Crawl the whole site instead of only the page at url.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ReceptionKnowledgeSource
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
            await client.reception.knowledge_sources.add_url(
                xi_workspace_id="xi-workspace-id",
                url="https://example.com",
            )


        asyncio.run(main())
        """
        return to_async(super().add_url)(
            url=url,
            xi_workspace_id=xi_workspace_id,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {"crawl_entire_site": crawl_entire_site}.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )


class AsyncRawKnowledgeSourcesClient:
    """
    Async raw-response client for AsyncKnowledgeSourcesClient.
    """

    def __init__(self, client: AsyncKnowledgeSourcesClient):
        self._client = client
        self._client_wrapper = client._client_wrapper

    async def list(
        self, *, xi_workspace_id: str, request_options: Optional[RequestOptions] = None
    ) -> HttpResponse[List[ReceptionKnowledgeSource]]:
        data = await AsyncKnowledgeSourcesClient.list(
            self._client,
            xi_workspace_id=xi_workspace_id,
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)

    async def upload(
        self,
        *,
        file: CoreFile,
        xi_workspace_id: str,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[ReceptionKnowledgeSource]:
        data = await AsyncKnowledgeSourcesClient.upload(
            self._client,
            file=file,
            xi_workspace_id=xi_workspace_id,
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)

    async def get(
        self,
        source_id: str,
        *,
        xi_workspace_id: str,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[ReceptionKnowledgeSource]:
        data = await AsyncKnowledgeSourcesClient.get(
            self._client,
            source_id,
            xi_workspace_id=xi_workspace_id,
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)

    async def delete(
        self,
        source_id: str,
        *,
        xi_workspace_id: str,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[dict]:
        data = await AsyncKnowledgeSourcesClient.delete(
            self._client,
            source_id,
            xi_workspace_id=xi_workspace_id,
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)

    async def add_url(
        self,
        *,
        url: str,
        xi_workspace_id: str,
        crawl_entire_site: Optional[bool] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[ReceptionKnowledgeSource]:
        data = await AsyncKnowledgeSourcesClient.add_url(
            self._client,
            url=url,
            xi_workspace_id=xi_workspace_id,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {"crawl_entire_site": crawl_entire_site}.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)
