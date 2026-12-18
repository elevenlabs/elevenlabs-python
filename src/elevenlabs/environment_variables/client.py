from typing import Any, Optional, cast as _typing_cast, Dict, Union
from ..services.utils.validator import Validator
from ..services.utils.base_service import BaseService
from ..types.utils.sentinel import SENTINEL
from ..types.utils.cast_models import cast_models
from ..types.utils.base_model import construct_lenient
from ..types.utils.base_model import build_request_model
from ..types import (
    CreateEnvironmentVariablesRequestBody,
    EnvironmentVariableResponse,
    EnvironmentVariablesListResponse,
    HttpValidationError,
    ListType,
    UpdateEnvironmentVariableRequest,
    UpdateEnvironmentVariableRequestValuesValue,
)
from ..net.transport.serializer import Serializer
from ..net.transport.http_response import HttpResponse
from ..net.sdk_config import should_validate_response
from ..net.sdk_config import SdkConfig
from ..net.environment.environment import ElevenLabsEnvironment
from ..core.request_options import RequestOptions
from ..services.async_.utils.to_async import to_async
from typing import Awaitable


class EnvironmentVariablesClient(BaseService):
    """
    Fern-style resource client for EnvironmentVariablesClient.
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

    @property
    def with_raw_response(self) -> "RawEnvironmentVariablesClient":
        """
        Returns a raw-response client whose methods mirror this resource but return
        ``HttpResponse[T]`` (parsed body plus the raw status code and headers) instead of
        the bare deserialized body.
        """
        return RawEnvironmentVariablesClient(self)

    @cast_models
    def list(
        self,
        *,
        cursor: Union[str, None] = SENTINEL,
        page_size: Union[int, None] = SENTINEL,
        label: Union[str, None] = SENTINEL,
        environment: Union[str, None] = SENTINEL,
        type: Union[ListType, None] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> EnvironmentVariablesListResponse:
        """
        List all environment variables for the workspace with optional filtering

        Parameters
        ----------
        cursor : typing.Optional[str]
            Pagination cursor from previous response

        page_size : typing.Optional[int]
            Number of items to return (1-100)

        label : typing.Optional[str]
            Filter by exact label match

        environment : typing.Optional[str]
            Filter to only return variables that have this environment. When specified, the values dict in the response will only contain this environment.

        type : typing.Optional[ListType]
            Filter by variable type

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        EnvironmentVariablesListResponse
            Successful Response

        Examples
        --------
        from elevenlabs import ElevenLabs
        from elevenlabs.environment import ElevenLabsEnvironment
        from elevenlabs.types import ListType

        client = ElevenLabs(
            environment=ElevenLabsEnvironment.PRODUCTION,
        )
        client.environment_variables.list(
            cursor="cursor",
            page_size=100,
            label="label",
            environment="environment",
            type="string",
        )
        """

        Validator(str).is_optional().is_nullable().validate(cursor, "cursor")
        Validator(int).is_optional().is_nullable().validate(page_size, "page_size")
        Validator(str).is_optional().is_nullable().validate(label, "label")
        Validator(str).is_optional().is_nullable().validate(environment, "environment")
        Validator(ListType).is_optional().is_nullable().validate(type, "type")

        resolved_config = self._get_resolved_config(self._list_config, request_options)

        serialized_request = (
            Serializer(
                f"{self._resolve_base_url(resolved_config) or ElevenLabsEnvironment.DEFAULT.url}/v1/convai/environment-variables",
                [],
                resolved_config,
            )
            .add_header("xi-api-key", self._global_headers.get("xi-api-key"))
            .add_query("cursor", cursor)
            .add_query("page_size", page_size)
            .add_query("label", label)
            .add_query("environment", environment)
            .add_query("type", type)
            .serialize()
            .set_method("GET")
        )

        response, status, content = self.send_request(serialized_request)
        return _typing_cast(
            EnvironmentVariablesListResponse,
            (
                None
                if response in (b"", "")
                else (
                    EnvironmentVariablesListResponse.model_validate(response)
                    if should_validate_response(resolved_config)
                    else construct_lenient(EnvironmentVariablesListResponse, response)
                )
            ),
        )

    @cast_models
    def create(
        self,
        *,
        request: CreateEnvironmentVariablesRequestBody,
        request_options: Optional[RequestOptions] = None,
    ) -> EnvironmentVariableResponse:
        """
        Create a new environment variable for the workspace

        Parameters
        ----------
        request : CreateEnvironmentVariablesRequestBody

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        EnvironmentVariableResponse
            Successful Response

        Examples
        --------
        from elevenlabs import ElevenLabs
        from elevenlabs.environment import ElevenLabsEnvironment
        from elevenlabs.types import CreateStringEnvironmentVariableRequest

        client = ElevenLabs(
            environment=ElevenLabsEnvironment.PRODUCTION,
        )
        client.environment_variables.create(
            request=CreateStringEnvironmentVariableRequest(
                type="string",
                label="label",
                values={}
            ),
        )
        """

        resolved_config = self._get_resolved_config(
            self._create_config, request_options
        )

        request_body = request
        Validator(CreateEnvironmentVariablesRequestBody).validate(
            request_body, "request_body"
        )
        serialized_request = (
            Serializer(
                f"{self._resolve_base_url(resolved_config) or ElevenLabsEnvironment.DEFAULT.url}/v1/convai/environment-variables",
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
            EnvironmentVariableResponse,
            (
                None
                if response in (b"", "")
                else (
                    EnvironmentVariableResponse.model_validate(response)
                    if should_validate_response(resolved_config)
                    else construct_lenient(EnvironmentVariableResponse, response)
                )
            ),
        )

    @cast_models
    def get(
        self, env_var_id: str, *, request_options: Optional[RequestOptions] = None
    ) -> EnvironmentVariableResponse:
        """
        Get a specific environment variable by ID

        Parameters
        ----------
        env_var_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        EnvironmentVariableResponse
            Successful Response

        Examples
        --------
        from elevenlabs import ElevenLabs
        from elevenlabs.environment import ElevenLabsEnvironment

        client = ElevenLabs(
            environment=ElevenLabsEnvironment.PRODUCTION,
        )
        client.environment_variables.get(
            env_var_id="env_var_id",
        )
        """

        Validator(str).validate(env_var_id, "env_var_id")

        resolved_config = self._get_resolved_config(self._get_config, request_options)

        serialized_request = (
            Serializer(
                f"{self._resolve_base_url(resolved_config) or ElevenLabsEnvironment.DEFAULT.url}/v1/convai/environment-variables/{{env_var_id}}",
                [],
                resolved_config,
            )
            .add_header("xi-api-key", self._global_headers.get("xi-api-key"))
            .add_path("env_var_id", env_var_id)
            .serialize()
            .set_method("GET")
        )

        response, status, content = self.send_request(serialized_request)
        return _typing_cast(
            EnvironmentVariableResponse,
            (
                None
                if response in (b"", "")
                else (
                    EnvironmentVariableResponse.model_validate(response)
                    if should_validate_response(resolved_config)
                    else construct_lenient(EnvironmentVariableResponse, response)
                )
            ),
        )

    @cast_models
    def update(
        self,
        env_var_id: str,
        *,
        values: Dict[str, UpdateEnvironmentVariableRequestValuesValue],
        request_options: Optional[RequestOptions] = None,
    ) -> EnvironmentVariableResponse:
        """
        Replace an environment variable's values. Use null to remove its value for an environment (except production); delete an environment with DELETE /v1/convai/environments/{environment}.

        Parameters
        ----------
        env_var_id : str

        values : typing.Dict[str, UpdateEnvironmentVariableRequestValuesValue]
            Values to replace. Set to null to remove the value for an environment (except 'production').

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        EnvironmentVariableResponse
            Successful Response

        Examples
        --------
        from elevenlabs import ElevenLabs
        from elevenlabs.environment import ElevenLabsEnvironment

        client = ElevenLabs(
            environment=ElevenLabsEnvironment.PRODUCTION,
        )
        client.environment_variables.update(
            env_var_id="env_var_id",
            values={},
        )
        """

        Validator(str).validate(env_var_id, "env_var_id")

        resolved_config = self._get_resolved_config(
            self._update_config, request_options
        )

        request_body = build_request_model(
            UpdateEnvironmentVariableRequest, values=values
        )
        Validator(UpdateEnvironmentVariableRequest).validate(
            request_body, "request_body"
        )
        serialized_request = (
            Serializer(
                f"{self._resolve_base_url(resolved_config) or ElevenLabsEnvironment.DEFAULT.url}/v1/convai/environment-variables/{{env_var_id}}",
                [],
                resolved_config,
            )
            .add_header("xi-api-key", self._global_headers.get("xi-api-key"))
            .add_path("env_var_id", env_var_id)
            .serialize()
            .set_method("PATCH")
            .set_body(request_body)
        )

        response, status, content = self.send_request(serialized_request)
        return _typing_cast(
            EnvironmentVariableResponse,
            (
                None
                if response in (b"", "")
                else (
                    EnvironmentVariableResponse.model_validate(response)
                    if should_validate_response(resolved_config)
                    else construct_lenient(EnvironmentVariableResponse, response)
                )
            ),
        )

    @cast_models
    def delete(
        self, env_var_id: str, *, request_options: Optional[RequestOptions] = None
    ) -> None:
        """
        Delete an environment variable and its values in all environments. The delete is rejected while the latest version of an unarchived agent branch, a tool, an MCP server or the workspace conversation initiation webhook uses the variable. Archived branches and earlier versions are not checked.

        Parameters
        ----------
        env_var_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None
            Environment variable deleted

        Examples
        --------
        from elevenlabs import ElevenLabs
        from elevenlabs.environment import ElevenLabsEnvironment

        client = ElevenLabs(
            environment=ElevenLabsEnvironment.PRODUCTION,
        )
        client.environment_variables.delete(
            env_var_id="env_var_id",
        )
        """

        Validator(str).validate(env_var_id, "env_var_id")

        resolved_config = self._get_resolved_config(
            self._delete_config, request_options
        )

        serialized_request = (
            Serializer(
                f"{self._resolve_base_url(resolved_config) or ElevenLabsEnvironment.DEFAULT.url}/v1/convai/environment-variables/{{env_var_id}}",
                [],
                resolved_config,
            )
            .add_header("xi-api-key", self._global_headers.get("xi-api-key"))
            .add_path("env_var_id", env_var_id)
            .serialize()
            .set_method("DELETE")
        )

        response, status, content = self.send_request(serialized_request)


class RawEnvironmentVariablesClient:
    """
    Raw-response client for EnvironmentVariablesClient.

    Each method delegates to the matching :class:`EnvironmentVariablesClient` method and wraps the result in
    an ``HttpResponse[T]`` so callers can read ``.data`` alongside ``.status_code`` and
    ``.headers``.
    """

    def __init__(self, client: EnvironmentVariablesClient):
        self._client = client
        self._client_wrapper = client._client_wrapper

    def list(
        self,
        *,
        cursor: Union[str, None] = SENTINEL,
        page_size: Union[int, None] = SENTINEL,
        label: Union[str, None] = SENTINEL,
        environment: Union[str, None] = SENTINEL,
        type: Union[ListType, None] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[EnvironmentVariablesListResponse]:
        data = EnvironmentVariablesClient.list(
            self._client,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "cursor": cursor,
                        "page_size": page_size,
                        "label": label,
                        "environment": environment,
                        "type": type,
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
        request: CreateEnvironmentVariablesRequestBody,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[EnvironmentVariableResponse]:
        data = EnvironmentVariablesClient.create(
            self._client, request=request, request_options=request_options
        )
        return HttpResponse(data=data, response=self._client._last_response)

    def get(
        self, env_var_id: str, *, request_options: Optional[RequestOptions] = None
    ) -> HttpResponse[EnvironmentVariableResponse]:
        data = EnvironmentVariablesClient.get(
            self._client, env_var_id, request_options=request_options
        )
        return HttpResponse(data=data, response=self._client._last_response)

    def update(
        self,
        env_var_id: str,
        *,
        values: Dict[str, UpdateEnvironmentVariableRequestValuesValue],
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[EnvironmentVariableResponse]:
        data = EnvironmentVariablesClient.update(
            self._client, env_var_id, values=values, request_options=request_options
        )
        return HttpResponse(data=data, response=self._client._last_response)

    def delete(
        self, env_var_id: str, *, request_options: Optional[RequestOptions] = None
    ) -> HttpResponse[None]:
        EnvironmentVariablesClient.delete(
            self._client, env_var_id, request_options=request_options
        )
        return HttpResponse(data=None, response=self._client._last_response)


class AsyncEnvironmentVariablesClient(EnvironmentVariablesClient):
    """
    Async wrapper for EnvironmentVariablesClient. Mirrors the sync client's endpoints (awaitable) and, for a
    resource with sub-resources, its lazy child accessors (returning the async child clients).
    """

    @property
    def with_raw_response(self) -> "AsyncRawEnvironmentVariablesClient":  # type: ignore[override]
        """
        Returns an async raw-response client whose methods mirror this resource but return
        ``HttpResponse[T]`` (parsed body plus the raw status code and headers).
        """
        return AsyncRawEnvironmentVariablesClient(self)

    def list(  # type: ignore[override]
        self,
        *,
        cursor: Union[str, None] = SENTINEL,
        page_size: Union[int, None] = SENTINEL,
        label: Union[str, None] = SENTINEL,
        environment: Union[str, None] = SENTINEL,
        type: Union[ListType, None] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> Awaitable[EnvironmentVariablesListResponse]:
        """
        List all environment variables for the workspace with optional filtering

        Parameters
        ----------
        cursor : typing.Optional[str]
            Pagination cursor from previous response

        page_size : typing.Optional[int]
            Number of items to return (1-100)

        label : typing.Optional[str]
            Filter by exact label match

        environment : typing.Optional[str]
            Filter to only return variables that have this environment. When specified, the values dict in the response will only contain this environment.

        type : typing.Optional[ListType]
            Filter by variable type

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        EnvironmentVariablesListResponse
            Successful Response

        Examples
        --------
        import asyncio

        from elevenlabs import AsyncElevenLabs
        from elevenlabs.environment import ElevenLabsEnvironment
        from elevenlabs.types import ListType

        client = AsyncElevenLabs(
            environment=ElevenLabsEnvironment.PRODUCTION,
        )


        async def main() -> None:
            await client.environment_variables.list(
                cursor="cursor",
                page_size=100,
                label="label",
                environment="environment",
                type="string",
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
                        "label": label,
                        "environment": environment,
                        "type": type,
                    }.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )

    def create(  # type: ignore[override]
        self,
        *,
        request: CreateEnvironmentVariablesRequestBody,
        request_options: Optional[RequestOptions] = None,
    ) -> Awaitable[EnvironmentVariableResponse]:
        """
        Create a new environment variable for the workspace

        Parameters
        ----------
        request : CreateEnvironmentVariablesRequestBody

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        EnvironmentVariableResponse
            Successful Response

        Examples
        --------
        import asyncio

        from elevenlabs import AsyncElevenLabs
        from elevenlabs.environment import ElevenLabsEnvironment
        from elevenlabs.types import CreateStringEnvironmentVariableRequest

        client = AsyncElevenLabs(
            environment=ElevenLabsEnvironment.PRODUCTION,
        )


        async def main() -> None:
            await client.environment_variables.create(
                request=CreateStringEnvironmentVariableRequest(
                    type="string",
                    label="label",
                    values={}
                ),
            )


        asyncio.run(main())
        """
        return to_async(super().create)(
            request=request, request_options=request_options
        )

    def get(  # type: ignore[override]
        self, env_var_id: str, *, request_options: Optional[RequestOptions] = None
    ) -> Awaitable[EnvironmentVariableResponse]:
        """
        Get a specific environment variable by ID

        Parameters
        ----------
        env_var_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        EnvironmentVariableResponse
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
            await client.environment_variables.get(
                env_var_id="env_var_id",
            )


        asyncio.run(main())
        """
        return to_async(super().get)(env_var_id, request_options=request_options)

    def update(  # type: ignore[override]
        self,
        env_var_id: str,
        *,
        values: Dict[str, UpdateEnvironmentVariableRequestValuesValue],
        request_options: Optional[RequestOptions] = None,
    ) -> Awaitable[EnvironmentVariableResponse]:
        """
        Replace an environment variable's values. Use null to remove its value for an environment (except production); delete an environment with DELETE /v1/convai/environments/{environment}.

        Parameters
        ----------
        env_var_id : str

        values : typing.Dict[str, UpdateEnvironmentVariableRequestValuesValue]
            Values to replace. Set to null to remove the value for an environment (except 'production').

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        EnvironmentVariableResponse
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
            await client.environment_variables.update(
                env_var_id="env_var_id",
                values={},
            )


        asyncio.run(main())
        """
        return to_async(super().update)(
            env_var_id, values=values, request_options=request_options
        )

    def delete(  # type: ignore[override]
        self, env_var_id: str, *, request_options: Optional[RequestOptions] = None
    ) -> Awaitable[None]:
        """
        Delete an environment variable and its values in all environments. The delete is rejected while the latest version of an unarchived agent branch, a tool, an MCP server or the workspace conversation initiation webhook uses the variable. Archived branches and earlier versions are not checked.

        Parameters
        ----------
        env_var_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None
            Environment variable deleted

        Examples
        --------
        import asyncio

        from elevenlabs import AsyncElevenLabs
        from elevenlabs.environment import ElevenLabsEnvironment

        client = AsyncElevenLabs(
            environment=ElevenLabsEnvironment.PRODUCTION,
        )


        async def main() -> None:
            await client.environment_variables.delete(
                env_var_id="env_var_id",
            )


        asyncio.run(main())
        """
        return to_async(super().delete)(env_var_id, request_options=request_options)


