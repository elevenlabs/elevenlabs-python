from typing import Any, Optional, cast as _typing_cast, Union
from ...services.utils.validator import Validator
from ...services.utils.base_service import BaseService
from ...types.utils.sentinel import SENTINEL
from ...types.utils.cast_models import cast_models
from ...types.utils.base_model import construct_lenient
from ...types import HttpValidationError, TemplateListResponse, TemplateSummary
from ...net.transport.serializer import Serializer
from ...net.transport.http_response import HttpResponse
from ...net.sdk_config import should_validate_response
from ...net.sdk_config import SdkConfig
from ...net.environment.environment import ElevenLabsEnvironment
from ...core.request_options import RequestOptions
from ...services.async_.utils.to_async import to_async
from typing import Awaitable
from typing import Union
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from .runs.client import (
        RunsClient as _RunsClient,
        AsyncRunsClient as _AsyncRunsClient,
    )


class TemplatesClient(BaseService):
    """
    Fern-style resource client for TemplatesClient.
    Exposes this resource's endpoints and, when the resource has sub-resources, lazy
    accessors to its child clients (`client.<parent>.<child>.method(...)`).
    Inherits authentication, base-url and request handling from BaseService.
    """

    def __init__(self, *args, **kwargs):
        """Initialize the resource client, its child clients and method-level configs."""
        super().__init__(*args, **kwargs)
        self._raw_client = self.with_raw_response
        self._runs: Any = None
        self._list_config: SdkConfig = {}
        self._get_config: SdkConfig = {}

    @property
    def runs(self) -> "_RunsClient":
        """Lazily construct and return the runs sub-resource client."""
        if self._runs is None:
            from .runs.client import RunsClient

            _child = RunsClient(base_url=self.base_url)
            _child._default_headers = self._default_headers.copy()
            _child._global_headers = self._global_headers
            _child._timeout = self._timeout
            _child._service_config = self._service_config
            _child._update_request_handler()
            self._runs = _child
        return self._runs

    def set_base_url(self, base_url: Union[ElevenLabsEnvironment, str]):
        """
        Sets the base URL for this resource client and every sub-resource client already built.

        A child is constructed with a COPY of this client's base URL and then cached, so the
        inherited setter -- which only rebinds the receiver -- left an already-materialised child
        routing to the old host. Switching environment after one call had built a child kept
        sending that child's requests to the previous server, silently and with no error.

        :param base_url: The base URL to be set, as a string or an ElevenLabsEnvironment enum member.
        :return: The resource client.
        """
        super().set_base_url(base_url)
        if self._runs is not None:
            self._runs.set_base_url(base_url)

        return self

    def set_config(self, config: SdkConfig):
        """
        Sets service-level configuration for this resource client and every sub-resource client
        already built.

        A child is constructed holding a reference to this client's config and is then cached,
        and both this setter and `set_retry` REBIND `_service_config` rather than mutating it --
        so an already-materialised child kept the config it was born with. The parent wins:
        last writer overwrites, the same rule `set_base_url` and `set_timeout` follow, which keeps
        a client and its children in exact agreement. Narrower scopes are untouched, because
        method-level config (`set_<method>_config`) and per-call `request_options` live in their
        own attributes and are never overwritten by this.

        :param SdkConfig config: Configuration dictionary to override SDK-level defaults.
        :return: The resource client.
        """
        super().set_config(config)
        if self._runs is not None:
            self._runs.set_config(config)

        return self

    def set_timeout(self, timeout: float):
        """
        Sets the timeout for this resource client and every sub-resource client already built.

        A child is constructed with a COPY of this client's timeout and its request handler is
        built from it, so the inherited setter -- which only rebinds the receiver and rebuilds the
        receiver's handler -- left an already-materialised child on the old timeout.

        :param float timeout: The timeout (in seconds) to be set.
        :return: The resource client.
        """
        super().set_timeout(timeout)
        if self._runs is not None:
            self._runs.set_timeout(timeout)

        return self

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
    def with_raw_response(self) -> "RawTemplatesClient":
        """
        Returns a raw-response client whose methods mirror this resource but return
        ``HttpResponse[T]`` (parsed body plus the raw status code and headers) instead of
        the bare deserialized body.
        """
        return RawTemplatesClient(self)

    @cast_models
    def list(
        self,
        *,
        cursor: Union[str, None] = SENTINEL,
        page_size: Union[int, None] = SENTINEL,
        versions_per_template: Union[int, None] = SENTINEL,
        search: Union[str, None] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> TemplateListResponse:
        """
        List the published flows templates in your workspace, together with each runnable version's inputs and outputs. Use the ids here as `template_id` / `version_id` on `POST /v1/flows/templates/{template_id}/runs`. Versions built on models that are not available to you through the API are left out, so `versions` is empty when none of a template's published versions is runnable through this API. Templates shared with you by link, or published to Explore from another workspace, are not listed but can still be fetched and run by `template_id`.

        Parameters
        ----------
        cursor : typing.Optional[str]
            Pagination cursor: the `next_cursor` value of the previous page's response. Omit it for the first page.

        page_size : typing.Optional[int]
            How many templates to return per page. Lower than the run list's ceiling because each row expands its versions' input and output schemas.

        versions_per_template : typing.Optional[int]
            How many of each template's published versions to return, newest first. `has_more_versions` tells you when a template has more.

        search : typing.Optional[str]
            Only return templates whose name or description contains this text.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        TemplateListResponse
            Successful Response

        Examples
        --------
        from elevenlabs import ElevenLabs
        from elevenlabs.environment import ElevenLabsEnvironment

        client = ElevenLabs(
            environment=ElevenLabsEnvironment.PRODUCTION,
        )
        client.flows.templates.list(
            cursor="cursor",
            page_size=10,
            versions_per_template=3,
            search="search",
        )
        """

        Validator(str).is_optional().is_nullable().validate(cursor, "cursor")
        Validator(int).is_optional().is_nullable().validate(page_size, "page_size")
        Validator(int).is_optional().is_nullable().validate(
            versions_per_template, "versions_per_template"
        )
        Validator(str).is_optional().is_nullable().validate(search, "search")

        resolved_config = self._get_resolved_config(self._list_config, request_options)

        serialized_request = (
            Serializer(
                f"{self._resolve_base_url(resolved_config) or ElevenLabsEnvironment.DEFAULT.url}/v1/flows/templates",
                [],
                resolved_config,
            )
            .add_header("xi-api-key", self._global_headers.get("xi-api-key"))
            .add_query("cursor", cursor)
            .add_query("page_size", page_size)
            .add_query("versions_per_template", versions_per_template)
            .add_query("search", search)
            .serialize()
            .set_method("GET")
        )

        response, status, _ = self.send_request(serialized_request)
        return _typing_cast(
            TemplateListResponse,
            (
                None
                if response in (b"", "")
                else (
                    TemplateListResponse.model_validate(response)
                    if should_validate_response(resolved_config)
                    else construct_lenient(TemplateListResponse, response)
                )
            ),
        )

    @cast_models
    def get(
        self,
        template_id: str,
        *,
        versions_per_template: Union[int, None] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> TemplateSummary:
        """
        Retrieve one flows template, together with each runnable version's inputs and outputs. `versions` is empty when no published version is runnable through this API. Works for any template you can open, including templates shared with you by link or published to Explore from another workspace, which `GET /v1/flows/templates` does not list.

        Parameters
        ----------
        template_id : str
            The ID of the template, as shown in the ElevenLabs app or by `GET /v1/flows/templates`.

        versions_per_template : typing.Optional[int]
            How many of each template's published versions to return, newest first. `has_more_versions` tells you when a template has more.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        TemplateSummary
            Successful Response

        Examples
        --------
        from elevenlabs import ElevenLabs
        from elevenlabs.environment import ElevenLabsEnvironment

        client = ElevenLabs(
            environment=ElevenLabsEnvironment.PRODUCTION,
        )
        client.flows.templates.get(
            template_id="template_id",
            versions_per_template=10,
        )
        """

        Validator(str).validate(template_id, "template_id")
        Validator(int).is_optional().is_nullable().validate(
            versions_per_template, "versions_per_template"
        )

        resolved_config = self._get_resolved_config(self._get_config, request_options)

        serialized_request = (
            Serializer(
                f"{self._resolve_base_url(resolved_config) or ElevenLabsEnvironment.DEFAULT.url}/v1/flows/templates/{{template_id}}",
                [],
                resolved_config,
            )
            .add_header("xi-api-key", self._global_headers.get("xi-api-key"))
            .add_path("template_id", template_id)
            .add_query("versions_per_template", versions_per_template)
            .serialize()
            .set_method("GET")
        )

        response, status, _ = self.send_request(serialized_request)
        return _typing_cast(
            TemplateSummary,
            (
                None
                if response in (b"", "")
                else (
                    TemplateSummary.model_validate(response)
                    if should_validate_response(resolved_config)
                    else construct_lenient(TemplateSummary, response)
                )
            ),
        )


class RawTemplatesClient:
    """
    Raw-response client for TemplatesClient.

    Each method delegates to the matching :class:`TemplatesClient` method and wraps the result in
    an ``HttpResponse[T]`` so callers can read ``.data`` alongside ``.status_code`` and
    ``.headers``.
    """

    def __init__(self, client: TemplatesClient):
        self._client = client
        self._client_wrapper = client._client_wrapper

    def list(
        self,
        *,
        cursor: Union[str, None] = SENTINEL,
        page_size: Union[int, None] = SENTINEL,
        versions_per_template: Union[int, None] = SENTINEL,
        search: Union[str, None] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[TemplateListResponse]:
        data = TemplatesClient.list(
            self._client,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "cursor": cursor,
                        "page_size": page_size,
                        "versions_per_template": versions_per_template,
                        "search": search,
                    }.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)

    def get(
        self,
        template_id: str,
        *,
        versions_per_template: Union[int, None] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[TemplateSummary]:
        data = TemplatesClient.get(
            self._client,
            template_id,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {"versions_per_template": versions_per_template}.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)


class AsyncTemplatesClient(TemplatesClient):
    """
    Async wrapper for TemplatesClient. Mirrors the sync client's endpoints (awaitable) and, for a
    resource with sub-resources, its lazy child accessors (returning the async child clients).
    """

    @property
    def runs(self) -> "_AsyncRunsClient":
        """Lazily construct and return the async runs sub-resource client."""
        if self._runs is None:
            from .runs.client import AsyncRunsClient

            _child = AsyncRunsClient(base_url=self.base_url)
            _child._default_headers = self._default_headers.copy()
            _child._global_headers = self._global_headers
            _child._timeout = self._timeout
            _child._service_config = self._service_config
            _child._update_request_handler()
            self._runs = _child
        return self._runs

    @property
    def with_raw_response(self) -> "AsyncRawTemplatesClient":  # type: ignore[override]
        """
        Returns an async raw-response client whose methods mirror this resource but return
        ``HttpResponse[T]`` (parsed body plus the raw status code and headers).
        """
        return AsyncRawTemplatesClient(self)

    def list(  # type: ignore[override]
        self,
        *,
        cursor: Union[str, None] = SENTINEL,
        page_size: Union[int, None] = SENTINEL,
        versions_per_template: Union[int, None] = SENTINEL,
        search: Union[str, None] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> Awaitable[TemplateListResponse]:
        """
        List the published flows templates in your workspace, together with each runnable version's inputs and outputs. Use the ids here as `template_id` / `version_id` on `POST /v1/flows/templates/{template_id}/runs`. Versions built on models that are not available to you through the API are left out, so `versions` is empty when none of a template's published versions is runnable through this API. Templates shared with you by link, or published to Explore from another workspace, are not listed but can still be fetched and run by `template_id`.

        Parameters
        ----------
        cursor : typing.Optional[str]
            Pagination cursor: the `next_cursor` value of the previous page's response. Omit it for the first page.

        page_size : typing.Optional[int]
            How many templates to return per page. Lower than the run list's ceiling because each row expands its versions' input and output schemas.

        versions_per_template : typing.Optional[int]
            How many of each template's published versions to return, newest first. `has_more_versions` tells you when a template has more.

        search : typing.Optional[str]
            Only return templates whose name or description contains this text.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        TemplateListResponse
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
            await client.flows.templates.list(
                cursor="cursor",
                page_size=10,
                versions_per_template=3,
                search="search",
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
                        "versions_per_template": versions_per_template,
                        "search": search,
                    }.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )

    def get(  # type: ignore[override]
        self,
        template_id: str,
        *,
        versions_per_template: Union[int, None] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> Awaitable[TemplateSummary]:
        """
        Retrieve one flows template, together with each runnable version's inputs and outputs. `versions` is empty when no published version is runnable through this API. Works for any template you can open, including templates shared with you by link or published to Explore from another workspace, which `GET /v1/flows/templates` does not list.

        Parameters
        ----------
        template_id : str
            The ID of the template, as shown in the ElevenLabs app or by `GET /v1/flows/templates`.

        versions_per_template : typing.Optional[int]
            How many of each template's published versions to return, newest first. `has_more_versions` tells you when a template has more.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        TemplateSummary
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
            await client.flows.templates.get(
                template_id="template_id",
                versions_per_template=10,
            )


        asyncio.run(main())
        """
        return to_async(super().get)(
            template_id,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {"versions_per_template": versions_per_template}.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )


class AsyncRawTemplatesClient:
    """
    Async raw-response client for AsyncTemplatesClient.
    """

    def __init__(self, client: AsyncTemplatesClient):
        self._client = client
        self._client_wrapper = client._client_wrapper

    async def list(
        self,
        *,
        cursor: Union[str, None] = SENTINEL,
        page_size: Union[int, None] = SENTINEL,
        versions_per_template: Union[int, None] = SENTINEL,
        search: Union[str, None] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[TemplateListResponse]:
        data = await AsyncTemplatesClient.list(
            self._client,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "cursor": cursor,
                        "page_size": page_size,
                        "versions_per_template": versions_per_template,
                        "search": search,
                    }.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)

    async def get(
        self,
        template_id: str,
        *,
        versions_per_template: Union[int, None] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[TemplateSummary]:
        data = await AsyncTemplatesClient.get(
            self._client,
            template_id,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {"versions_per_template": versions_per_template}.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)
