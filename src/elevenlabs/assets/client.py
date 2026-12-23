from typing import Any, Optional, cast as _typing_cast, Union
from ..services.utils.validator import Validator
from ..services.utils.base_service import BaseService
from ..types.utils.sentinel import SENTINEL
from ..types.utils.cast_models import cast_models
from ..types.utils.base_model import construct_lenient
from ..types.utils.base_model import build_request_model
from ..types import (
    AssetListResponse,
    AssetResponse,
    BodyUploadAssetV1AssetsPost,
    HttpValidationError,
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


class AssetsClient(BaseService):
    """
    Fern-style resource client for AssetsClient.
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
        self._delete_config: SdkConfig = {}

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

    def set_delete_config(self, config: SdkConfig):
        """
        Sets method-level configuration for delete.

        :param SdkConfig config: Configuration dictionary to override service-level defaults.
        :return: The service instance for method chaining.
        """
        self._delete_config = config
        return self

    @property
    def with_raw_response(self) -> "RawAssetsClient":
        """
        Returns a raw-response client whose methods mirror this resource but return
        ``HttpResponse[T]`` (parsed body plus the raw status code and headers) instead of
        the bare deserialized body.
        """
        return RawAssetsClient(self)

    @cast_models
    def list(
        self,
        *,
        page_size: Union[int, None] = SENTINEL,
        cursor: Union[str, None] = SENTINEL,
        search: Union[str, None] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> AssetListResponse:
        """
        List assets in the workspace, most recently created first.

        Parameters
        ----------
        page_size : typing.Optional[int]
            Number of assets to return.

        cursor : typing.Optional[str]
            Token from a previous response's `next_cursor`. Omit to fetch the first page.

        search : typing.Optional[str]
            Optional free-text search filter over asset names.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AssetListResponse
            Successful Response

        Examples
        --------
        from elevenlabs import ElevenLabs
        from elevenlabs.environment import ElevenLabsEnvironment

        client = ElevenLabs(
            environment=ElevenLabsEnvironment.PRODUCTION,
        )
        client.assets.list(
            page_size=30,
            cursor="cursor",
            search="search",
        )
        """

        Validator(int).is_optional().is_nullable().validate(page_size, "page_size")
        Validator(str).is_optional().is_nullable().validate(cursor, "cursor")
        Validator(str).is_optional().is_nullable().validate(search, "search")

        resolved_config = self._get_resolved_config(self._list_config, request_options)

        serialized_request = (
            Serializer(
                f"{self._resolve_base_url(resolved_config) or ElevenLabsEnvironment.DEFAULT.url}/v1/assets",
                [],
                resolved_config,
            )
            .add_header("xi-api-key", self._global_headers.get("xi-api-key"))
            .add_query("page_size", page_size)
            .add_query("cursor", cursor)
            .add_query("search", search)
            .serialize()
            .set_method("GET")
        )

        response, status, _ = self.send_request(serialized_request)
        return _typing_cast(
            AssetListResponse,
            (
                None
                if response in (b"", "")
                else (
                    AssetListResponse.model_validate(response)
                    if should_validate_response(resolved_config)
                    else construct_lenient(AssetListResponse, response)
                )
            ),
        )

    @cast_models
    def create(
        self,
        *,
        asset: CoreFile,
        name: str,
        request_options: Optional[RequestOptions] = None,
    ) -> AssetResponse:
        """
        Upload a new asset.

        Parameters
        ----------
        asset : core.File
            The file to upload.

        name : str
            Display name for the asset.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AssetResponse
            Successful Response

        Examples
        --------
        from elevenlabs import ElevenLabs
        from elevenlabs.environment import ElevenLabsEnvironment

        client = ElevenLabs(
            environment=ElevenLabsEnvironment.PRODUCTION,
        )
        client.assets.create(
            asset="asset",
            name="podcast-intro.mp3",
        )
        """

        resolved_config = self._get_resolved_config(
            self._create_config, request_options
        )

        request_body = build_request_model(
            BodyUploadAssetV1AssetsPost, asset=asset, name=name
        )
        Validator(BodyUploadAssetV1AssetsPost).validate(request_body, "request_body")
        serialized_request = (
            Serializer(
                f"{self._resolve_base_url(resolved_config) or ElevenLabsEnvironment.DEFAULT.url}/v1/assets",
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
            AssetResponse,
            (
                None
                if response in (b"", "")
                else (
                    AssetResponse.model_validate(response)
                    if should_validate_response(resolved_config)
                    else construct_lenient(AssetResponse, response)
                )
            ),
        )

    @cast_models
    def get(
        self, asset_id: str, *, request_options: Optional[RequestOptions] = None
    ) -> AssetResponse:
        """
        Retrieve a single asset by ID.

        Parameters
        ----------
        asset_id : str
            ID of the asset.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AssetResponse
            Successful Response

        Examples
        --------
        from elevenlabs import ElevenLabs
        from elevenlabs.environment import ElevenLabsEnvironment

        client = ElevenLabs(
            environment=ElevenLabsEnvironment.PRODUCTION,
        )
        client.assets.get(
            asset_id="5xM2KqOnZyce22SPZ9d4",
        )
        """

        Validator(str).validate(asset_id, "asset_id")

        resolved_config = self._get_resolved_config(self._get_config, request_options)

        serialized_request = (
            Serializer(
                f"{self._resolve_base_url(resolved_config) or ElevenLabsEnvironment.DEFAULT.url}/v1/assets/{{asset_id}}",
                [],
                resolved_config,
            )
            .add_header("xi-api-key", self._global_headers.get("xi-api-key"))
            .add_path("asset_id", asset_id)
            .serialize()
            .set_method("GET")
        )

        response, status, _ = self.send_request(serialized_request)
        return _typing_cast(
            AssetResponse,
            (
                None
                if response in (b"", "")
                else (
                    AssetResponse.model_validate(response)
                    if should_validate_response(resolved_config)
                    else construct_lenient(AssetResponse, response)
                )
            ),
        )

    @cast_models
    def delete(
        self, asset_id: str, *, request_options: Optional[RequestOptions] = None
    ) -> None:
        """
        Delete an asset by ID.

        Parameters
        ----------
        asset_id : str
            ID of the asset.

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
        client.assets.delete(
            asset_id="5xM2KqOnZyce22SPZ9d4",
        )
        """

        Validator(str).validate(asset_id, "asset_id")

        resolved_config = self._get_resolved_config(
            self._delete_config, request_options
        )

        serialized_request = (
            Serializer(
                f"{self._resolve_base_url(resolved_config) or ElevenLabsEnvironment.DEFAULT.url}/v1/assets/{{asset_id}}",
                [],
                resolved_config,
            )
            .add_header("xi-api-key", self._global_headers.get("xi-api-key"))
            .add_path("asset_id", asset_id)
            .serialize()
            .set_method("DELETE")
        )

        response, status, content = self.send_request(serialized_request)


class RawAssetsClient:
    """
    Raw-response client for AssetsClient.

    Each method delegates to the matching :class:`AssetsClient` method and wraps the result in
    an ``HttpResponse[T]`` so callers can read ``.data`` alongside ``.status_code`` and
    ``.headers``.
    """

    def __init__(self, client: AssetsClient):
        self._client = client
        self._client_wrapper = client._client_wrapper

    def list(
        self,
        *,
        page_size: Union[int, None] = SENTINEL,
        cursor: Union[str, None] = SENTINEL,
        search: Union[str, None] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[AssetListResponse]:
        data = AssetsClient.list(
            self._client,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "page_size": page_size,
                        "cursor": cursor,
                        "search": search,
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
        asset: CoreFile,
        name: str,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[AssetResponse]:
        data = AssetsClient.create(
            self._client, asset=asset, name=name, request_options=request_options
        )
        return HttpResponse(data=data, response=self._client._last_response)

    def get(
        self, asset_id: str, *, request_options: Optional[RequestOptions] = None
    ) -> HttpResponse[AssetResponse]:
        data = AssetsClient.get(self._client, asset_id, request_options=request_options)
        return HttpResponse(data=data, response=self._client._last_response)

    def delete(
        self, asset_id: str, *, request_options: Optional[RequestOptions] = None
    ) -> HttpResponse[None]:
        AssetsClient.delete(self._client, asset_id, request_options=request_options)
        return HttpResponse(data=None, response=self._client._last_response)


class AsyncAssetsClient(AssetsClient):
    """
    Async wrapper for AssetsClient. Mirrors the sync client's endpoints (awaitable) and, for a
    resource with sub-resources, its lazy child accessors (returning the async child clients).
    """

    @property
    def with_raw_response(self) -> "AsyncRawAssetsClient":  # type: ignore[override]
        """
        Returns an async raw-response client whose methods mirror this resource but return
        ``HttpResponse[T]`` (parsed body plus the raw status code and headers).
        """
        return AsyncRawAssetsClient(self)

    def list(  # type: ignore[override]
        self,
        *,
        page_size: Union[int, None] = SENTINEL,
        cursor: Union[str, None] = SENTINEL,
        search: Union[str, None] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> Awaitable[AssetListResponse]:
        """
        List assets in the workspace, most recently created first.

        Parameters
        ----------
        page_size : typing.Optional[int]
            Number of assets to return.

        cursor : typing.Optional[str]
            Token from a previous response's `next_cursor`. Omit to fetch the first page.

        search : typing.Optional[str]
            Optional free-text search filter over asset names.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AssetListResponse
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
            await client.assets.list(
                page_size=30,
                cursor="cursor",
                search="search",
            )


        asyncio.run(main())
        """
        return to_async(super().list)(
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "page_size": page_size,
                        "cursor": cursor,
                        "search": search,
                    }.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )

    def create(  # type: ignore[override]
        self,
        *,
        asset: CoreFile,
        name: str,
        request_options: Optional[RequestOptions] = None,
    ) -> Awaitable[AssetResponse]:
        """
        Upload a new asset.

        Parameters
        ----------
        asset : core.File
            The file to upload.

        name : str
            Display name for the asset.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AssetResponse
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
            await client.assets.create(
                asset="asset",
                name="podcast-intro.mp3",
            )


        asyncio.run(main())
        """
        return to_async(super().create)(
            asset=asset, name=name, request_options=request_options
        )

    def get(  # type: ignore[override]
        self, asset_id: str, *, request_options: Optional[RequestOptions] = None
    ) -> Awaitable[AssetResponse]:
        """
        Retrieve a single asset by ID.

        Parameters
        ----------
        asset_id : str
            ID of the asset.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AssetResponse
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
            await client.assets.get(
                asset_id="5xM2KqOnZyce22SPZ9d4",
            )


        asyncio.run(main())
        """
        return to_async(super().get)(asset_id, request_options=request_options)

    def delete(  # type: ignore[override]
        self, asset_id: str, *, request_options: Optional[RequestOptions] = None
    ) -> Awaitable[None]:
        """
        Delete an asset by ID.

        Parameters
        ----------
        asset_id : str
            ID of the asset.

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
            await client.assets.delete(
                asset_id="5xM2KqOnZyce22SPZ9d4",
            )


        asyncio.run(main())
        """
        return to_async(super().delete)(asset_id, request_options=request_options)


class AsyncRawAssetsClient:
    """
    Async raw-response client for AsyncAssetsClient.
    """

    def __init__(self, client: AsyncAssetsClient):
        self._client = client
        self._client_wrapper = client._client_wrapper

    async def list(
        self,
        *,
        page_size: Union[int, None] = SENTINEL,
        cursor: Union[str, None] = SENTINEL,
        search: Union[str, None] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[AssetListResponse]:
        data = await AsyncAssetsClient.list(
            self._client,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "page_size": page_size,
                        "cursor": cursor,
                        "search": search,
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
        asset: CoreFile,
        name: str,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[AssetResponse]:
        data = await AsyncAssetsClient.create(
            self._client, asset=asset, name=name, request_options=request_options
        )
        return HttpResponse(data=data, response=self._client._last_response)

    async def get(
        self, asset_id: str, *, request_options: Optional[RequestOptions] = None
    ) -> HttpResponse[AssetResponse]:
        data = await AsyncAssetsClient.get(
            self._client, asset_id, request_options=request_options
        )
        return HttpResponse(data=data, response=self._client._last_response)

    async def delete(
        self, asset_id: str, *, request_options: Optional[RequestOptions] = None
    ) -> HttpResponse[None]:
        await AsyncAssetsClient.delete(
            self._client, asset_id, request_options=request_options
        )
        return HttpResponse(data=None, response=self._client._last_response)
