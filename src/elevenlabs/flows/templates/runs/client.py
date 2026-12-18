from typing import Any, Optional, cast as _typing_cast, Dict, Union
from ....services.utils.validator import Validator
from ....services.utils.base_service import BaseService
from ....types.utils.sentinel import SENTINEL
from ....types.utils.cast_models import cast_models
from ....types.utils.base_model import construct_lenient
from ....types.utils.base_model import build_request_model
from ....types import (
    HttpValidationError,
    TemplateRunCreateRequest,
    TemplateRunInput,
    TemplateRunListResponse,
    TemplateRunResponse,
    WebhookTarget,
)
from ....net.transport.serializer import Serializer
from ....net.transport.http_response import HttpResponse
from ....net.sdk_config import should_validate_response
from ....net.sdk_config import SdkConfig
from ....net.environment.environment import ElevenLabsEnvironment
from ....core.request_options import RequestOptions
from ....services.async_.utils.to_async import to_async
from typing import Awaitable


class RunsClient(BaseService):
    """
    Fern-style resource client for RunsClient.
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
    def with_raw_response(self) -> "RawRunsClient":
        """
        Returns a raw-response client whose methods mirror this resource but return
        ``HttpResponse[T]`` (parsed body plus the raw status code and headers) instead of
        the bare deserialized body.
        """
        return RawRunsClient(self)

    @cast_models
    def list(
        self,
        template_id: str,
        *,
        cursor: Union[str, None] = SENTINEL,
        page_size: Union[int, None] = SENTINEL,
        version_id: Union[str, None] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> TemplateRunListResponse:
        """
        List this template's runs created through this API, newest first.

        Parameters
        ----------
        template_id : str
            The ID of the template, as shown in the ElevenLabs app or by `GET /v1/flows/templates`.

        cursor : typing.Optional[str]
            Pagination cursor: the `next_cursor` value of the previous page's response. Omit it for the first page.

        page_size : typing.Optional[int]
            How many runs to return per page.

        version_id : typing.Optional[str]
            Only return runs of this template version id.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        TemplateRunListResponse
            Successful Response

        Examples
        --------
        from elevenlabs import ElevenLabs
        from elevenlabs.environment import ElevenLabsEnvironment

        client = ElevenLabs(
            environment=ElevenLabsEnvironment.PRODUCTION,
        )
        client.flows.templates.runs.list(
            template_id="template_id",
            cursor="cursor",
            page_size=30,
            version_id="version_id",
        )
        """

        Validator(str).validate(template_id, "template_id")
        Validator(str).is_optional().is_nullable().validate(cursor, "cursor")
        Validator(int).is_optional().is_nullable().validate(page_size, "page_size")
        Validator(str).is_optional().is_nullable().validate(version_id, "version_id")

        resolved_config = self._get_resolved_config(self._list_config, request_options)

        serialized_request = (
            Serializer(
                f"{self._resolve_base_url(resolved_config) or ElevenLabsEnvironment.DEFAULT.url}/v1/flows/templates/{{template_id}}/runs",
                [],
                resolved_config,
            )
            .add_header("xi-api-key", self._global_headers.get("xi-api-key"))
            .add_path("template_id", template_id)
            .add_query("cursor", cursor)
            .add_query("page_size", page_size)
            .add_query("version_id", version_id)
            .serialize()
            .set_method("GET")
        )

        response, status, _ = self.send_request(serialized_request)
        return _typing_cast(
            TemplateRunListResponse,
            (
                None
                if response in (b"", "")
                else (
                    TemplateRunListResponse.model_validate(response)
                    if should_validate_response(resolved_config)
                    else construct_lenient(TemplateRunListResponse, response)
                )
            ),
        )

    @cast_models
    def create(
        self,
        template_id: str,
        *,
        inputs: Dict[str, TemplateRunInput],
        version_id: Union[str, None] = SENTINEL,
        webhook: Optional[WebhookTarget] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> TemplateRunResponse:
        """
        Start a run of a flows template. Pass `version_id` to pin a snapshot, or omit it / pass `latest` to run the latest published version. Set input values under `inputs`, keyed by input port id. The response is the run in its initial state, with every output already listed under its port id in `outputs`. Include `webhook` to receive a `flows_template_run` event carrying the finished run once its `status` is `completed` or `failed`; this is the recommended way to wait. Without one, fetch `GET /v1/flows/templates/{template_id}/runs/{run_id}` at a modest interval until the `status` is terminal.

        Parameters
        ----------
        template_id : str
            The ID of the template, as shown in the ElevenLabs app or by `GET /v1/flows/templates`.

        inputs : typing.Dict[str, TemplateRunInput]
            Input values keyed by input port id. Every input port of the version being run must be given; a missing or unknown id is rejected. Pass `{}` for a template with no inputs.

        version_id : typing.Optional[str]
            The template snapshot to run. Pass a specific version id to pin that snapshot, or `latest` (the default when omitted) to run the template's most recently published version. Only published versions can be pinned, except by the template's owner, who may also pin an unpublished saved snapshot to try it out before publishing. The live draft is never run through this API.

        webhook : typing.Optional[WebhookTarget]
            Include to send the run's result to the workspace's configured flows webhooks once the run's `status` reaches `completed` or `failed`. One event for the whole run: the `flows_template_run` event's `data` matches the terminal response of `GET /v1/flows/templates/{template_id}/runs/{run_id}`.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        TemplateRunResponse
            Successful Response

        Examples
        --------
        from elevenlabs import ElevenLabs
        from elevenlabs.environment import ElevenLabsEnvironment

        client = ElevenLabs(
            environment=ElevenLabsEnvironment.PRODUCTION,
        )
        client.flows.templates.runs.create(
            template_id="template_id",
            inputs={
                "prompt": "a corgi on a surfboard",
                "reference": {
                    "asset_id": "5xM2KqOnZyce22SPZ9d4",
                    "type": "asset"
                }
            },
            version_id="latest",
            webhook={
                "type": "all"
            },
        )
        """

        Validator(str).validate(template_id, "template_id")

        resolved_config = self._get_resolved_config(
            self._create_config, request_options
        )

        request_body = build_request_model(
            TemplateRunCreateRequest,
            inputs=inputs,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {"version_id": version_id, "webhook": webhook}.items()
                    if v is not SENTINEL
                }
            ),
        )
        Validator(TemplateRunCreateRequest).validate(request_body, "request_body")
        serialized_request = (
            Serializer(
                f"{self._resolve_base_url(resolved_config) or ElevenLabsEnvironment.DEFAULT.url}/v1/flows/templates/{{template_id}}/runs",
                [],
                resolved_config,
            )
            .add_header("xi-api-key", self._global_headers.get("xi-api-key"))
            .add_path("template_id", template_id)
            .serialize()
            .set_method("POST")
            .set_body(request_body)
        )

        response, status, _ = self.send_request(serialized_request)
        return _typing_cast(
            TemplateRunResponse,
            (
                None
                if response in (b"", "")
                else (
                    TemplateRunResponse.model_validate(response)
                    if should_validate_response(resolved_config)
                    else construct_lenient(TemplateRunResponse, response)
                )
            ),
        )

    @cast_models
    def get(
        self,
        template_id: str,
        run_id: str,
        *,
        request_options: Optional[RequestOptions] = None,
    ) -> TemplateRunResponse:
        """
        Retrieve a template run: its `status`, rolled up from its outputs, and each output's own status and download URL once completed.

        Parameters
        ----------
        template_id : str
            The ID of the template, as shown in the ElevenLabs app or by `GET /v1/flows/templates`.

        run_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        TemplateRunResponse
            Successful Response

        Examples
        --------
        from elevenlabs import ElevenLabs
        from elevenlabs.environment import ElevenLabsEnvironment

        client = ElevenLabs(
            environment=ElevenLabsEnvironment.PRODUCTION,
        )
        client.flows.templates.runs.get(
            template_id="template_id",
            run_id="run_id",
        )
        """

        Validator(str).validate(template_id, "template_id")
        Validator(str).validate(run_id, "run_id")

        resolved_config = self._get_resolved_config(self._get_config, request_options)

        serialized_request = (
            Serializer(
                f"{self._resolve_base_url(resolved_config) or ElevenLabsEnvironment.DEFAULT.url}/v1/flows/templates/{{template_id}}/runs/{{run_id}}",
                [],
                resolved_config,
            )
            .add_header("xi-api-key", self._global_headers.get("xi-api-key"))
            .add_path("template_id", template_id)
            .add_path("run_id", run_id)
            .serialize()
            .set_method("GET")
        )

        response, status, _ = self.send_request(serialized_request)
        return _typing_cast(
            TemplateRunResponse,
            (
                None
                if response in (b"", "")
                else (
                    TemplateRunResponse.model_validate(response)
                    if should_validate_response(resolved_config)
                    else construct_lenient(TemplateRunResponse, response)
                )
            ),
        )


class RawRunsClient:
    """
    Raw-response client for RunsClient.

    Each method delegates to the matching :class:`RunsClient` method and wraps the result in
    an ``HttpResponse[T]`` so callers can read ``.data`` alongside ``.status_code`` and
    ``.headers``.
    """

    def __init__(self, client: RunsClient):
        self._client = client
        self._client_wrapper = client._client_wrapper

    def list(
        self,
        template_id: str,
        *,
        cursor: Union[str, None] = SENTINEL,
        page_size: Union[int, None] = SENTINEL,
        version_id: Union[str, None] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[TemplateRunListResponse]:
        data = RunsClient.list(
            self._client,
            template_id,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "cursor": cursor,
                        "page_size": page_size,
                        "version_id": version_id,
                    }.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)

    def create(
        self,
        template_id: str,
        *,
        inputs: Dict[str, TemplateRunInput],
        version_id: Union[str, None] = SENTINEL,
        webhook: Optional[WebhookTarget] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[TemplateRunResponse]:
        data = RunsClient.create(
            self._client,
            template_id,
            inputs=inputs,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {"version_id": version_id, "webhook": webhook}.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)

    def get(
        self,
        template_id: str,
        run_id: str,
        *,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[TemplateRunResponse]:
        data = RunsClient.get(
            self._client, template_id, run_id, request_options=request_options
        )
        return HttpResponse(data=data, response=self._client._last_response)


class AsyncRunsClient(RunsClient):
    """
    Async wrapper for RunsClient. Mirrors the sync client's endpoints (awaitable) and, for a
    resource with sub-resources, its lazy child accessors (returning the async child clients).
    """

    @property
    def with_raw_response(self) -> "AsyncRawRunsClient":  # type: ignore[override]
        """
        Returns an async raw-response client whose methods mirror this resource but return
        ``HttpResponse[T]`` (parsed body plus the raw status code and headers).
        """
        return AsyncRawRunsClient(self)

    def list(  # type: ignore[override]
        self,
        template_id: str,
        *,
        cursor: Union[str, None] = SENTINEL,
        page_size: Union[int, None] = SENTINEL,
        version_id: Union[str, None] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> Awaitable[TemplateRunListResponse]:
        """
        List this template's runs created through this API, newest first.

        Parameters
        ----------
        template_id : str
            The ID of the template, as shown in the ElevenLabs app or by `GET /v1/flows/templates`.

        cursor : typing.Optional[str]
            Pagination cursor: the `next_cursor` value of the previous page's response. Omit it for the first page.

        page_size : typing.Optional[int]
            How many runs to return per page.

        version_id : typing.Optional[str]
            Only return runs of this template version id.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        TemplateRunListResponse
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
            await client.flows.templates.runs.list(
                template_id="template_id",
                cursor="cursor",
                page_size=30,
                version_id="version_id",
            )


        asyncio.run(main())
        """
        return to_async(super().list)(
            template_id,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "cursor": cursor,
                        "page_size": page_size,
                        "version_id": version_id,
                    }.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )

    def create(  # type: ignore[override]
        self,
        template_id: str,
        *,
        inputs: Dict[str, TemplateRunInput],
        version_id: Union[str, None] = SENTINEL,
        webhook: Optional[WebhookTarget] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> Awaitable[TemplateRunResponse]:
        """
        Start a run of a flows template. Pass `version_id` to pin a snapshot, or omit it / pass `latest` to run the latest published version. Set input values under `inputs`, keyed by input port id. The response is the run in its initial state, with every output already listed under its port id in `outputs`. Include `webhook` to receive a `flows_template_run` event carrying the finished run once its `status` is `completed` or `failed`; this is the recommended way to wait. Without one, fetch `GET /v1/flows/templates/{template_id}/runs/{run_id}` at a modest interval until the `status` is terminal.

        Parameters
        ----------
        template_id : str
            The ID of the template, as shown in the ElevenLabs app or by `GET /v1/flows/templates`.

        inputs : typing.Dict[str, TemplateRunInput]
            Input values keyed by input port id. Every input port of the version being run must be given; a missing or unknown id is rejected. Pass `{}` for a template with no inputs.

        version_id : typing.Optional[str]
            The template snapshot to run. Pass a specific version id to pin that snapshot, or `latest` (the default when omitted) to run the template's most recently published version. Only published versions can be pinned, except by the template's owner, who may also pin an unpublished saved snapshot to try it out before publishing. The live draft is never run through this API.

        webhook : typing.Optional[WebhookTarget]
            Include to send the run's result to the workspace's configured flows webhooks once the run's `status` reaches `completed` or `failed`. One event for the whole run: the `flows_template_run` event's `data` matches the terminal response of `GET /v1/flows/templates/{template_id}/runs/{run_id}`.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        TemplateRunResponse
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
            await client.flows.templates.runs.create(
                template_id="template_id",
                inputs={
                    "prompt": "a corgi on a surfboard",
                    "reference": {
                        "asset_id": "5xM2KqOnZyce22SPZ9d4",
                        "type": "asset"
                    }
                },
                version_id="latest",
                webhook={
                    "type": "all"
                },
            )


        asyncio.run(main())
        """
        return to_async(super().create)(
            template_id,
            inputs=inputs,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {"version_id": version_id, "webhook": webhook}.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )

    def get(  # type: ignore[override]
        self,
        template_id: str,
        run_id: str,
        *,
        request_options: Optional[RequestOptions] = None,
    ) -> Awaitable[TemplateRunResponse]:
        """
        Retrieve a template run: its `status`, rolled up from its outputs, and each output's own status and download URL once completed.

        Parameters
        ----------
        template_id : str
            The ID of the template, as shown in the ElevenLabs app or by `GET /v1/flows/templates`.

        run_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        TemplateRunResponse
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
            await client.flows.templates.runs.get(
                template_id="template_id",
                run_id="run_id",
            )


        asyncio.run(main())
        """
        return to_async(super().get)(
            template_id, run_id, request_options=request_options
        )


class AsyncRawRunsClient:
    """
    Async raw-response client for AsyncRunsClient.
    """

    def __init__(self, client: AsyncRunsClient):
        self._client = client
        self._client_wrapper = client._client_wrapper

    async def list(
        self,
        template_id: str,
        *,
        cursor: Union[str, None] = SENTINEL,
        page_size: Union[int, None] = SENTINEL,
        version_id: Union[str, None] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[TemplateRunListResponse]:
        data = await AsyncRunsClient.list(
            self._client,
            template_id,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "cursor": cursor,
                        "page_size": page_size,
                        "version_id": version_id,
                    }.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)

    async def create(
        self,
        template_id: str,
        *,
        inputs: Dict[str, TemplateRunInput],
        version_id: Union[str, None] = SENTINEL,
        webhook: Optional[WebhookTarget] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[TemplateRunResponse]:
        data = await AsyncRunsClient.create(
            self._client,
            template_id,
            inputs=inputs,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {"version_id": version_id, "webhook": webhook}.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)

    async def get(
        self,
        template_id: str,
        run_id: str,
        *,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[TemplateRunResponse]:
        data = await AsyncRunsClient.get(
            self._client, template_id, run_id, request_options=request_options
        )
        return HttpResponse(data=data, response=self._client._last_response)
