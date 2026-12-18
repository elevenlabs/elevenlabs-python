from typing import Any, Optional, cast as _typing_cast, Union
from ..services.utils.validator import Validator
from ..services.utils.base_service import BaseService
from ..types.utils.cast_models import cast_models
from ..types.utils.base_model import construct_lenient
from ..types.utils.base_model import build_request_model
from ..types import (
    CreateEnvironmentRequest,
    EnvironmentResponse,
    EnvironmentsListResponse,
    HttpValidationError,
)
from ..net.transport.serializer import Serializer
from ..net.transport.http_response import HttpResponse
from ..net.sdk_config import should_validate_response
from ..net.sdk_config import SdkConfig
from ..net.environment.environment import ElevenLabsEnvironment
from ..core.request_options import RequestOptions
from ..services.async_.utils.to_async import to_async
from typing import Awaitable


class EnvironmentsClient(BaseService):
    """
    Fern-style resource client for EnvironmentsClient.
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

    def set_delete_config(self, config: SdkConfig):
        """
        Sets method-level configuration for delete.

        :param SdkConfig config: Configuration dictionary to override service-level defaults.
        :return: The service instance for method chaining.
        """
        self._delete_config = config
        return self

    @property
    def with_raw_response(self) -> "RawEnvironmentsClient":
        """
        Returns a raw-response client whose methods mirror this resource but return
        ``HttpResponse[T]`` (parsed body plus the raw status code and headers) instead of
        the bare deserialized body.
        """
        return RawEnvironmentsClient(self)

    @cast_models
    def list(
        self, *, request_options: Optional[RequestOptions] = None
    ) -> EnvironmentsListResponse:
        """
        List the workspace environments, including 'production'.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        EnvironmentsListResponse
            Successful Response

        Examples
        --------
        from elevenlabs import ElevenLabs
        from elevenlabs.environment import ElevenLabsEnvironment

        client = ElevenLabs(
            environment=ElevenLabsEnvironment.PRODUCTION,
        )
        client.environments.list()
        """

        resolved_config = self._get_resolved_config(self._list_config, request_options)

        serialized_request = (
            Serializer(
                f"{self._resolve_base_url(resolved_config) or ElevenLabsEnvironment.DEFAULT.url}/v1/convai/environments",
                [],
                resolved_config,
            )
            .add_header("xi-api-key", self._global_headers.get("xi-api-key"))
            .serialize()
            .set_method("GET")
        )

        response, status, _ = self.send_request(serialized_request)
        return _typing_cast(
            EnvironmentsListResponse,
            (
                None
                if response in (b"", "")
                else (
                    EnvironmentsListResponse.model_validate(response)
                    if should_validate_response(resolved_config)
                    else construct_lenient(EnvironmentsListResponse, response)
                )
            ),
        )

    @cast_models
    def create(
        self, *, name: str, request_options: Optional[RequestOptions] = None
    ) -> EnvironmentResponse:
        """
        Create a workspace environment. Variables without a value for it fall back to their production value.

        Parameters
        ----------
        name : str
            Unique name of the environment, e.g. 'staging'.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        EnvironmentResponse
            Successful Response

        Examples
        --------
        from elevenlabs import ElevenLabs
        from elevenlabs.environment import ElevenLabsEnvironment

        client = ElevenLabs(
            environment=ElevenLabsEnvironment.PRODUCTION,
        )
        client.environments.create(
            name="name",
        )
        """

        resolved_config = self._get_resolved_config(
            self._create_config, request_options
        )

        request_body = build_request_model(CreateEnvironmentRequest, name=name)
        Validator(CreateEnvironmentRequest).validate(request_body, "request_body")
        serialized_request = (
            Serializer(
                f"{self._resolve_base_url(resolved_config) or ElevenLabsEnvironment.DEFAULT.url}/v1/convai/environments",
                [],
                resolved_config,
            )
            .add_header("xi-api-key", self._global_headers.get("xi-api-key"))
            .serialize()
            .set_method("POST")
            .set_body(request_body)
        )

        response, status, content = self.send_request(serialized_request)
        return _typing_cast(
            EnvironmentResponse,
            (
                None
                if response in (b"", "")
                else (
                    EnvironmentResponse.model_validate(response)
                    if should_validate_response(resolved_config)
                    else construct_lenient(EnvironmentResponse, response)
                )
            ),
        )

    @cast_models
    def delete(
        self, environment: str, *, request_options: Optional[RequestOptions] = None
    ) -> None:
        """
        Delete a workspace environment and remove its values from all environment variables. 'production' cannot be deleted.

        Parameters
        ----------
        environment : str
            Name of the environment to delete, e.g. 'staging'.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None
            Environment deleted

        Examples
        --------
        from elevenlabs import ElevenLabs
        from elevenlabs.environment import ElevenLabsEnvironment

        client = ElevenLabs(
            environment=ElevenLabsEnvironment.PRODUCTION,
        )
        client.environments.delete(
            environment="environment",
        )
        """

        Validator(str).validate(environment, "environment")

        resolved_config = self._get_resolved_config(
            self._delete_config, request_options
        )

        serialized_request = (
            Serializer(
                f"{self._resolve_base_url(resolved_config) or ElevenLabsEnvironment.DEFAULT.url}/v1/convai/environments/{{environment}}",
                [],
                resolved_config,
            )
            .add_header("xi-api-key", self._global_headers.get("xi-api-key"))
            .add_path("environment", environment)
            .serialize()
            .set_method("DELETE")
        )

        response, status, content = self.send_request(serialized_request)


class RawEnvironmentsClient:
    """
    Raw-response client for EnvironmentsClient.

    Each method delegates to the matching :class:`EnvironmentsClient` method and wraps the result in
    an ``HttpResponse[T]`` so callers can read ``.data`` alongside ``.status_code`` and
    ``.headers``.
    """

    def __init__(self, client: EnvironmentsClient):
        self._client = client
        self._client_wrapper = client._client_wrapper

    def list(
        self, *, request_options: Optional[RequestOptions] = None
    ) -> HttpResponse[EnvironmentsListResponse]:
        data = EnvironmentsClient.list(self._client, request_options=request_options)
        return HttpResponse(data=data, response=self._client._last_response)

    def create(
        self, *, name: str, request_options: Optional[RequestOptions] = None
    ) -> HttpResponse[EnvironmentResponse]:
        data = EnvironmentsClient.create(
            self._client, name=name, request_options=request_options
        )
        return HttpResponse(data=data, response=self._client._last_response)

    def delete(
        self, environment: str, *, request_options: Optional[RequestOptions] = None
    ) -> HttpResponse[None]:
        EnvironmentsClient.delete(
            self._client, environment, request_options=request_options
        )
        return HttpResponse(data=None, response=self._client._last_response)


class AsyncEnvironmentsClient(EnvironmentsClient):
    """
    Async wrapper for EnvironmentsClient. Mirrors the sync client's endpoints (awaitable) and, for a
    resource with sub-resources, its lazy child accessors (returning the async child clients).
    """

    @property
    def with_raw_response(self) -> "AsyncRawEnvironmentsClient":  # type: ignore[override]
        """
        Returns an async raw-response client whose methods mirror this resource but return
        ``HttpResponse[T]`` (parsed body plus the raw status code and headers).
        """
        return AsyncRawEnvironmentsClient(self)

    def list(  # type: ignore[override]
        self, *, request_options: Optional[RequestOptions] = None
    ) -> Awaitable[EnvironmentsListResponse]:
        """
        List the workspace environments, including 'production'.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        EnvironmentsListResponse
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
            await client.environments.list()


        asyncio.run(main())
        """
        return to_async(super().list)(request_options=request_options)

    def create(  # type: ignore[override]
        self, *, name: str, request_options: Optional[RequestOptions] = None
    ) -> Awaitable[EnvironmentResponse]:
        """
        Create a workspace environment. Variables without a value for it fall back to their production value.

        Parameters
        ----------
        name : str
            Unique name of the environment, e.g. 'staging'.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        EnvironmentResponse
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
            await client.environments.create(
                name="name",
            )


        asyncio.run(main())
        """
        return to_async(super().create)(name=name, request_options=request_options)

    def delete(  # type: ignore[override]
        self, environment: str, *, request_options: Optional[RequestOptions] = None
    ) -> Awaitable[None]:
        """
        Delete a workspace environment and remove its values from all environment variables. 'production' cannot be deleted.

        Parameters
        ----------
        environment : str
            Name of the environment to delete, e.g. 'staging'.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None
            Environment deleted

        Examples
        --------
        import asyncio

        from elevenlabs import AsyncElevenLabs
        from elevenlabs.environment import ElevenLabsEnvironment

        client = AsyncElevenLabs(
            environment=ElevenLabsEnvironment.PRODUCTION,
        )


        async def main() -> None:
            await client.environments.delete(
                environment="environment",
            )


        asyncio.run(main())
        """
        return to_async(super().delete)(environment, request_options=request_options)


class AsyncRawEnvironmentsClient:
    """
    Async raw-response client for AsyncEnvironmentsClient.
    """

    def __init__(self, client: AsyncEnvironmentsClient):
        self._client = client
        self._client_wrapper = client._client_wrapper

    async def list(
        self, *, request_options: Optional[RequestOptions] = None
    ) -> HttpResponse[EnvironmentsListResponse]:
        data = await AsyncEnvironmentsClient.list(
            self._client, request_options=request_options
        )
        return HttpResponse(data=data, response=self._client._last_response)

    async def create(
        self, *, name: str, request_options: Optional[RequestOptions] = None
    ) -> HttpResponse[EnvironmentResponse]:
        data = await AsyncEnvironmentsClient.create(
            self._client, name=name, request_options=request_options
        )
        return HttpResponse(data=data, response=self._client._last_response)

    async def delete(
        self, environment: str, *, request_options: Optional[RequestOptions] = None
    ) -> HttpResponse[None]:
        await AsyncEnvironmentsClient.delete(
            self._client, environment, request_options=request_options
        )
        return HttpResponse(data=None, response=self._client._last_response)