class AsyncRawEnvironmentVariablesClient:
    """
    Async raw-response client for AsyncEnvironmentVariablesClient.
    """

    def __init__(self, client: AsyncEnvironmentVariablesClient):
        self._client = client
        self._client_wrapper = client._client_wrapper

    async def list(
        self,
        *,
        cursor: Union[str, None] = SENTINEL,
        page_size: Union[int, None] = SENTINEL,
        label: Union[str, None] = SENTINEL,
        environment: Union[str, None] = SENTINEL,
        type: Union[ListType, None] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[EnvironmentVariablesListResponse]:
        data = await AsyncEnvironmentVariablesClient.list(
            self._client,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "cursor": cursor,
                        "page_size": page_size,
                        "label": label,
                        "environment": environment,
                        "type": type,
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
        request: CreateEnvironmentVariablesRequestBody,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[EnvironmentVariableResponse]:
        data = await AsyncEnvironmentVariablesClient.create(
            self._client, request=request, request_options=request_options
        )
        return HttpResponse(data=data, response=self._client._last_response)

    async def get(
        self, env_var_id: str, *, request_options: Optional[RequestOptions] = None
    ) -> HttpResponse[EnvironmentVariableResponse]:
        data = await AsyncEnvironmentVariablesClient.get(
            self._client, env_var_id, request_options=request_options
        )
        return HttpResponse(data=data, response=self._client._last_response)

    async def update(
        self,
        env_var_id: str,
        *,
        values: Dict[str, UpdateEnvironmentVariableRequestValuesValue],
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[EnvironmentVariableResponse]:
        data = await AsyncEnvironmentVariablesClient.update(
            self._client, env_var_id, values=values, request_options=request_options
        )
        return HttpResponse(data=data, response=self._client._last_response)

    async def delete(
        self, env_var_id: str, *, request_options: Optional[RequestOptions] = None
    ) -> HttpResponse[None]:
        await AsyncEnvironmentVariablesClient.delete(
            self._client, env_var_id, request_options=request_options
        )
        return HttpResponse(data=None, response=self._client._last_response)
