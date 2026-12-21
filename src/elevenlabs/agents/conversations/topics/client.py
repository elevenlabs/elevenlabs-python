from typing import Any, Optional, cast as _typing_cast, Union
from ....services.utils.validator import Validator
from ....services.utils.base_service import BaseService
from ....types.utils.sentinel import SENTINEL
from ....types.utils.cast_models import cast_models
from ....types.utils.base_model import construct_lenient
from ....types import (
    GetAgentTopicsResponseModel,
    HttpValidationError,
    SortDirection,
    TopicSortBy,
)
from ....net.transport.serializer import Serializer
from ....net.transport.http_response import HttpResponse
from ....net.sdk_config import should_validate_response
from ....net.sdk_config import SdkConfig
from ....net.environment.environment import ElevenLabsEnvironment
from ....core.request_options import RequestOptions
from ....services.async_.utils.to_async import to_async
from typing import Awaitable


class TopicsClient(BaseService):
    """
    Fern-style resource client for TopicsClient.
    Exposes this resource's endpoints and, when the resource has sub-resources, lazy
    accessors to its child clients (`client.<parent>.<child>.method(...)`).
    Inherits authentication, base-url and request handling from BaseService.
    """

    def __init__(self, *args, **kwargs):
        """Initialize the resource client, its child clients and method-level configs."""
        super().__init__(*args, **kwargs)
        self._raw_client = self.with_raw_response
        self._get_config: SdkConfig = {}

    def set_get_config(self, config: SdkConfig):
        """
        Sets method-level configuration for get.

        :param SdkConfig config: Configuration dictionary to override service-level defaults.
        :return: The service instance for method chaining.
        """
        self._get_config = config
        return self

    @property
    def with_raw_response(self) -> "RawTopicsClient":
        """
        Returns a raw-response client whose methods mirror this resource but return
        ``HttpResponse[T]`` (parsed body plus the raw status code and headers) instead of
        the bare deserialized body.
        """
        return RawTopicsClient(self)

    @cast_models
    def get(
        self,
        agent_id: str,
        *,
        page_size: Union[int, None] = SENTINEL,
        sort_by: Union[TopicSortBy, None] = SENTINEL,
        sort_direction: Union[SortDirection, None] = SENTINEL,
        from_unix_secs: Union[int, None] = SENTINEL,
        to_unix_secs: Union[int, None] = SENTINEL,
        include_evaluation_criteria: Union[bool, None] = SENTINEL,
        cursor: Union[str, None] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> GetAgentTopicsResponseModel:
        """
        Returns the latest topic discovery run results for a given agent.

        Parameters
        ----------
        agent_id : str
            ID of the agent

        page_size : typing.Optional[int]
            Number of top-level topic groups to return.

        sort_by : typing.Optional[TopicSortBy]
            Column to rank topics by. Use conversations for volume, sentiment with sort_direction=asc for the most negative topics, and frustration with sort_direction=desc for the most frustrated ones. Topics with no score are always ranked last.

        sort_direction : typing.Optional[SortDirection]
            Direction to sort topics.

        from_unix_secs : typing.Optional[int]
            Start of the window to view topics for. When set with to_unix_secs, the completed daily topic-discovery runs in the range are aggregated together, so the window scopes the metrics as well as the topic set. Floored to the start of its UTC day because runs cover whole UTC days; aggregated_run_count reports how many runs were summed. Omit both bounds to get the single latest run.

        to_unix_secs : typing.Optional[int]
            End of the window to view topics for.

        include_evaluation_criteria : typing.Optional[bool]
            Include the per-criteria evaluation breakdown on each topic's metrics. Pass false to drop it: it dominates the payload and the weighted success_rate is returned either way.

        cursor : typing.Optional[str]
            Used for fetching next page. Cursor is returned in the response.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetAgentTopicsResponseModel
            Successful Response

        Examples
        --------
        from elevenlabs import ElevenLabs
        from elevenlabs.environment import ElevenLabsEnvironment
        from elevenlabs.types import TopicSortBy, SortDirection

        client = ElevenLabs(
            environment=ElevenLabsEnvironment.PRODUCTION,
        )
        client.agents.conversations.topics.get(
            agent_id="agent_id",
            page_size=87,
            sort_by="conversations",
            sort_direction="asc",
            from_unix_secs=3,
            to_unix_secs=3,
            include_evaluation_criteria=True,
            cursor="cursor",
        )
        """

        Validator(str).validate(agent_id, "agent_id")
        Validator(int).is_optional().is_nullable().validate(page_size, "page_size")
        Validator(TopicSortBy).is_optional().is_nullable().validate(sort_by, "sort_by")
        Validator(SortDirection).is_optional().is_nullable().validate(
            sort_direction, "sort_direction"
        )
        Validator(int).is_optional().is_nullable().validate(
            from_unix_secs, "from_unix_secs"
        )
        Validator(int).is_optional().is_nullable().validate(
            to_unix_secs, "to_unix_secs"
        )
        Validator(bool).is_optional().is_nullable().validate(
            include_evaluation_criteria, "include_evaluation_criteria"
        )
        Validator(str).is_optional().is_nullable().validate(cursor, "cursor")

        resolved_config = self._get_resolved_config(self._get_config, request_options)

        serialized_request = (
            Serializer(
                f"{self._resolve_base_url(resolved_config) or ElevenLabsEnvironment.DEFAULT.url}/v1/convai/agents/{{agent_id}}/topics",
                [],
                resolved_config,
            )
            .add_header("xi-api-key", self._global_headers.get("xi-api-key"))
            .add_path("agent_id", agent_id)
            .add_query("page_size", page_size)
            .add_query("sort_by", sort_by)
            .add_query("sort_direction", sort_direction)
            .add_query("from_unix_secs", from_unix_secs)
            .add_query("to_unix_secs", to_unix_secs)
            .add_query("include_evaluation_criteria", include_evaluation_criteria)
            .add_query("cursor", cursor)
            .serialize()
            .set_method("GET")
        )

        response, status, _ = self.send_request(serialized_request)
        return _typing_cast(
            GetAgentTopicsResponseModel,
            (
                None
                if response in (b"", "")
                else (
                    GetAgentTopicsResponseModel.model_validate(response)
                    if should_validate_response(resolved_config)
                    else construct_lenient(GetAgentTopicsResponseModel, response)
                )
            ),
        )


class RawTopicsClient:
    """
    Raw-response client for TopicsClient.

    Each method delegates to the matching :class:`TopicsClient` method and wraps the result in
    an ``HttpResponse[T]`` so callers can read ``.data`` alongside ``.status_code`` and
    ``.headers``.
    """

    def __init__(self, client: TopicsClient):
        self._client = client
        self._client_wrapper = client._client_wrapper

    def get(
        self,
        agent_id: str,
        *,
        page_size: Union[int, None] = SENTINEL,
        sort_by: Union[TopicSortBy, None] = SENTINEL,
        sort_direction: Union[SortDirection, None] = SENTINEL,
        from_unix_secs: Union[int, None] = SENTINEL,
        to_unix_secs: Union[int, None] = SENTINEL,
        include_evaluation_criteria: Union[bool, None] = SENTINEL,
        cursor: Union[str, None] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[GetAgentTopicsResponseModel]:
        data = TopicsClient.get(
            self._client,
            agent_id,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "page_size": page_size,
                        "sort_by": sort_by,
                        "sort_direction": sort_direction,
                        "from_unix_secs": from_unix_secs,
                        "to_unix_secs": to_unix_secs,
                        "include_evaluation_criteria": include_evaluation_criteria,
                        "cursor": cursor,
                    }.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)


class AsyncTopicsClient(TopicsClient):
    """
    Async wrapper for TopicsClient. Mirrors the sync client's endpoints (awaitable) and, for a
    resource with sub-resources, its lazy child accessors (returning the async child clients).
    """

    @property
    def with_raw_response(self) -> "AsyncRawTopicsClient":  # type: ignore[override]
        """
        Returns an async raw-response client whose methods mirror this resource but return
        ``HttpResponse[T]`` (parsed body plus the raw status code and headers).
        """
        return AsyncRawTopicsClient(self)

    def get(  # type: ignore[override]
        self,
        agent_id: str,
        *,
        page_size: Union[int, None] = SENTINEL,
        sort_by: Union[TopicSortBy, None] = SENTINEL,
        sort_direction: Union[SortDirection, None] = SENTINEL,
        from_unix_secs: Union[int, None] = SENTINEL,
        to_unix_secs: Union[int, None] = SENTINEL,
        include_evaluation_criteria: Union[bool, None] = SENTINEL,
        cursor: Union[str, None] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> Awaitable[GetAgentTopicsResponseModel]:
        """
        Returns the latest topic discovery run results for a given agent.

        Parameters
        ----------
        agent_id : str
            ID of the agent

        page_size : typing.Optional[int]
            Number of top-level topic groups to return.

        sort_by : typing.Optional[TopicSortBy]
            Column to rank topics by. Use conversations for volume, sentiment with sort_direction=asc for the most negative topics, and frustration with sort_direction=desc for the most frustrated ones. Topics with no score are always ranked last.

        sort_direction : typing.Optional[SortDirection]
            Direction to sort topics.

        from_unix_secs : typing.Optional[int]
            Start of the window to view topics for. When set with to_unix_secs, the completed daily topic-discovery runs in the range are aggregated together, so the window scopes the metrics as well as the topic set. Floored to the start of its UTC day because runs cover whole UTC days; aggregated_run_count reports how many runs were summed. Omit both bounds to get the single latest run.

        to_unix_secs : typing.Optional[int]
            End of the window to view topics for.

        include_evaluation_criteria : typing.Optional[bool]
            Include the per-criteria evaluation breakdown on each topic's metrics. Pass false to drop it: it dominates the payload and the weighted success_rate is returned either way.

        cursor : typing.Optional[str]
            Used for fetching next page. Cursor is returned in the response.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetAgentTopicsResponseModel
            Successful Response

        Examples
        --------
        import asyncio

        from elevenlabs import AsyncElevenLabs
        from elevenlabs.environment import ElevenLabsEnvironment
        from elevenlabs.types import TopicSortBy, SortDirection

        client = AsyncElevenLabs(
            environment=ElevenLabsEnvironment.PRODUCTION,
        )


        async def main() -> None:
            await client.agents.conversations.topics.get(
                agent_id="agent_id",
                page_size=87,
                sort_by="conversations",
                sort_direction="asc",
                from_unix_secs=3,
                to_unix_secs=3,
                include_evaluation_criteria=True,
                cursor="cursor",
            )


        asyncio.run(main())
        """
        return to_async(super().get)(
            agent_id,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "page_size": page_size,
                        "sort_by": sort_by,
                        "sort_direction": sort_direction,
                        "from_unix_secs": from_unix_secs,
                        "to_unix_secs": to_unix_secs,
                        "include_evaluation_criteria": include_evaluation_criteria,
                        "cursor": cursor,
                    }.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )


class AsyncRawTopicsClient:
    """
    Async raw-response client for AsyncTopicsClient.
    """

    def __init__(self, client: AsyncTopicsClient):
        self._client = client
        self._client_wrapper = client._client_wrapper

    async def get(
        self,
        agent_id: str,
        *,
        page_size: Union[int, None] = SENTINEL,
        sort_by: Union[TopicSortBy, None] = SENTINEL,
        sort_direction: Union[SortDirection, None] = SENTINEL,
        from_unix_secs: Union[int, None] = SENTINEL,
        to_unix_secs: Union[int, None] = SENTINEL,
        include_evaluation_criteria: Union[bool, None] = SENTINEL,
        cursor: Union[str, None] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[GetAgentTopicsResponseModel]:
        data = await AsyncTopicsClient.get(
            self._client,
            agent_id,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "page_size": page_size,
                        "sort_by": sort_by,
                        "sort_direction": sort_direction,
                        "from_unix_secs": from_unix_secs,
                        "to_unix_secs": to_unix_secs,
                        "include_evaluation_criteria": include_evaluation_criteria,
                        "cursor": cursor,
                    }.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)
