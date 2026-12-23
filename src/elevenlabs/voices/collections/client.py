from typing import Any, Optional, cast as _typing_cast, Union
from ...services.utils.validator import Validator
from ...services.utils.base_service import BaseService
from ...types.utils.sentinel import SENTINEL
from ...types.utils.cast_models import cast_models
from ...types.utils.base_model import construct_lenient
from ...types.utils.base_model import build_request_model
from ...types import (
    AddVoiceToUserVoiceCollectionResponseModel,
    BodyCreateVoiceCollectionV1VoicesCollectionsPost,
    BodyUpdateVoiceCollectionV1VoicesCollectionsCollectionIdPatch,
    DeleteUserVoiceCollectionResponseModel,
    GetUserVoiceCollectionsResponseModel,
    HttpValidationError,
    RemoveVoiceFromUserVoiceCollectionResponseModel,
    UserVoiceCollectionResponseModel,
)
from ...net.transport.serializer import Serializer
from ...net.transport.http_response import HttpResponse
from ...net.sdk_config import should_validate_response
from ...net.sdk_config import SdkConfig
from ...net.environment.environment import ElevenLabsEnvironment
from ...core.request_options import RequestOptions
from ...services.async_.utils.to_async import to_async
from typing import Awaitable


class CollectionsClient(BaseService):
    """
    Fern-style resource client for CollectionsClient.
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
        self._update_config: SdkConfig = {}
        self._delete_config: SdkConfig = {}
        self._add_voice_config: SdkConfig = {}
        self._remove_voice_config: SdkConfig = {}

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

    def set_update_config(self, config: SdkConfig):
        """
        Sets method-level configuration for update.

        :param SdkConfig config: Configuration dictionary to override service-level defaults.
        :return: The service instance for method chaining.
        """
        self._update_config = config
        return self

    def set_delete_config(self, config: SdkConfig):
        """
        Sets method-level configuration for delete.

        :param SdkConfig config: Configuration dictionary to override service-level defaults.
        :return: The service instance for method chaining.
        """
        self._delete_config = config
        return self

    def set_add_voice_config(self, config: SdkConfig):
        """
        Sets method-level configuration for add_voice.

        :param SdkConfig config: Configuration dictionary to override service-level defaults.
        :return: The service instance for method chaining.
        """
        self._add_voice_config = config
        return self

    def set_remove_voice_config(self, config: SdkConfig):
        """
        Sets method-level configuration for remove_voice.

        :param SdkConfig config: Configuration dictionary to override service-level defaults.
        :return: The service instance for method chaining.
        """
        self._remove_voice_config = config
        return self

    @property
    def with_raw_response(self) -> "RawCollectionsClient":
        """
        Returns a raw-response client whose methods mirror this resource but return
        ``HttpResponse[T]`` (parsed body plus the raw status code and headers) instead of
        the bare deserialized body.
        """
        return RawCollectionsClient(self)

    @cast_models
    def list(
        self, *, request_options: Optional[RequestOptions] = None
    ) -> GetUserVoiceCollectionsResponseModel:
        """
        Returns all the voice collections the user has access to, sorted by title.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetUserVoiceCollectionsResponseModel
            Successful Response

        Examples
        --------
        from elevenlabs import ElevenLabs
        from elevenlabs.environment import ElevenLabsEnvironment

        client = ElevenLabs(
            environment=ElevenLabsEnvironment.PRODUCTION,
        )
        client.voices.collections.list()
        """

        resolved_config = self._get_resolved_config(self._list_config, request_options)

        serialized_request = (
            Serializer(
                f"{self._resolve_base_url(resolved_config) or ElevenLabsEnvironment.DEFAULT.url}/v1/voices/collections",
                [],
                resolved_config,
            )
            .add_header("xi-api-key", self._global_headers.get("xi-api-key"))
            .serialize()
            .set_method("GET")
        )

        response, status, _ = self.send_request(serialized_request)
        return _typing_cast(
            GetUserVoiceCollectionsResponseModel,
            (
                None
                if response in (b"", "")
                else (
                    GetUserVoiceCollectionsResponseModel.model_validate(response)
                    if should_validate_response(resolved_config)
                    else construct_lenient(
                        GetUserVoiceCollectionsResponseModel, response
                    )
                )
            ),
        )

    @cast_models
    def create(
        self, *, title: str, icon: str, request_options: Optional[RequestOptions] = None
    ) -> UserVoiceCollectionResponseModel:
        """
        Creates a new voice collection. The caller becomes its admin.

        Parameters
        ----------
        title : str
            Title of the collection to create/update.

        icon : str
            Icon of the collection to create/update.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        UserVoiceCollectionResponseModel
            Successful Response

        Examples
        --------
        from elevenlabs import ElevenLabs
        from elevenlabs.environment import ElevenLabsEnvironment

        client = ElevenLabs(
            environment=ElevenLabsEnvironment.PRODUCTION,
        )
        client.voices.collections.create(
            title="title",
            icon="icon",
        )
        """

        resolved_config = self._get_resolved_config(
            self._create_config, request_options
        )

        request_body = build_request_model(
            BodyCreateVoiceCollectionV1VoicesCollectionsPost, title=title, icon=icon
        )
        Validator(BodyCreateVoiceCollectionV1VoicesCollectionsPost).validate(
            request_body, "request_body"
        )
        serialized_request = (
            Serializer(
                f"{self._resolve_base_url(resolved_config) or ElevenLabsEnvironment.DEFAULT.url}/v1/voices/collections",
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
            UserVoiceCollectionResponseModel,
            (
                None
                if response in (b"", "")
                else (
                    UserVoiceCollectionResponseModel.model_validate(response)
                    if should_validate_response(resolved_config)
                    else construct_lenient(UserVoiceCollectionResponseModel, response)
                )
            ),
        )

    @cast_models
    def get(
        self, collection_id: str, *, request_options: Optional[RequestOptions] = None
    ) -> UserVoiceCollectionResponseModel:
        """
        Returns a voice collection the user has access to.

        Parameters
        ----------
        collection_id : str
            Collection ID.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        UserVoiceCollectionResponseModel
            Successful Response

        Examples
        --------
        from elevenlabs import ElevenLabs
        from elevenlabs.environment import ElevenLabsEnvironment

        client = ElevenLabs(
            environment=ElevenLabsEnvironment.PRODUCTION,
        )
        client.voices.collections.get(
            collection_id="collection_id",
        )
        """

        Validator(str).validate(collection_id, "collection_id")

        resolved_config = self._get_resolved_config(self._get_config, request_options)

        serialized_request = (
            Serializer(
                f"{self._resolve_base_url(resolved_config) or ElevenLabsEnvironment.DEFAULT.url}/v1/voices/collections/{{collection_id}}",
                [],
                resolved_config,
            )
            .add_header("xi-api-key", self._global_headers.get("xi-api-key"))
            .add_path("collection_id", collection_id)
            .serialize()
            .set_method("GET")
        )

        response, status, _ = self.send_request(serialized_request)
        return _typing_cast(
            UserVoiceCollectionResponseModel,
            (
                None
                if response in (b"", "")
                else (
                    UserVoiceCollectionResponseModel.model_validate(response)
                    if should_validate_response(resolved_config)
                    else construct_lenient(UserVoiceCollectionResponseModel, response)
                )
            ),
        )

    @cast_models
    def update(
        self,
        collection_id: str,
        *,
        title: Union[str, None] = SENTINEL,
        icon: Union[str, None] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> UserVoiceCollectionResponseModel:
        """
        Updates the title and icon of a voice collection. Fields that are omitted are left unchanged. Requires editor access to the collection.

        Parameters
        ----------
        collection_id : str
            Collection ID.

        title : typing.Optional[str]
            Title of the collection to create/update.

        icon : typing.Optional[str]
            Icon of the collection to create/update.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        UserVoiceCollectionResponseModel
            Successful Response

        Examples
        --------
        from elevenlabs import ElevenLabs
        from elevenlabs.environment import ElevenLabsEnvironment

        client = ElevenLabs(
            environment=ElevenLabsEnvironment.PRODUCTION,
        )
        client.voices.collections.update(
            collection_id="collection_id",
        )
        """

        Validator(str).validate(collection_id, "collection_id")

        resolved_config = self._get_resolved_config(
            self._update_config, request_options
        )

        request_body = build_request_model(
            BodyUpdateVoiceCollectionV1VoicesCollectionsCollectionIdPatch,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {"title": title, "icon": icon}.items()
                    if v is not SENTINEL
                }
            ),
        )
        Validator(
            BodyUpdateVoiceCollectionV1VoicesCollectionsCollectionIdPatch
        ).is_optional().validate(request_body, "request_body")
        serialized_request = (
            Serializer(
                f"{self._resolve_base_url(resolved_config) or ElevenLabsEnvironment.DEFAULT.url}/v1/voices/collections/{{collection_id}}",
                [],
                resolved_config,
            )
            .add_header("xi-api-key", self._global_headers.get("xi-api-key"))
            .add_path("collection_id", collection_id)
            .serialize()
            .set_method("PATCH")
            .set_body(request_body)
        )

        response, status, _ = self.send_request(serialized_request)
        return _typing_cast(
            UserVoiceCollectionResponseModel,
            (
                None
                if response in (b"", "")
                else (
                    UserVoiceCollectionResponseModel.model_validate(response)
                    if should_validate_response(resolved_config)
                    else construct_lenient(UserVoiceCollectionResponseModel, response)
                )
            ),
        )

    @cast_models
    def delete(
        self, collection_id: str, *, request_options: Optional[RequestOptions] = None
    ) -> DeleteUserVoiceCollectionResponseModel:
        """
        Deletes a voice collection. The voices in it are not deleted. Requires admin access to the collection.

        Parameters
        ----------
        collection_id : str
            Collection ID.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        DeleteUserVoiceCollectionResponseModel
            Successful Response

        Examples
        --------
        from elevenlabs import ElevenLabs
        from elevenlabs.environment import ElevenLabsEnvironment

        client = ElevenLabs(
            environment=ElevenLabsEnvironment.PRODUCTION,
        )
        client.voices.collections.delete(
            collection_id="collection_id",
        )
        """

        Validator(str).validate(collection_id, "collection_id")

        resolved_config = self._get_resolved_config(
            self._delete_config, request_options
        )

        serialized_request = (
            Serializer(
                f"{self._resolve_base_url(resolved_config) or ElevenLabsEnvironment.DEFAULT.url}/v1/voices/collections/{{collection_id}}",
                [],
                resolved_config,
            )
            .add_header("xi-api-key", self._global_headers.get("xi-api-key"))
            .add_path("collection_id", collection_id)
            .serialize()
            .set_method("DELETE")
        )

        response, status, _ = self.send_request(serialized_request)
        return _typing_cast(
            DeleteUserVoiceCollectionResponseModel,
            (
                None
                if response in (b"", "")
                else (
                    DeleteUserVoiceCollectionResponseModel.model_validate(response)
                    if should_validate_response(resolved_config)
                    else construct_lenient(
                        DeleteUserVoiceCollectionResponseModel, response
                    )
                )
            ),
        )

    @cast_models
    def add_voice(
        self,
        collection_id: str,
        voice_id: str,
        *,
        request_options: Optional[RequestOptions] = None,
    ) -> AddVoiceToUserVoiceCollectionResponseModel:
        """
        Adds a voice to a voice collection. Adding a voice that is already in the collection succeeds without changes. Requires editor access to the collection.

        Parameters
        ----------
        collection_id : str
            Collection ID.

        voice_id : str
            Voice ID to be used, you can use https://api.elevenlabs.io/v1/voices to list all the available voices.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AddVoiceToUserVoiceCollectionResponseModel
            Successful Response

        Examples
        --------
        from elevenlabs import ElevenLabs
        from elevenlabs.environment import ElevenLabsEnvironment

        client = ElevenLabs(
            environment=ElevenLabsEnvironment.PRODUCTION,
        )
        client.voices.collections.add_voice(
            collection_id="collection_id",
            voice_id="21m00Tcm4TlvDq8ikWAM",
        )
        """

        Validator(str).validate(collection_id, "collection_id")
        Validator(str).validate(voice_id, "voice_id")

        resolved_config = self._get_resolved_config(
            self._add_voice_config, request_options
        )

        serialized_request = (
            Serializer(
                f"{self._resolve_base_url(resolved_config) or ElevenLabsEnvironment.DEFAULT.url}/v1/voices/collections/{{collection_id}}/voice/{{voice_id}}",
                [],
                resolved_config,
            )
            .add_header("xi-api-key", self._global_headers.get("xi-api-key"))
            .add_path("collection_id", collection_id)
            .add_path("voice_id", voice_id)
            .serialize()
            .set_method("POST")
        )

        response, status, _ = self.send_request(serialized_request)
        return _typing_cast(
            AddVoiceToUserVoiceCollectionResponseModel,
            (
                None
                if response in (b"", "")
                else (
                    AddVoiceToUserVoiceCollectionResponseModel.model_validate(response)
                    if should_validate_response(resolved_config)
                    else construct_lenient(
                        AddVoiceToUserVoiceCollectionResponseModel, response
                    )
                )
            ),
        )

    @cast_models
    def remove_voice(
        self,
        collection_id: str,
        voice_id: str,
        *,
        request_options: Optional[RequestOptions] = None,
    ) -> RemoveVoiceFromUserVoiceCollectionResponseModel:
        """
        Removes a voice from a voice collection. The voice itself is not deleted. Requires editor access to the collection.

        Parameters
        ----------
        collection_id : str
            Collection ID.

        voice_id : str
            Voice ID to be used, you can use https://api.elevenlabs.io/v1/voices to list all the available voices.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        RemoveVoiceFromUserVoiceCollectionResponseModel
            Successful Response

        Examples
        --------
        from elevenlabs import ElevenLabs
        from elevenlabs.environment import ElevenLabsEnvironment

        client = ElevenLabs(
            environment=ElevenLabsEnvironment.PRODUCTION,
        )
        client.voices.collections.remove_voice(
            collection_id="collection_id",
            voice_id="21m00Tcm4TlvDq8ikWAM",
        )
        """

        Validator(str).validate(collection_id, "collection_id")
        Validator(str).validate(voice_id, "voice_id")

        resolved_config = self._get_resolved_config(
            self._remove_voice_config, request_options
        )

        serialized_request = (
            Serializer(
                f"{self._resolve_base_url(resolved_config) or ElevenLabsEnvironment.DEFAULT.url}/v1/voices/collections/{{collection_id}}/voice/{{voice_id}}",
                [],
                resolved_config,
            )
            .add_header("xi-api-key", self._global_headers.get("xi-api-key"))
            .add_path("collection_id", collection_id)
            .add_path("voice_id", voice_id)
            .serialize()
            .set_method("DELETE")
        )

        response, status, _ = self.send_request(serialized_request)
        return _typing_cast(
            RemoveVoiceFromUserVoiceCollectionResponseModel,
            (
                None
                if response in (b"", "")
                else (
                    RemoveVoiceFromUserVoiceCollectionResponseModel.model_validate(
                        response
                    )
                    if should_validate_response(resolved_config)
                    else construct_lenient(
                        RemoveVoiceFromUserVoiceCollectionResponseModel, response
                    )
                )
            ),
        )


class RawCollectionsClient:
    """
    Raw-response client for CollectionsClient.

    Each method delegates to the matching :class:`CollectionsClient` method and wraps the result in
    an ``HttpResponse[T]`` so callers can read ``.data`` alongside ``.status_code`` and
    ``.headers``.
    """

    def __init__(self, client: CollectionsClient):
        self._client = client
        self._client_wrapper = client._client_wrapper

    def list(
        self, *, request_options: Optional[RequestOptions] = None
    ) -> HttpResponse[GetUserVoiceCollectionsResponseModel]:
        data = CollectionsClient.list(self._client, request_options=request_options)
        return HttpResponse(data=data, response=self._client._last_response)

    def create(
        self, *, title: str, icon: str, request_options: Optional[RequestOptions] = None
    ) -> HttpResponse[UserVoiceCollectionResponseModel]:
        data = CollectionsClient.create(
            self._client, title=title, icon=icon, request_options=request_options
        )
        return HttpResponse(data=data, response=self._client._last_response)

    def get(
        self, collection_id: str, *, request_options: Optional[RequestOptions] = None
    ) -> HttpResponse[UserVoiceCollectionResponseModel]:
        data = CollectionsClient.get(
            self._client, collection_id, request_options=request_options
        )
        return HttpResponse(data=data, response=self._client._last_response)

    def update(
        self,
        collection_id: str,
        *,
        title: Union[str, None] = SENTINEL,
        icon: Union[str, None] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[UserVoiceCollectionResponseModel]:
        data = CollectionsClient.update(
            self._client,
            collection_id,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {"title": title, "icon": icon}.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)

    def delete(
        self, collection_id: str, *, request_options: Optional[RequestOptions] = None
    ) -> HttpResponse[DeleteUserVoiceCollectionResponseModel]:
        data = CollectionsClient.delete(
            self._client, collection_id, request_options=request_options
        )
        return HttpResponse(data=data, response=self._client._last_response)

    def add_voice(
        self,
        collection_id: str,
        voice_id: str,
        *,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[AddVoiceToUserVoiceCollectionResponseModel]:
        data = CollectionsClient.add_voice(
            self._client, collection_id, voice_id, request_options=request_options
        )
        return HttpResponse(data=data, response=self._client._last_response)

    def remove_voice(
        self,
        collection_id: str,
        voice_id: str,
        *,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[RemoveVoiceFromUserVoiceCollectionResponseModel]:
        data = CollectionsClient.remove_voice(
            self._client, collection_id, voice_id, request_options=request_options
        )
        return HttpResponse(data=data, response=self._client._last_response)


class AsyncCollectionsClient(CollectionsClient):
    """
    Async wrapper for CollectionsClient. Mirrors the sync client's endpoints (awaitable) and, for a
    resource with sub-resources, its lazy child accessors (returning the async child clients).
    """

    @property
    def with_raw_response(self) -> "AsyncRawCollectionsClient":  # type: ignore[override]
        """
        Returns an async raw-response client whose methods mirror this resource but return
        ``HttpResponse[T]`` (parsed body plus the raw status code and headers).
        """
        return AsyncRawCollectionsClient(self)

    def list(  # type: ignore[override]
        self, *, request_options: Optional[RequestOptions] = None
    ) -> Awaitable[GetUserVoiceCollectionsResponseModel]:
        """
        Returns all the voice collections the user has access to, sorted by title.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetUserVoiceCollectionsResponseModel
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
            await client.voices.collections.list()


        asyncio.run(main())
        """
        return to_async(super().list)(request_options=request_options)

    def create(  # type: ignore[override]
        self, *, title: str, icon: str, request_options: Optional[RequestOptions] = None
    ) -> Awaitable[UserVoiceCollectionResponseModel]:
        """
        Creates a new voice collection. The caller becomes its admin.

        Parameters
        ----------
        title : str
            Title of the collection to create/update.

        icon : str
            Icon of the collection to create/update.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        UserVoiceCollectionResponseModel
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
            await client.voices.collections.create(
                title="title",
                icon="icon",
            )


        asyncio.run(main())
        """
        return to_async(super().create)(
            title=title, icon=icon, request_options=request_options
        )

    def get(  # type: ignore[override]
        self, collection_id: str, *, request_options: Optional[RequestOptions] = None
    ) -> Awaitable[UserVoiceCollectionResponseModel]:
        """
        Returns a voice collection the user has access to.

        Parameters
        ----------
        collection_id : str
            Collection ID.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        UserVoiceCollectionResponseModel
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
            await client.voices.collections.get(
                collection_id="collection_id",
            )


        asyncio.run(main())
        """
        return to_async(super().get)(collection_id, request_options=request_options)

    def update(  # type: ignore[override]
        self,
        collection_id: str,
        *,
        title: Union[str, None] = SENTINEL,
        icon: Union[str, None] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> Awaitable[UserVoiceCollectionResponseModel]:
        """
        Updates the title and icon of a voice collection. Fields that are omitted are left unchanged. Requires editor access to the collection.

        Parameters
        ----------
        collection_id : str
            Collection ID.

        title : typing.Optional[str]
            Title of the collection to create/update.

        icon : typing.Optional[str]
            Icon of the collection to create/update.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        UserVoiceCollectionResponseModel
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
            await client.voices.collections.update(
                collection_id="collection_id",
            )


        asyncio.run(main())
        """
        return to_async(super().update)(
            collection_id,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {"title": title, "icon": icon}.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )

    def delete(  # type: ignore[override]
        self, collection_id: str, *, request_options: Optional[RequestOptions] = None
    ) -> Awaitable[DeleteUserVoiceCollectionResponseModel]:
        """
        Deletes a voice collection. The voices in it are not deleted. Requires admin access to the collection.

        Parameters
        ----------
        collection_id : str
            Collection ID.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        DeleteUserVoiceCollectionResponseModel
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
            await client.voices.collections.delete(
                collection_id="collection_id",
            )


        asyncio.run(main())
        """
        return to_async(super().delete)(collection_id, request_options=request_options)

    def add_voice(  # type: ignore[override]
        self,
        collection_id: str,
        voice_id: str,
        *,
        request_options: Optional[RequestOptions] = None,
    ) -> Awaitable[AddVoiceToUserVoiceCollectionResponseModel]:
        """
        Adds a voice to a voice collection. Adding a voice that is already in the collection succeeds without changes. Requires editor access to the collection.

        Parameters
        ----------
        collection_id : str
            Collection ID.

        voice_id : str
            Voice ID to be used, you can use https://api.elevenlabs.io/v1/voices to list all the available voices.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AddVoiceToUserVoiceCollectionResponseModel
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
            await client.voices.collections.add_voice(
                collection_id="collection_id",
                voice_id="21m00Tcm4TlvDq8ikWAM",
            )


        asyncio.run(main())
        """
        return to_async(super().add_voice)(
            collection_id, voice_id, request_options=request_options
        )

    def remove_voice(  # type: ignore[override]
        self,
        collection_id: str,
        voice_id: str,
        *,
        request_options: Optional[RequestOptions] = None,
    ) -> Awaitable[RemoveVoiceFromUserVoiceCollectionResponseModel]:
        """
        Removes a voice from a voice collection. The voice itself is not deleted. Requires editor access to the collection.

        Parameters
        ----------
        collection_id : str
            Collection ID.

        voice_id : str
            Voice ID to be used, you can use https://api.elevenlabs.io/v1/voices to list all the available voices.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        RemoveVoiceFromUserVoiceCollectionResponseModel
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
            await client.voices.collections.remove_voice(
                collection_id="collection_id",
                voice_id="21m00Tcm4TlvDq8ikWAM",
            )


        asyncio.run(main())
        """
        return to_async(super().remove_voice)(
            collection_id, voice_id, request_options=request_options
        )


class AsyncRawCollectionsClient:
    """
    Async raw-response client for AsyncCollectionsClient.
    """

    def __init__(self, client: AsyncCollectionsClient):
        self._client = client
        self._client_wrapper = client._client_wrapper

    async def list(
        self, *, request_options: Optional[RequestOptions] = None
    ) -> HttpResponse[GetUserVoiceCollectionsResponseModel]:
        data = await AsyncCollectionsClient.list(
            self._client, request_options=request_options
        )
        return HttpResponse(data=data, response=self._client._last_response)

    async def create(
        self, *, title: str, icon: str, request_options: Optional[RequestOptions] = None
    ) -> HttpResponse[UserVoiceCollectionResponseModel]:
        data = await AsyncCollectionsClient.create(
            self._client, title=title, icon=icon, request_options=request_options
        )
        return HttpResponse(data=data, response=self._client._last_response)

    async def get(
        self, collection_id: str, *, request_options: Optional[RequestOptions] = None
    ) -> HttpResponse[UserVoiceCollectionResponseModel]:
        data = await AsyncCollectionsClient.get(
            self._client, collection_id, request_options=request_options
        )
        return HttpResponse(data=data, response=self._client._last_response)

    async def update(
        self,
        collection_id: str,
        *,
        title: Union[str, None] = SENTINEL,
        icon: Union[str, None] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[UserVoiceCollectionResponseModel]:
        data = await AsyncCollectionsClient.update(
            self._client,
            collection_id,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {"title": title, "icon": icon}.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)

    async def delete(
        self, collection_id: str, *, request_options: Optional[RequestOptions] = None
    ) -> HttpResponse[DeleteUserVoiceCollectionResponseModel]:
        data = await AsyncCollectionsClient.delete(
            self._client, collection_id, request_options=request_options
        )
        return HttpResponse(data=data, response=self._client._last_response)

    async def add_voice(
        self,
        collection_id: str,
        voice_id: str,
        *,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[AddVoiceToUserVoiceCollectionResponseModel]:
        data = await AsyncCollectionsClient.add_voice(
            self._client, collection_id, voice_id, request_options=request_options
        )
        return HttpResponse(data=data, response=self._client._last_response)

    async def remove_voice(
        self,
        collection_id: str,
        voice_id: str,
        *,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[RemoveVoiceFromUserVoiceCollectionResponseModel]:
        data = await AsyncCollectionsClient.remove_voice(
            self._client, collection_id, voice_id, request_options=request_options
        )
        return HttpResponse(data=data, response=self._client._last_response)
