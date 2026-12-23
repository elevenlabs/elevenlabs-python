from typing import Any, Optional, cast as _typing_cast, List, Union
from ...services.utils.validator import Validator
from ...services.utils.base_service import BaseService
from ...types.utils.sentinel import SENTINEL
from ...types.utils.cast_models import cast_models
from ...types.utils.base_model import construct_lenient
from ...types.utils.base_model import build_request_model
from ...types import (
    AnalysisItemAttachmentDestination,
    AnalysisItemKind,
    AnalysisItemResponseModel,
    AnalysisItemSource,
    AnalysisItemsResponseModel,
    AnalysisItemVersionsResponseModel,
    CreateAnalysisItemsRequestBody,
    HttpValidationError,
    SortDirection,
    UpdateAnalysisItemAttachmentsRequestModel,
    UpdateAnalysisItemAttachmentsResponseModel,
    UpdateAnalysisItemsRequestBody,
)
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
    from .dependent_agents.client import (
        DependentAgentsClient as _DependentAgentsClient,
        AsyncDependentAgentsClient as _AsyncDependentAgentsClient,
    )


class AnalysisItemsClient(BaseService):
    """
    Fern-style resource client for AnalysisItemsClient.
    Exposes this resource's endpoints and, when the resource has sub-resources, lazy
    accessors to its child clients (`client.<parent>.<child>.method(...)`).
    Inherits authentication, base-url and request handling from BaseService.
    """

    def __init__(self, *args, **kwargs):
        """Initialize the resource client, its child clients and method-level configs."""
        super().__init__(*args, **kwargs)
        self._raw_client = self.with_raw_response
        self._dependent_agents: Any = None
        self._list_config: SdkConfig = {}
        self._create_config: SdkConfig = {}
        self._update_attachments_config: SdkConfig = {}
        self._get_config: SdkConfig = {}
        self._update_config: SdkConfig = {}
        self._delete_config: SdkConfig = {}
        self._list_versions_config: SdkConfig = {}
        self._copy_config: SdkConfig = {}

    @property
    def dependent_agents(self) -> "_DependentAgentsClient":
        """Lazily construct and return the dependent_agents sub-resource client."""
        if self._dependent_agents is None:
            from .dependent_agents.client import DependentAgentsClient

            _child = DependentAgentsClient(base_url=self.base_url)
            _child._default_headers = self._default_headers.copy()
            _child._global_headers = self._global_headers
            _child._timeout = self._timeout
            _child._service_config = self._service_config
            _child._update_request_handler()
            self._dependent_agents = _child
        return self._dependent_agents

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
        if self._dependent_agents is not None:
            self._dependent_agents.set_base_url(base_url)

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
        if self._dependent_agents is not None:
            self._dependent_agents.set_config(config)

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
        if self._dependent_agents is not None:
            self._dependent_agents.set_timeout(timeout)

        return self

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

    def set_update_attachments_config(self, config: SdkConfig):
        """
        Sets method-level configuration for update_attachments.

        :param SdkConfig config: Configuration dictionary to override service-level defaults.
        :return: The service instance for method chaining.
        """
        self._update_attachments_config = config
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

    def set_list_versions_config(self, config: SdkConfig):
        """
        Sets method-level configuration for list_versions.

        :param SdkConfig config: Configuration dictionary to override service-level defaults.
        :return: The service instance for method chaining.
        """
        self._list_versions_config = config
        return self

    def set_copy_config(self, config: SdkConfig):
        """
        Sets method-level configuration for copy.

        :param SdkConfig config: Configuration dictionary to override service-level defaults.
        :return: The service instance for method chaining.
        """
        self._copy_config = config
        return self

    @property
    def with_raw_response(self) -> "RawAnalysisItemsClient":
        """
        Returns a raw-response client whose methods mirror this resource but return
        ``HttpResponse[T]`` (parsed body plus the raw status code and headers) instead of
        the bare deserialized body.
        """
        return RawAnalysisItemsClient(self)

    @cast_models
    def list(
        self,
        *,
        search: Union[str, None] = SENTINEL,
        page_size: Union[int, None] = SENTINEL,
        kind: Union[AnalysisItemKind, None] = SENTINEL,
        analysis_item_ids: Union[List[str], None] = SENTINEL,
        created_by_user_id: Union[str, None] = SENTINEL,
        sort_direction: Union[SortDirection, None] = SENTINEL,
        cursor: Union[str, None] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> AnalysisItemsResponseModel:
        """
        List analysis items available in the workspace.

        Parameters
        ----------
        search : typing.Optional[str]
            If specified, only analysis items whose names start with this string are returned, ordered by relevance rather than sort_direction.

        page_size : typing.Optional[int]
            How many documents to return at maximum. Can not exceed 100, defaults to 30.

        kind : typing.Optional[AnalysisItemKind]
            If specified, only analysis items of this kind are returned.

        analysis_item_ids : typing.Optional[typing.Sequence[str]]
            If specified, only analysis items with these IDs are returned.

        created_by_user_id : typing.Optional[str]
            Filter by creator user ID. Use '@me' to refer to the authenticated user.

        sort_direction : typing.Optional[SortDirection]
            The direction to sort the results

        cursor : typing.Optional[str]
            Used for fetching next page. Cursor is returned in the response.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AnalysisItemsResponseModel
            Successful Response

        Examples
        --------
        from elevenlabs import ElevenLabs
        from elevenlabs.environment import ElevenLabsEnvironment
        from elevenlabs.types import AnalysisItemKind, SortDirection

        client = ElevenLabs(
            environment=ElevenLabsEnvironment.PRODUCTION,
        )
        client.agents.analysis_items.list(
            search="search",
            page_size=19,
            kind="evaluation",
            analysis_item_ids=[
                "analysis_item_ids"
            ],
            created_by_user_id="created_by_user_id",
            sort_direction="asc",
            cursor="cursor",
        )
        """

        Validator(str).is_optional().is_nullable().validate(search, "search")
        Validator(int).is_optional().is_nullable().validate(page_size, "page_size")
        Validator(AnalysisItemKind).is_optional().is_nullable().validate(kind, "kind")
        Validator(str).is_array().is_optional().is_nullable().validate(
            analysis_item_ids, "analysis_item_ids"
        )
        Validator(str).is_optional().is_nullable().validate(
            created_by_user_id, "created_by_user_id"
        )
        Validator(SortDirection).is_optional().is_nullable().validate(
            sort_direction, "sort_direction"
        )
        Validator(str).is_optional().is_nullable().validate(cursor, "cursor")

        resolved_config = self._get_resolved_config(self._list_config, request_options)

        serialized_request = (
            Serializer(
                f"{self._resolve_base_url(resolved_config) or ElevenLabsEnvironment.DEFAULT.url}/v1/convai/analysis-items",
                [],
                resolved_config,
            )
            .add_header("xi-api-key", self._global_headers.get("xi-api-key"))
            .add_query("search", search)
            .add_query("page_size", page_size)
            .add_query("kind", kind)
            .add_query("analysis_item_ids", analysis_item_ids)
            .add_query("created_by_user_id", created_by_user_id)
            .add_query("sort_direction", sort_direction)
            .add_query("cursor", cursor)
            .serialize()
            .set_method("GET")
        )

        response, status, _ = self.send_request(serialized_request)
        return _typing_cast(
            AnalysisItemsResponseModel,
            (
                None
                if response in (b"", "")
                else (
                    AnalysisItemsResponseModel.model_validate(response)
                    if should_validate_response(resolved_config)
                    else construct_lenient(AnalysisItemsResponseModel, response)
                )
            ),
        )

    @cast_models
    def create(
        self,
        *,
        request: CreateAnalysisItemsRequestBody,
        request_options: Optional[RequestOptions] = None,
    ) -> AnalysisItemResponseModel:
        """
        Create a new analysis item (evaluation criterion or data collection) in the workspace.

        Parameters
        ----------
        request : CreateAnalysisItemsRequestBody

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AnalysisItemResponseModel
            Successful Response

        Examples
        --------
        from elevenlabs import ElevenLabs
        from elevenlabs.environment import ElevenLabsEnvironment
        from elevenlabs.types import UserEvaluationAnalysisItem

        client = ElevenLabs(
            environment=ElevenLabsEnvironment.PRODUCTION,
        )
        client.agents.analysis_items.create(
            request=UserEvaluationAnalysisItem(
                name="name",
                conversation_goal_prompt="conversation_goal_prompt"
            ),
        )
        """

        resolved_config = self._get_resolved_config(
            self._create_config, request_options
        )

        request_body = request
        Validator(CreateAnalysisItemsRequestBody).validate(request_body, "request_body")
        serialized_request = (
            Serializer(
                f"{self._resolve_base_url(resolved_config) or ElevenLabsEnvironment.DEFAULT.url}/v1/convai/analysis-items",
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
            AnalysisItemResponseModel,
            (
                None
                if response in (b"", "")
                else (
                    AnalysisItemResponseModel.model_validate(response)
                    if should_validate_response(resolved_config)
                    else construct_lenient(AnalysisItemResponseModel, response)
                )
            ),
        )

    @cast_models
    def update_attachments(
        self,
        analysis_item_id: str,
        *,
        source: AnalysisItemSource,
        attach: Optional[List[AnalysisItemAttachmentDestination]] = SENTINEL,
        detach: Optional[List[AnalysisItemAttachmentDestination]] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> UpdateAnalysisItemAttachmentsResponseModel:
        """
        Attach or detach one analysis item on multiple agent branches.

        Parameters
        ----------
        analysis_item_id : str
            ID of the requested analysis item.

        source : AnalysisItemSource

        attach : typing.Optional[typing.Sequence[AnalysisItemAttachmentDestination]]

        detach : typing.Optional[typing.Sequence[AnalysisItemAttachmentDestination]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        UpdateAnalysisItemAttachmentsResponseModel
            Successful Response

        Examples
        --------
        from elevenlabs import ElevenLabs
        from elevenlabs.environment import ElevenLabsEnvironment

        client = ElevenLabs(
            environment=ElevenLabsEnvironment.PRODUCTION,
        )
        client.agents.analysis_items.update_attachments(
            analysis_item_id="analysis_item_id",
            source="user",
        )
        """

        Validator(str).validate(analysis_item_id, "analysis_item_id")

        resolved_config = self._get_resolved_config(
            self._update_attachments_config, request_options
        )

        request_body = build_request_model(
            UpdateAnalysisItemAttachmentsRequestModel,
            source=source,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {"attach": attach, "detach": detach}.items()
                    if v is not SENTINEL
                }
            ),
        )
        Validator(UpdateAnalysisItemAttachmentsRequestModel).validate(
            request_body, "request_body"
        )
        serialized_request = (
            Serializer(
                f"{self._resolve_base_url(resolved_config) or ElevenLabsEnvironment.DEFAULT.url}/v1/convai/analysis-items/{{analysis_item_id}}/attachments",
                [],
                resolved_config,
            )
            .add_header("xi-api-key", self._global_headers.get("xi-api-key"))
            .add_path("analysis_item_id", analysis_item_id)
            .serialize()
            .set_method("PATCH")
            .set_body(request_body)
        )

        response, status, _ = self.send_request(serialized_request)
        return _typing_cast(
            UpdateAnalysisItemAttachmentsResponseModel,
            (
                None
                if response in (b"", "")
                else (
                    UpdateAnalysisItemAttachmentsResponseModel.model_validate(response)
                    if should_validate_response(resolved_config)
                    else construct_lenient(
                        UpdateAnalysisItemAttachmentsResponseModel, response
                    )
                )
            ),
        )

    @cast_models
    def get(
        self, analysis_item_id: str, *, request_options: Optional[RequestOptions] = None
    ) -> AnalysisItemResponseModel:
        """
        Get an analysis item available in the workspace.

        Parameters
        ----------
        analysis_item_id : str
            ID of the requested analysis item.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AnalysisItemResponseModel
            Successful Response

        Examples
        --------
        from elevenlabs import ElevenLabs
        from elevenlabs.environment import ElevenLabsEnvironment

        client = ElevenLabs(
            environment=ElevenLabsEnvironment.PRODUCTION,
        )
        client.agents.analysis_items.get(
            analysis_item_id="analysis_item_id",
        )
        """

        Validator(str).validate(analysis_item_id, "analysis_item_id")

        resolved_config = self._get_resolved_config(self._get_config, request_options)

        serialized_request = (
            Serializer(
                f"{self._resolve_base_url(resolved_config) or ElevenLabsEnvironment.DEFAULT.url}/v1/convai/analysis-items/{{analysis_item_id}}",
                [],
                resolved_config,
            )
            .add_header("xi-api-key", self._global_headers.get("xi-api-key"))
            .add_path("analysis_item_id", analysis_item_id)
            .serialize()
            .set_method("GET")
        )

        response, status, _ = self.send_request(serialized_request)
        return _typing_cast(
            AnalysisItemResponseModel,
            (
                None
                if response in (b"", "")
                else (
                    AnalysisItemResponseModel.model_validate(response)
                    if should_validate_response(resolved_config)
                    else construct_lenient(AnalysisItemResponseModel, response)
                )
            ),
        )

    @cast_models
    def update(
        self,
        analysis_item_id: str,
        *,
        request: UpdateAnalysisItemsRequestBody,
        request_options: Optional[RequestOptions] = None,
    ) -> AnalysisItemResponseModel:
        """
        Update an analysis item. Publishes a new version when the content changes.

        Parameters
        ----------
        analysis_item_id : str
            ID of the requested analysis item.

        request : UpdateAnalysisItemsRequestBody

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AnalysisItemResponseModel
            Successful Response

        Examples
        --------
        from elevenlabs import ElevenLabs
        from elevenlabs.environment import ElevenLabsEnvironment
        from elevenlabs.types import UserEvaluationAnalysisItem

        client = ElevenLabs(
            environment=ElevenLabsEnvironment.PRODUCTION,
        )
        client.agents.analysis_items.update(
            analysis_item_id="analysis_item_id",
            request=UserEvaluationAnalysisItem(
                name="name",
                conversation_goal_prompt="conversation_goal_prompt"
            ),
        )
        """

        Validator(str).validate(analysis_item_id, "analysis_item_id")

        resolved_config = self._get_resolved_config(
            self._update_config, request_options
        )

        request_body = request
        Validator(UpdateAnalysisItemsRequestBody).validate(request_body, "request_body")
        serialized_request = (
            Serializer(
                f"{self._resolve_base_url(resolved_config) or ElevenLabsEnvironment.DEFAULT.url}/v1/convai/analysis-items/{{analysis_item_id}}",
                [],
                resolved_config,
            )
            .add_header("xi-api-key", self._global_headers.get("xi-api-key"))
            .add_path("analysis_item_id", analysis_item_id)
            .serialize()
            .set_method("PATCH")
            .set_body(request_body)
        )

        response, status, _ = self.send_request(serialized_request)
        return _typing_cast(
            AnalysisItemResponseModel,
            (
                None
                if response in (b"", "")
                else (
                    AnalysisItemResponseModel.model_validate(response)
                    if should_validate_response(resolved_config)
                    else construct_lenient(AnalysisItemResponseModel, response)
                )
            ),
        )

    @cast_models
    def delete(
        self,
        analysis_item_id: str,
        *,
        force: Union[bool, None] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> Any:
        """
        Delete an analysis item and all of its versions from the workspace.

        Parameters
        ----------
        analysis_item_id : str
            ID of the requested analysis item.

        force : typing.Optional[bool]
            If set to true, the analysis item will be deleted regardless of whether it is used by any agents and it will be removed from the dependent agents and branches.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Any
            Successful Response

        Examples
        --------
        from elevenlabs import ElevenLabs
        from elevenlabs.environment import ElevenLabsEnvironment

        client = ElevenLabs(
            environment=ElevenLabsEnvironment.PRODUCTION,
        )
        client.agents.analysis_items.delete(
            analysis_item_id="analysis_item_id",
            force=False,
        )
        """

        Validator(str).validate(analysis_item_id, "analysis_item_id")
        Validator(bool).is_optional().is_nullable().validate(force, "force")

        resolved_config = self._get_resolved_config(
            self._delete_config, request_options
        )

        serialized_request = (
            Serializer(
                f"{self._resolve_base_url(resolved_config) or ElevenLabsEnvironment.DEFAULT.url}/v1/convai/analysis-items/{{analysis_item_id}}",
                [],
                resolved_config,
            )
            .add_header("xi-api-key", self._global_headers.get("xi-api-key"))
            .add_path("analysis_item_id", analysis_item_id)
            .add_query("force", force)
            .serialize()
            .set_method("DELETE")
        )

        response, status, _ = self.send_request(serialized_request)
        return _typing_cast(Any, response)

    @cast_models
    def list_versions(
        self,
        analysis_item_id: str,
        *,
        page_size: Union[int, None] = SENTINEL,
        cursor: Union[str, None] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> AnalysisItemVersionsResponseModel:
        """
        List the published versions of an analysis item, newest first.

        Parameters
        ----------
        analysis_item_id : str
            ID of the requested analysis item.

        page_size : typing.Optional[int]
            How many documents to return at maximum. Can not exceed 100, defaults to 30.

        cursor : typing.Optional[str]
            Used for fetching next page. Cursor is returned in the response.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AnalysisItemVersionsResponseModel
            Successful Response

        Examples
        --------
        from elevenlabs import ElevenLabs
        from elevenlabs.environment import ElevenLabsEnvironment

        client = ElevenLabs(
            environment=ElevenLabsEnvironment.PRODUCTION,
        )
        client.agents.analysis_items.list_versions(
            analysis_item_id="analysis_item_id",
            page_size=30,
            cursor="cursor",
        )
        """

        Validator(str).validate(analysis_item_id, "analysis_item_id")
        Validator(int).is_optional().is_nullable().validate(page_size, "page_size")
        Validator(str).is_optional().is_nullable().validate(cursor, "cursor")

        resolved_config = self._get_resolved_config(
            self._list_versions_config, request_options
        )

        serialized_request = (
            Serializer(
                f"{self._resolve_base_url(resolved_config) or ElevenLabsEnvironment.DEFAULT.url}/v1/convai/analysis-items/{{analysis_item_id}}/versions",
                [],
                resolved_config,
            )
            .add_header("xi-api-key", self._global_headers.get("xi-api-key"))
            .add_path("analysis_item_id", analysis_item_id)
            .add_query("page_size", page_size)
            .add_query("cursor", cursor)
            .serialize()
            .set_method("GET")
        )

        response, status, _ = self.send_request(serialized_request)
        return _typing_cast(
            AnalysisItemVersionsResponseModel,
            (
                None
                if response in (b"", "")
                else (
                    AnalysisItemVersionsResponseModel.model_validate(response)
                    if should_validate_response(resolved_config)
                    else construct_lenient(AnalysisItemVersionsResponseModel, response)
                )
            ),
        )

    @cast_models
    def copy(
        self, analysis_item_id: str, *, request_options: Optional[RequestOptions] = None
    ) -> AnalysisItemResponseModel:
        """
        Create a new analysis item from this item's current definition.

        Parameters
        ----------
        analysis_item_id : str
            ID of the requested analysis item.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AnalysisItemResponseModel
            Successful Response

        Examples
        --------
        from elevenlabs import ElevenLabs
        from elevenlabs.environment import ElevenLabsEnvironment

        client = ElevenLabs(
            environment=ElevenLabsEnvironment.PRODUCTION,
        )
        client.agents.analysis_items.copy(
            analysis_item_id="analysis_item_id",
        )
        """

        Validator(str).validate(analysis_item_id, "analysis_item_id")

        resolved_config = self._get_resolved_config(self._copy_config, request_options)

        serialized_request = (
            Serializer(
                f"{self._resolve_base_url(resolved_config) or ElevenLabsEnvironment.DEFAULT.url}/v1/convai/analysis-items/{{analysis_item_id}}/copy",
                [],
                resolved_config,
            )
            .add_header("xi-api-key", self._global_headers.get("xi-api-key"))
            .add_path("analysis_item_id", analysis_item_id)
            .serialize()
            .set_method("POST")
        )

        response, status, _ = self.send_request(serialized_request)
        return _typing_cast(
            AnalysisItemResponseModel,
            (
                None
                if response in (b"", "")
                else (
                    AnalysisItemResponseModel.model_validate(response)
                    if should_validate_response(resolved_config)
                    else construct_lenient(AnalysisItemResponseModel, response)
                )
            ),
        )


class RawAnalysisItemsClient:
    """
    Raw-response client for AnalysisItemsClient.

    Each method delegates to the matching :class:`AnalysisItemsClient` method and wraps the result in
    an ``HttpResponse[T]`` so callers can read ``.data`` alongside ``.status_code`` and
    ``.headers``.
    """

    def __init__(self, client: AnalysisItemsClient):
        self._client = client
        self._client_wrapper = client._client_wrapper

    def list(
        self,
        *,
        search: Union[str, None] = SENTINEL,
        page_size: Union[int, None] = SENTINEL,
        kind: Union[AnalysisItemKind, None] = SENTINEL,
        analysis_item_ids: Union[List[str], None] = SENTINEL,
        created_by_user_id: Union[str, None] = SENTINEL,
        sort_direction: Union[SortDirection, None] = SENTINEL,
        cursor: Union[str, None] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[AnalysisItemsResponseModel]:
        data = AnalysisItemsClient.list(
            self._client,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "search": search,
                        "page_size": page_size,
                        "kind": kind,
                        "analysis_item_ids": analysis_item_ids,
                        "created_by_user_id": created_by_user_id,
                        "sort_direction": sort_direction,
                        "cursor": cursor,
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
        request: CreateAnalysisItemsRequestBody,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[AnalysisItemResponseModel]:
        data = AnalysisItemsClient.create(
            self._client, request=request, request_options=request_options
        )
        return HttpResponse(data=data, response=self._client._last_response)

    def update_attachments(
        self,
        analysis_item_id: str,
        *,
        source: AnalysisItemSource,
        attach: Optional[List[AnalysisItemAttachmentDestination]] = SENTINEL,
        detach: Optional[List[AnalysisItemAttachmentDestination]] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[UpdateAnalysisItemAttachmentsResponseModel]:
        data = AnalysisItemsClient.update_attachments(
            self._client,
            analysis_item_id,
            source=source,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {"attach": attach, "detach": detach}.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)

    def get(
        self, analysis_item_id: str, *, request_options: Optional[RequestOptions] = None
    ) -> HttpResponse[AnalysisItemResponseModel]:
        data = AnalysisItemsClient.get(
            self._client, analysis_item_id, request_options=request_options
        )
        return HttpResponse(data=data, response=self._client._last_response)

    def update(
        self,
        analysis_item_id: str,
        *,
        request: UpdateAnalysisItemsRequestBody,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[AnalysisItemResponseModel]:
        data = AnalysisItemsClient.update(
            self._client,
            analysis_item_id,
            request=request,
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)

    def delete(
        self,
        analysis_item_id: str,
        *,
        force: Union[bool, None] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[Any]:
        data = AnalysisItemsClient.delete(
            self._client,
            analysis_item_id,
            **dict[str, Any](
                {k: v for k, v in {"force": force}.items() if v is not SENTINEL}
            ),
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)

    def list_versions(
        self,
        analysis_item_id: str,
        *,
        page_size: Union[int, None] = SENTINEL,
        cursor: Union[str, None] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[AnalysisItemVersionsResponseModel]:
        data = AnalysisItemsClient.list_versions(
            self._client,
            analysis_item_id,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {"page_size": page_size, "cursor": cursor}.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)

    def copy(
        self, analysis_item_id: str, *, request_options: Optional[RequestOptions] = None
    ) -> HttpResponse[AnalysisItemResponseModel]:
        data = AnalysisItemsClient.copy(
            self._client, analysis_item_id, request_options=request_options
        )
        return HttpResponse(data=data, response=self._client._last_response)


class AsyncAnalysisItemsClient(AnalysisItemsClient):
    """
    Async wrapper for AnalysisItemsClient. Mirrors the sync client's endpoints (awaitable) and, for a
    resource with sub-resources, its lazy child accessors (returning the async child clients).
    """

    @property
    def dependent_agents(self) -> "_AsyncDependentAgentsClient":
        """Lazily construct and return the async dependent_agents sub-resource client."""
        if self._dependent_agents is None:
            from .dependent_agents.client import AsyncDependentAgentsClient

            _child = AsyncDependentAgentsClient(base_url=self.base_url)
            _child._default_headers = self._default_headers.copy()
            _child._global_headers = self._global_headers
            _child._timeout = self._timeout
            _child._service_config = self._service_config
            _child._update_request_handler()
            self._dependent_agents = _child
        return self._dependent_agents

    @property
    def with_raw_response(self) -> "AsyncRawAnalysisItemsClient":  # type: ignore[override]
        """
        Returns an async raw-response client whose methods mirror this resource but return
        ``HttpResponse[T]`` (parsed body plus the raw status code and headers).
        """
        return AsyncRawAnalysisItemsClient(self)

    def list(  # type: ignore[override]
        self,
        *,
        search: Union[str, None] = SENTINEL,
        page_size: Union[int, None] = SENTINEL,
        kind: Union[AnalysisItemKind, None] = SENTINEL,
        analysis_item_ids: Union[List[str], None] = SENTINEL,
        created_by_user_id: Union[str, None] = SENTINEL,
        sort_direction: Union[SortDirection, None] = SENTINEL,
        cursor: Union[str, None] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> Awaitable[AnalysisItemsResponseModel]:
        """
        List analysis items available in the workspace.

        Parameters
        ----------
        search : typing.Optional[str]
            If specified, only analysis items whose names start with this string are returned, ordered by relevance rather than sort_direction.

        page_size : typing.Optional[int]
            How many documents to return at maximum. Can not exceed 100, defaults to 30.

        kind : typing.Optional[AnalysisItemKind]
            If specified, only analysis items of this kind are returned.

        analysis_item_ids : typing.Optional[typing.Sequence[str]]
            If specified, only analysis items with these IDs are returned.

        created_by_user_id : typing.Optional[str]
            Filter by creator user ID. Use '@me' to refer to the authenticated user.

        sort_direction : typing.Optional[SortDirection]
            The direction to sort the results

        cursor : typing.Optional[str]
            Used for fetching next page. Cursor is returned in the response.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AnalysisItemsResponseModel
            Successful Response

        Examples
        --------
        import asyncio

        from elevenlabs import AsyncElevenLabs
        from elevenlabs.environment import ElevenLabsEnvironment
        from elevenlabs.types import AnalysisItemKind, SortDirection

        client = AsyncElevenLabs(
            environment=ElevenLabsEnvironment.PRODUCTION,
        )


        async def main() -> None:
            await client.agents.analysis_items.list(
                search="search",
                page_size=19,
                kind="evaluation",
                analysis_item_ids=[
                    "analysis_item_ids"
                ],
                created_by_user_id="created_by_user_id",
                sort_direction="asc",
                cursor="cursor",
            )


        asyncio.run(main())
        """
        return to_async(super().list)(
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "search": search,
                        "page_size": page_size,
                        "kind": kind,
                        "analysis_item_ids": analysis_item_ids,
                        "created_by_user_id": created_by_user_id,
                        "sort_direction": sort_direction,
                        "cursor": cursor,
                    }.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )

    def create(  # type: ignore[override]
        self,
        *,
        request: CreateAnalysisItemsRequestBody,
        request_options: Optional[RequestOptions] = None,
    ) -> Awaitable[AnalysisItemResponseModel]:
        """
        Create a new analysis item (evaluation criterion or data collection) in the workspace.

        Parameters
        ----------
        request : CreateAnalysisItemsRequestBody

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AnalysisItemResponseModel
            Successful Response

        Examples
        --------
        import asyncio

        from elevenlabs import AsyncElevenLabs
        from elevenlabs.environment import ElevenLabsEnvironment
        from elevenlabs.types import UserEvaluationAnalysisItem

        client = AsyncElevenLabs(
            environment=ElevenLabsEnvironment.PRODUCTION,
        )


        async def main() -> None:
            await client.agents.analysis_items.create(
                request=UserEvaluationAnalysisItem(
                    name="name",
                    conversation_goal_prompt="conversation_goal_prompt"
                ),
            )


        asyncio.run(main())
        """
        return to_async(super().create)(
            request=request, request_options=request_options
        )

    def update_attachments(  # type: ignore[override]
        self,
        analysis_item_id: str,
        *,
        source: AnalysisItemSource,
        attach: Optional[List[AnalysisItemAttachmentDestination]] = SENTINEL,
        detach: Optional[List[AnalysisItemAttachmentDestination]] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> Awaitable[UpdateAnalysisItemAttachmentsResponseModel]:
        """
        Attach or detach one analysis item on multiple agent branches.

        Parameters
        ----------
        analysis_item_id : str
            ID of the requested analysis item.

        source : AnalysisItemSource

        attach : typing.Optional[typing.Sequence[AnalysisItemAttachmentDestination]]

        detach : typing.Optional[typing.Sequence[AnalysisItemAttachmentDestination]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        UpdateAnalysisItemAttachmentsResponseModel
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
            await client.agents.analysis_items.update_attachments(
                analysis_item_id="analysis_item_id",
                source="user",
            )


        asyncio.run(main())
        """
        return to_async(super().update_attachments)(
            analysis_item_id,
            source=source,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {"attach": attach, "detach": detach}.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )

    def get(  # type: ignore[override]
        self, analysis_item_id: str, *, request_options: Optional[RequestOptions] = None
    ) -> Awaitable[AnalysisItemResponseModel]:
        """
        Get an analysis item available in the workspace.

        Parameters
        ----------
        analysis_item_id : str
            ID of the requested analysis item.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AnalysisItemResponseModel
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
            await client.agents.analysis_items.get(
                analysis_item_id="analysis_item_id",
            )


        asyncio.run(main())
        """
        return to_async(super().get)(analysis_item_id, request_options=request_options)

    def update(  # type: ignore[override]
        self,
        analysis_item_id: str,
        *,
        request: UpdateAnalysisItemsRequestBody,
        request_options: Optional[RequestOptions] = None,
    ) -> Awaitable[AnalysisItemResponseModel]:
        """
        Update an analysis item. Publishes a new version when the content changes.

        Parameters
        ----------
        analysis_item_id : str
            ID of the requested analysis item.

        request : UpdateAnalysisItemsRequestBody

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AnalysisItemResponseModel
            Successful Response

        Examples
        --------
        import asyncio

        from elevenlabs import AsyncElevenLabs
        from elevenlabs.environment import ElevenLabsEnvironment
        from elevenlabs.types import UserEvaluationAnalysisItem

        client = AsyncElevenLabs(
            environment=ElevenLabsEnvironment.PRODUCTION,
        )


        async def main() -> None:
            await client.agents.analysis_items.update(
                analysis_item_id="analysis_item_id",
                request=UserEvaluationAnalysisItem(
                    name="name",
                    conversation_goal_prompt="conversation_goal_prompt"
                ),
            )


        asyncio.run(main())
        """
        return to_async(super().update)(
            analysis_item_id, request=request, request_options=request_options
        )

    def delete(  # type: ignore[override]
        self,
        analysis_item_id: str,
        *,
        force: Union[bool, None] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> Awaitable[Any]:
        """
        Delete an analysis item and all of its versions from the workspace.

        Parameters
        ----------
        analysis_item_id : str
            ID of the requested analysis item.

        force : typing.Optional[bool]
            If set to true, the analysis item will be deleted regardless of whether it is used by any agents and it will be removed from the dependent agents and branches.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Any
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
            await client.agents.analysis_items.delete(
                analysis_item_id="analysis_item_id",
                force=False,
            )


        asyncio.run(main())
        """
        return to_async(super().delete)(
            analysis_item_id,
            **dict[str, Any](
                {k: v for k, v in {"force": force}.items() if v is not SENTINEL}
            ),
            request_options=request_options,
        )

    def list_versions(  # type: ignore[override]
        self,
        analysis_item_id: str,
        *,
        page_size: Union[int, None] = SENTINEL,
        cursor: Union[str, None] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> Awaitable[AnalysisItemVersionsResponseModel]:
        """
        List the published versions of an analysis item, newest first.

        Parameters
        ----------
        analysis_item_id : str
            ID of the requested analysis item.

        page_size : typing.Optional[int]
            How many documents to return at maximum. Can not exceed 100, defaults to 30.

        cursor : typing.Optional[str]
            Used for fetching next page. Cursor is returned in the response.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AnalysisItemVersionsResponseModel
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
            await client.agents.analysis_items.list_versions(
                analysis_item_id="analysis_item_id",
                page_size=30,
                cursor="cursor",
            )


        asyncio.run(main())
        """
        return to_async(super().list_versions)(
            analysis_item_id,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {"page_size": page_size, "cursor": cursor}.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )

    def copy(  # type: ignore[override]
        self, analysis_item_id: str, *, request_options: Optional[RequestOptions] = None
    ) -> Awaitable[AnalysisItemResponseModel]:
        """
        Create a new analysis item from this item's current definition.

        Parameters
        ----------
        analysis_item_id : str
            ID of the requested analysis item.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AnalysisItemResponseModel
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
            await client.agents.analysis_items.copy(
                analysis_item_id="analysis_item_id",
            )


        asyncio.run(main())
        """
        return to_async(super().copy)(analysis_item_id, request_options=request_options)


class AsyncRawAnalysisItemsClient:
    """
    Async raw-response client for AsyncAnalysisItemsClient.
    """

    def __init__(self, client: AsyncAnalysisItemsClient):
        self._client = client
        self._client_wrapper = client._client_wrapper

    async def list(
        self,
        *,
        search: Union[str, None] = SENTINEL,
        page_size: Union[int, None] = SENTINEL,
        kind: Union[AnalysisItemKind, None] = SENTINEL,
        analysis_item_ids: Union[List[str], None] = SENTINEL,
        created_by_user_id: Union[str, None] = SENTINEL,
        sort_direction: Union[SortDirection, None] = SENTINEL,
        cursor: Union[str, None] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[AnalysisItemsResponseModel]:
        data = await AsyncAnalysisItemsClient.list(
            self._client,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "search": search,
                        "page_size": page_size,
                        "kind": kind,
                        "analysis_item_ids": analysis_item_ids,
                        "created_by_user_id": created_by_user_id,
                        "sort_direction": sort_direction,
                        "cursor": cursor,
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
        request: CreateAnalysisItemsRequestBody,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[AnalysisItemResponseModel]:
        data = await AsyncAnalysisItemsClient.create(
            self._client, request=request, request_options=request_options
        )
        return HttpResponse(data=data, response=self._client._last_response)

    async def update_attachments(
        self,
        analysis_item_id: str,
        *,
        source: AnalysisItemSource,
        attach: Optional[List[AnalysisItemAttachmentDestination]] = SENTINEL,
        detach: Optional[List[AnalysisItemAttachmentDestination]] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[UpdateAnalysisItemAttachmentsResponseModel]:
        data = await AsyncAnalysisItemsClient.update_attachments(
            self._client,
            analysis_item_id,
            source=source,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {"attach": attach, "detach": detach}.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)

    async def get(
        self, analysis_item_id: str, *, request_options: Optional[RequestOptions] = None
    ) -> HttpResponse[AnalysisItemResponseModel]:
        data = await AsyncAnalysisItemsClient.get(
            self._client, analysis_item_id, request_options=request_options
        )
        return HttpResponse(data=data, response=self._client._last_response)

    async def update(
        self,
        analysis_item_id: str,
        *,
        request: UpdateAnalysisItemsRequestBody,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[AnalysisItemResponseModel]:
        data = await AsyncAnalysisItemsClient.update(
            self._client,
            analysis_item_id,
            request=request,
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)

    async def delete(
        self,
        analysis_item_id: str,
        *,
        force: Union[bool, None] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[Any]:
        data = await AsyncAnalysisItemsClient.delete(
            self._client,
            analysis_item_id,
            **dict[str, Any](
                {k: v for k, v in {"force": force}.items() if v is not SENTINEL}
            ),
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)

    async def list_versions(
        self,
        analysis_item_id: str,
        *,
        page_size: Union[int, None] = SENTINEL,
        cursor: Union[str, None] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[AnalysisItemVersionsResponseModel]:
        data = await AsyncAnalysisItemsClient.list_versions(
            self._client,
            analysis_item_id,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {"page_size": page_size, "cursor": cursor}.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)

    async def copy(
        self, analysis_item_id: str, *, request_options: Optional[RequestOptions] = None
    ) -> HttpResponse[AnalysisItemResponseModel]:
        data = await AsyncAnalysisItemsClient.copy(
            self._client, analysis_item_id, request_options=request_options
        )
        return HttpResponse(data=data, response=self._client._last_response)
