from typing import Any, Optional, cast as _typing_cast, Union
from .....services.utils.validator import Validator
from .....services.utils.base_service import BaseService
from .....types.utils.sentinel import SENTINEL
from .....types.utils.cast_models import cast_models
from .....types.utils.base_model import construct_lenient
from .....types import (
    HttpValidationError,
    PermittedGetTestInvocationsPageResponseModel,
    PermittedGetTestSuiteInvocationResponseModel,
)
from .....net.transport.serializer import Serializer
from .....net.transport.http_response import HttpResponse
from .....net.sdk_config import should_validate_response
from .....net.sdk_config import SdkConfig
from .....net.environment.environment import ElevenLabsEnvironment
from .....core.request_options import RequestOptions
from .....services.async_.utils.to_async import to_async
from typing import Awaitable


class InvocationsClient(BaseService):
    """
    Fern-style resource client for InvocationsClient.
    Exposes this resource's endpoints and, when the resource has sub-resources, lazy
    accessors to its child clients (`client.<parent>.<child>.method(...)`).
    Inherits authentication, base-url and request handling from BaseService.
    """

    def __init__(self, *args, **kwargs):
        """Initialize the resource client, its child clients and method-level configs."""
        super().__init__(*args, **kwargs)
        self._raw_client = self.with_raw_response
        self._list_config: SdkConfig = {}
        self._get_config: SdkConfig = {}

    def set_list_config(self, config: SdkConfig):
        """
        Sets method-level configuration for list.

        :param SdkConfig config: Configuration dictionary to override service-level defaults.
        :return: The service instance for method chaining.
        """
        self._list_config = config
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
    def with_raw_response(self) -> "RawInvocationsClient":
        """
        Returns a raw-response client whose methods mirror this resource but return
        ``HttpResponse[T]`` (parsed body plus the raw status code and headers) instead of
        the bare deserialized body.
        """
        return RawInvocationsClient(self)

    @cast_models
    def list(
        self,
        *,
        agent_id: Union[str, None] = SENTINEL,
        branch_id: Union[str, None] = SENTINEL,
        created_by_user_id: Union[str, None] = SENTINEL,
        test_id: Union[str, None] = SENTINEL,
        start_time: Union[int, None] = SENTINEL,
        end_time: Union[int, None] = SENTINEL,
        version_id: Union[str, None] = SENTINEL,
        page_size: Union[int, None] = SENTINEL,
        search: Union[str, None] = SENTINEL,
        cursor: Union[str, None] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> PermittedGetTestInvocationsPageResponseModel:
        """
        Lists all test invocations with pagination support and optional search filtering, withholding fields the caller lacks permission to view.

        Parameters
        ----------
        agent_id : typing.Optional[str]
            Filter by agent ID

        branch_id : typing.Optional[str]
            Filter by branch ID

        created_by_user_id : typing.Optional[str]
            Filter by test run creator user ID

        test_id : typing.Optional[str]
            Filter by test ID

        start_time : typing.Optional[int]
            Inclusive lower bound on created_at, in unix seconds

        end_time : typing.Optional[int]
            Inclusive upper bound on created_at, in unix seconds

        version_id : typing.Optional[str]
            Filter by agent version

        page_size : typing.Optional[int]
            How many Tests to return at maximum. Can not exceed 100, defaults to 30.

        search : typing.Optional[str]
            Search query to filter tests and folders by name.

        cursor : typing.Optional[str]
            Used for fetching next page. Cursor is returned in the response.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PermittedGetTestInvocationsPageResponseModel
            Successful Response

        Examples
        --------
        from elevenlabs import ElevenLabs
        from elevenlabs.environment import ElevenLabsEnvironment

        client = ElevenLabs(
            environment=ElevenLabsEnvironment.PRODUCTION,
        )
        client.agents.scoped.tests.invocations.list(
            agent_id="agent_id",
            branch_id="branch_id",
            created_by_user_id="created_by_user_id",
            test_id="test_id",
            start_time=2,
            end_time=7,
            version_id="version_id",
            page_size=30,
            search="search",
            cursor="cursor",
        )
        """

        Validator(str).is_optional().is_nullable().validate(agent_id, "agent_id")
        Validator(str).is_optional().is_nullable().validate(branch_id, "branch_id")
        Validator(str).is_optional().is_nullable().validate(
            created_by_user_id, "created_by_user_id"
        )
        Validator(str).is_optional().is_nullable().validate(test_id, "test_id")
        Validator(int).is_optional().is_nullable().validate(start_time, "start_time")
        Validator(int).is_optional().is_nullable().validate(end_time, "end_time")
        Validator(str).is_optional().is_nullable().validate(version_id, "version_id")
        Validator(int).is_optional().is_nullable().validate(page_size, "page_size")
        Validator(str).is_optional().is_nullable().validate(search, "search")
        Validator(str).is_optional().is_nullable().validate(cursor, "cursor")

        resolved_config = self._get_resolved_config(self._list_config, request_options)

        serialized_request = (
            Serializer(
                f"{self._resolve_base_url(resolved_config) or ElevenLabsEnvironment.DEFAULT.url}/v1/convai/scoped/test-invocations",
                [],
                resolved_config,
            )
            .add_header("xi-api-key", self._global_headers.get("xi-api-key"))
            .add_query("agent_id", agent_id)
            .add_query("branch_id", branch_id)
            .add_query("created_by_user_id", created_by_user_id)
            .add_query("test_id", test_id)
            .add_query("start_time", start_time)
            .add_query("end_time", end_time)
            .add_query("version_id", version_id)
            .add_query("page_size", page_size)
            .add_query("search", search)
            .add_query("cursor", cursor)
            .serialize()
            .set_method("GET")
        )

        response, status, _ = self.send_request(serialized_request)
        return _typing_cast(
            PermittedGetTestInvocationsPageResponseModel,
            (
                None
                if response in (b"", "")
                else (
                    PermittedGetTestInvocationsPageResponseModel.model_validate(
                        response
                    )
                    if should_validate_response(resolved_config)
                    else construct_lenient(
                        PermittedGetTestInvocationsPageResponseModel, response
                    )
                )
            ),
        )

    @cast_models
    def get(
        self,
        test_invocation_id: str,
        *,
        request_options: Optional[RequestOptions] = None,
    ) -> PermittedGetTestSuiteInvocationResponseModel:
        """
        Gets a test invocation by ID, withholding fields the caller lacks permission to view.

        Parameters
        ----------
        test_invocation_id : str
            The id of a test invocation. This is returned when tests are run.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PermittedGetTestSuiteInvocationResponseModel
            Successful Response

        Examples
        --------
        from elevenlabs import ElevenLabs
        from elevenlabs.environment import ElevenLabsEnvironment

        client = ElevenLabs(
            environment=ElevenLabsEnvironment.PRODUCTION,
        )
        client.agents.scoped.tests.invocations.get(
            test_invocation_id="test_invocation_id",
        )
        """

        Validator(str).validate(test_invocation_id, "test_invocation_id")

        resolved_config = self._get_resolved_config(self._get_config, request_options)

        serialized_request = (
            Serializer(
                f"{self._resolve_base_url(resolved_config) or ElevenLabsEnvironment.DEFAULT.url}/v1/convai/scoped/test-invocations/{{test_invocation_id}}",
                [],
                resolved_config,
            )
            .add_header("xi-api-key", self._global_headers.get("xi-api-key"))
            .add_path("test_invocation_id", test_invocation_id)
            .serialize()
            .set_method("GET")
        )

        response, status, _ = self.send_request(serialized_request)
        return _typing_cast(
            PermittedGetTestSuiteInvocationResponseModel,
            (
                None
                if response in (b"", "")
                else (
                    PermittedGetTestSuiteInvocationResponseModel.model_validate(
                        response
                    )
                    if should_validate_response(resolved_config)
                    else construct_lenient(
                        PermittedGetTestSuiteInvocationResponseModel, response
                    )
                )
            ),
        )


class RawInvocationsClient:
    """
    Raw-response client for InvocationsClient.

    Each method delegates to the matching :class:`InvocationsClient` method and wraps the result in
    an ``HttpResponse[T]`` so callers can read ``.data`` alongside ``.status_code`` and
    ``.headers``.
    """

    def __init__(self, client: InvocationsClient):
        self._client = client
        self._client_wrapper = client._client_wrapper

    def list(
        self,
        *,
        agent_id: Union[str, None] = SENTINEL,
        branch_id: Union[str, None] = SENTINEL,
        created_by_user_id: Union[str, None] = SENTINEL,
        test_id: Union[str, None] = SENTINEL,
        start_time: Union[int, None] = SENTINEL,
        end_time: Union[int, None] = SENTINEL,
        version_id: Union[str, None] = SENTINEL,
        page_size: Union[int, None] = SENTINEL,
        search: Union[str, None] = SENTINEL,
        cursor: Union[str, None] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[PermittedGetTestInvocationsPageResponseModel]:
        data = InvocationsClient.list(
            self._client,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "agent_id": agent_id,
                        "branch_id": branch_id,
                        "created_by_user_id": created_by_user_id,
                        "test_id": test_id,
                        "start_time": start_time,
                        "end_time": end_time,
                        "version_id": version_id,
                        "page_size": page_size,
                        "search": search,
                        "cursor": cursor,
                    }.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)

    def get(
        self,
        test_invocation_id: str,
        *,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[PermittedGetTestSuiteInvocationResponseModel]:
        data = InvocationsClient.get(
            self._client, test_invocation_id, request_options=request_options
        )
        return HttpResponse(data=data, response=self._client._last_response)


class AsyncInvocationsClient(InvocationsClient):
    """
    Async wrapper for InvocationsClient. Mirrors the sync client's endpoints (awaitable) and, for a
    resource with sub-resources, its lazy child accessors (returning the async child clients).
    """

    @property
    def with_raw_response(self) -> "AsyncRawInvocationsClient":  # type: ignore[override]
        """
        Returns an async raw-response client whose methods mirror this resource but return
        ``HttpResponse[T]`` (parsed body plus the raw status code and headers).
        """
        return AsyncRawInvocationsClient(self)

    def list(  # type: ignore[override]
        self,
        *,
        agent_id: Union[str, None] = SENTINEL,
        branch_id: Union[str, None] = SENTINEL,
        created_by_user_id: Union[str, None] = SENTINEL,
        test_id: Union[str, None] = SENTINEL,
        start_time: Union[int, None] = SENTINEL,
        end_time: Union[int, None] = SENTINEL,
        version_id: Union[str, None] = SENTINEL,
        page_size: Union[int, None] = SENTINEL,
        search: Union[str, None] = SENTINEL,
        cursor: Union[str, None] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> Awaitable[PermittedGetTestInvocationsPageResponseModel]:
        """
        Lists all test invocations with pagination support and optional search filtering, withholding fields the caller lacks permission to view.

        Parameters
        ----------
        agent_id : typing.Optional[str]
            Filter by agent ID

        branch_id : typing.Optional[str]
            Filter by branch ID

        created_by_user_id : typing.Optional[str]
            Filter by test run creator user ID

        test_id : typing.Optional[str]
            Filter by test ID

        start_time : typing.Optional[int]
            Inclusive lower bound on created_at, in unix seconds

        end_time : typing.Optional[int]
            Inclusive upper bound on created_at, in unix seconds

        version_id : typing.Optional[str]
            Filter by agent version

        page_size : typing.Optional[int]
            How many Tests to return at maximum. Can not exceed 100, defaults to 30.

        search : typing.Optional[str]
            Search query to filter tests and folders by name.

        cursor : typing.Optional[str]
            Used for fetching next page. Cursor is returned in the response.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PermittedGetTestInvocationsPageResponseModel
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
            await client.agents.scoped.tests.invocations.list(
                agent_id="agent_id",
                branch_id="branch_id",
                created_by_user_id="created_by_user_id",
                test_id="test_id",
                start_time=2,
                end_time=7,
                version_id="version_id",
                page_size=30,
                search="search",
                cursor="cursor",
            )


        asyncio.run(main())
        """
        return to_async(super().list)(
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "agent_id": agent_id,
                        "branch_id": branch_id,
                        "created_by_user_id": created_by_user_id,
                        "test_id": test_id,
                        "start_time": start_time,
                        "end_time": end_time,
                        "version_id": version_id,
                        "page_size": page_size,
                        "search": search,
                        "cursor": cursor,
                    }.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )

    def get(  # type: ignore[override]
        self,
        test_invocation_id: str,
        *,
        request_options: Optional[RequestOptions] = None,
    ) -> Awaitable[PermittedGetTestSuiteInvocationResponseModel]:
        """
        Gets a test invocation by ID, withholding fields the caller lacks permission to view.

        Parameters
        ----------
        test_invocation_id : str
            The id of a test invocation. This is returned when tests are run.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PermittedGetTestSuiteInvocationResponseModel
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
            await client.agents.scoped.tests.invocations.get(
                test_invocation_id="test_invocation_id",
            )


        asyncio.run(main())
        """
        return to_async(super().get)(
            test_invocation_id, request_options=request_options
        )


class AsyncRawInvocationsClient:
    """
    Async raw-response client for AsyncInvocationsClient.
    """

    def __init__(self, client: AsyncInvocationsClient):
        self._client = client
        self._client_wrapper = client._client_wrapper

    async def list(
        self,
        *,
        agent_id: Union[str, None] = SENTINEL,
        branch_id: Union[str, None] = SENTINEL,
        created_by_user_id: Union[str, None] = SENTINEL,
        test_id: Union[str, None] = SENTINEL,
        start_time: Union[int, None] = SENTINEL,
        end_time: Union[int, None] = SENTINEL,
        version_id: Union[str, None] = SENTINEL,
        page_size: Union[int, None] = SENTINEL,
        search: Union[str, None] = SENTINEL,
        cursor: Union[str, None] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[PermittedGetTestInvocationsPageResponseModel]:
        data = await AsyncInvocationsClient.list(
            self._client,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "agent_id": agent_id,
                        "branch_id": branch_id,
                        "created_by_user_id": created_by_user_id,
                        "test_id": test_id,
                        "start_time": start_time,
                        "end_time": end_time,
                        "version_id": version_id,
                        "page_size": page_size,
                        "search": search,
                        "cursor": cursor,
                    }.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)

    async def get(
        self,
        test_invocation_id: str,
        *,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[PermittedGetTestSuiteInvocationResponseModel]:
        data = await AsyncInvocationsClient.get(
            self._client, test_invocation_id, request_options=request_options
        )
        return HttpResponse(data=data, response=self._client._last_response)
