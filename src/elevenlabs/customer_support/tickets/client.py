from typing import Any, Optional, cast as _typing_cast, List, Union
from ...services.utils.validator import Validator
from ...services.utils.base_service import BaseService
from ...types.utils.sentinel import SENTINEL
from ...types.utils.cast_models import cast_models
from ...types.utils.base_model import construct_lenient
from ...types.utils.base_model import build_request_model
from ...types import (
    CreateTicketMessageRequest,
    CreateTicketMessageRequestAuthor,
    CreateTicketMessageResponse,
    CreateTicketRequest,
    CreateTicketRequestAssignee,
    CreateTicketRequestAuthor,
    CreateTicketRequestRequester,
    CreateTicketRequestSecondaryAssignee,
    GetTicketResponse,
    HttpValidationError,
    PaginatedResultTicketListItemResponse,
    SortDirection,
    TicketDeadlineStatus,
    TicketEventVisibility,
    TicketPriority,
    TicketSlaStatus,
    TicketSortBy,
    TicketStatus,
    TicketSubscriberRequest,
    UpdateTicketRequest,
    UpdateTicketRequestArchived,
    UpdateTicketRequestAssignee,
    UpdateTicketRequestSecondaryAssignee,
)
from ...net.transport.serializer import Serializer
from ...net.transport.http_response import HttpResponse
from ...net.sdk_config import should_validate_response
from ...net.sdk_config import SdkConfig
from ...net.environment.environment import ElevenLabsEnvironment
from ...core.request_options import RequestOptions
from ...services.async_.utils.to_async import to_async
from typing import Awaitable


class TicketsClient(BaseService):
    """
    Fern-style resource client for TicketsClient.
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
        self._create_message_config: SdkConfig = {}
        self._get_config: SdkConfig = {}
        self._update_config: SdkConfig = {}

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

    def set_create_message_config(self, config: SdkConfig):
        """
        Sets method-level configuration for create_message.

        :param SdkConfig config: Configuration dictionary to override service-level defaults.
        :return: The service instance for method chaining.
        """
        self._create_message_config = config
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

    @property
    def with_raw_response(self) -> "RawTicketsClient":
        """
        Returns a raw-response client whose methods mirror this resource but return
        ``HttpResponse[T]`` (parsed body plus the raw status code and headers) instead of
        the bare deserialized body.
        """
        return RawTicketsClient(self)

    @cast_models
    def list(
        self,
        *,
        page_size: Union[int, None] = SENTINEL,
        cursor: Union[str, None] = SENTINEL,
        search: Union[str, None] = SENTINEL,
        status: Union[List[TicketStatus], None] = SENTINEL,
        priority: Union[List[TicketPriority], None] = SENTINEL,
        sla_status: Union[List[TicketSlaStatus], None] = SENTINEL,
        deadline_status: Union[List[TicketDeadlineStatus], None] = SENTINEL,
        requester_user_id: Union[List[str], None] = SENTINEL,
        assignee_id: Union[List[str], None] = SENTINEL,
        tag_ids: Union[List[str], None] = SENTINEL,
        unassigned: Union[bool, None] = SENTINEL,
        sort_by: Union[TicketSortBy, None] = SENTINEL,
        sort_direction: Union[SortDirection, None] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> PaginatedResultTicketListItemResponse:
        """
        List tickets

        Parameters
        ----------
        page_size : typing.Optional[int]

        cursor : typing.Optional[str]
            Used for fetching next page. Cursor is returned in the response.

        search : typing.Optional[str]

        status : typing.Optional[typing.Sequence[TicketStatus]]

        priority : typing.Optional[typing.Sequence[TicketPriority]]

        sla_status : typing.Optional[typing.Sequence[TicketSlaStatus]]

        deadline_status : typing.Optional[typing.Sequence[TicketDeadlineStatus]]

        requester_user_id : typing.Optional[typing.Sequence[str]]

        assignee_id : typing.Optional[typing.Sequence[str]]

        tag_ids : typing.Optional[typing.Sequence[str]]
            Only return tickets with any of these tag IDs.

        unassigned : typing.Optional[bool]

        sort_by : typing.Optional[TicketSortBy]
            The field to sort the results by

        sort_direction : typing.Optional[SortDirection]
            The direction to sort the results

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PaginatedResultTicketListItemResponse
            Successful Response

        Examples
        --------
        from elevenlabs import ElevenLabs
        from elevenlabs.environment import ElevenLabsEnvironment
        from elevenlabs.types import TicketSortBy, SortDirection

        client = ElevenLabs(
            environment=ElevenLabsEnvironment.PRODUCTION,
        )
        client.customer_support.tickets.list(
            page_size=30,
            cursor="cursor",
            search="search",
            status=[
                "open"
            ],
            priority=[
                "low"
            ],
            sla_status=[
                "overdue"
            ],
            deadline_status=[
                "overdue"
            ],
            requester_user_id=[
                "requester_user_id"
            ],
            assignee_id=[
                "assignee_id"
            ],
            tag_ids=[
                "tag_ids"
            ],
            unassigned=True,
            sort_by="updated_at",
            sort_direction="asc",
        )
        """

        Validator(int).is_optional().is_nullable().validate(page_size, "page_size")
        Validator(str).is_optional().is_nullable().validate(cursor, "cursor")
        Validator(str).is_optional().is_nullable().validate(search, "search")
        Validator(TicketStatus).is_array().is_optional().is_nullable().validate(
            status, "status"
        )
        Validator(TicketPriority).is_array().is_optional().is_nullable().validate(
            priority, "priority"
        )
        Validator(TicketSlaStatus).is_array().is_optional().is_nullable().validate(
            sla_status, "sla_status"
        )
        Validator(TicketDeadlineStatus).is_array().is_optional().is_nullable().validate(
            deadline_status, "deadline_status"
        )
        Validator(str).is_array().is_optional().is_nullable().validate(
            requester_user_id, "requester_user_id"
        )
        Validator(str).is_array().is_optional().is_nullable().validate(
            assignee_id, "assignee_id"
        )
        Validator(str).is_array().is_optional().is_nullable().validate(
            tag_ids, "tag_ids"
        )
        Validator(bool).is_optional().is_nullable().validate(unassigned, "unassigned")
        Validator(TicketSortBy).is_optional().is_nullable().validate(sort_by, "sort_by")
        Validator(SortDirection).is_optional().is_nullable().validate(
            sort_direction, "sort_direction"
        )

        resolved_config = self._get_resolved_config(self._list_config, request_options)

        serialized_request = (
            Serializer(
                f"{self._resolve_base_url(resolved_config) or ElevenLabsEnvironment.DEFAULT.url}/v1/support/tickets",
                [],
                resolved_config,
            )
            .add_header("xi-api-key", self._global_headers.get("xi-api-key"))
            .add_query("page_size", page_size)
            .add_query("cursor", cursor)
            .add_query("search", search)
            .add_query("status", status)
            .add_query("priority", priority)
            .add_query("sla_status", sla_status)
            .add_query("deadline_status", deadline_status)
            .add_query("requester_user_id", requester_user_id)
            .add_query("assignee_id", assignee_id)
            .add_query("tag_ids", tag_ids)
            .add_query("unassigned", unassigned)
            .add_query("sort_by", sort_by)
            .add_query("sort_direction", sort_direction)
            .serialize()
            .set_method("GET")
        )

        response, _response_status, _ = self.send_request(serialized_request)
        return _typing_cast(
            PaginatedResultTicketListItemResponse,
            (
                None
                if response in (b"", "")
                else (
                    PaginatedResultTicketListItemResponse.model_validate(response)
                    if should_validate_response(resolved_config)
                    else construct_lenient(
                        PaginatedResultTicketListItemResponse, response
                    )
                )
            ),
        )

    @cast_models
    def create(
        self,
        *,
        author: CreateTicketRequestAuthor,
        subject: str,
        requester: Union[CreateTicketRequestRequester, None] = SENTINEL,
        description: Union[str, None] = SENTINEL,
        priority: Optional[TicketPriority] = SENTINEL,
        deadline_at_unix_secs: Union[int, None] = SENTINEL,
        tag_ids: Optional[List[str]] = SENTINEL,
        assignee: Union[CreateTicketRequestAssignee, None] = SENTINEL,
        secondary_assignee: Union[
            CreateTicketRequestSecondaryAssignee, None
        ] = SENTINEL,
        subscribers: Optional[List[TicketSubscriberRequest]] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> GetTicketResponse:
        """
        Create ticket

        Parameters
        ----------
        author : CreateTicketRequestAuthor

        subject : str

        requester : typing.Optional[CreateTicketRequestRequester]

        description : typing.Optional[str]

        priority : typing.Optional[TicketPriority]

        deadline_at_unix_secs : typing.Optional[int]

        tag_ids : typing.Optional[typing.Sequence[str]]

        assignee : typing.Optional[CreateTicketRequestAssignee]

        secondary_assignee : typing.Optional[CreateTicketRequestSecondaryAssignee]

        subscribers : typing.Optional[typing.Sequence[TicketSubscriberRequest]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetTicketResponse
            Successful Response

        Examples
        --------
        from elevenlabs import ElevenLabs
        from elevenlabs.environment import ElevenLabsEnvironment

        client = ElevenLabs(
            environment=ElevenLabsEnvironment.PRODUCTION,
        )
        client.customer_support.tickets.create(
            requester={
                "value": "value"
            },
            author={},
            subject="subject",
        )
        """

        resolved_config = self._get_resolved_config(
            self._create_config, request_options
        )

        request_body = build_request_model(
            CreateTicketRequest,
            author=author,
            subject=subject,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "requester": requester,
                        "description": description,
                        "priority": priority,
                        "deadline_at_unix_secs": deadline_at_unix_secs,
                        "tag_ids": tag_ids,
                        "assignee": assignee,
                        "secondary_assignee": secondary_assignee,
                        "subscribers": subscribers,
                    }.items()
                    if v is not SENTINEL
                }
            ),
        )
        Validator(CreateTicketRequest).validate(request_body, "request_body")
        serialized_request = (
            Serializer(
                f"{self._resolve_base_url(resolved_config) or ElevenLabsEnvironment.DEFAULT.url}/v1/support/tickets",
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
            GetTicketResponse,
            (
                None
                if response in (b"", "")
                else (
                    GetTicketResponse.model_validate(response)
                    if should_validate_response(resolved_config)
                    else construct_lenient(GetTicketResponse, response)
                )
            ),
        )

    @cast_models
    def create_message(
        self,
        ticket_id: str,
        *,
        author: CreateTicketMessageRequestAuthor,
        body: str,
        visibility: TicketEventVisibility,
        status: Optional[TicketStatus] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> CreateTicketMessageResponse:
        """
        Create ticket message

        Parameters
        ----------
        ticket_id : str

        author : CreateTicketMessageRequestAuthor

        body : str

        visibility : TicketEventVisibility

        status : typing.Optional[TicketStatus]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CreateTicketMessageResponse
            Successful Response

        Examples
        --------
        from elevenlabs import ElevenLabs
        from elevenlabs.environment import ElevenLabsEnvironment

        client = ElevenLabs(
            environment=ElevenLabsEnvironment.PRODUCTION,
        )
        client.customer_support.tickets.create_message(
            ticket_id="ticket_id",
            author={},
            body="body",
            visibility="public",
        )
        """

        Validator(str).validate(ticket_id, "ticket_id")

        resolved_config = self._get_resolved_config(
            self._create_message_config, request_options
        )

        request_body = build_request_model(
            CreateTicketMessageRequest,
            author=author,
            body=body,
            visibility=visibility,
            **dict[str, Any](
                {k: v for k, v in {"status": status}.items() if v is not SENTINEL}
            ),
        )
        Validator(CreateTicketMessageRequest).validate(request_body, "request_body")
        serialized_request = (
            Serializer(
                f"{self._resolve_base_url(resolved_config) or ElevenLabsEnvironment.DEFAULT.url}/v1/support/tickets/{{ticket_id}}/messages",
                [],
                resolved_config,
            )
            .add_header("xi-api-key", self._global_headers.get("xi-api-key"))
            .add_path("ticket_id", ticket_id)
            .serialize()
            .set_method("POST")
            .set_body(request_body)
        )

        response, status, _ = self.send_request(serialized_request)
        return _typing_cast(
            CreateTicketMessageResponse,
            (
                None
                if response in (b"", "")
                else (
                    CreateTicketMessageResponse.model_validate(response)
                    if should_validate_response(resolved_config)
                    else construct_lenient(CreateTicketMessageResponse, response)
                )
            ),
        )

    @cast_models
    def get(
        self, ticket_id: str, *, request_options: Optional[RequestOptions] = None
    ) -> GetTicketResponse:
        """
        Get ticket

        Parameters
        ----------
        ticket_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetTicketResponse
            Successful Response

        Examples
        --------
        from elevenlabs import ElevenLabs
        from elevenlabs.environment import ElevenLabsEnvironment

        client = ElevenLabs(
            environment=ElevenLabsEnvironment.PRODUCTION,
        )
        client.customer_support.tickets.get(
            ticket_id="ticket_id",
        )
        """

        Validator(str).validate(ticket_id, "ticket_id")

        resolved_config = self._get_resolved_config(self._get_config, request_options)

        serialized_request = (
            Serializer(
                f"{self._resolve_base_url(resolved_config) or ElevenLabsEnvironment.DEFAULT.url}/v1/support/tickets/{{ticket_id}}",
                [],
                resolved_config,
            )
            .add_header("xi-api-key", self._global_headers.get("xi-api-key"))
            .add_path("ticket_id", ticket_id)
            .serialize()
            .set_method("GET")
        )

        response, status, _ = self.send_request(serialized_request)
        return _typing_cast(
            GetTicketResponse,
            (
                None
                if response in (b"", "")
                else (
                    GetTicketResponse.model_validate(response)
                    if should_validate_response(resolved_config)
                    else construct_lenient(GetTicketResponse, response)
                )
            ),
        )

    @cast_models
    def update(
        self,
        ticket_id: str,
        *,
        archived: Union[UpdateTicketRequestArchived, None] = SENTINEL,
        subject: Union[str, None] = SENTINEL,
        status: Optional[TicketStatus] = SENTINEL,
        priority: Optional[TicketPriority] = SENTINEL,
        deadline_at_unix_secs: Union[int, None] = SENTINEL,
        tag_ids: Union[List[str], None] = SENTINEL,
        assignee: Union[UpdateTicketRequestAssignee, None] = SENTINEL,
        secondary_assignee: Union[
            UpdateTicketRequestSecondaryAssignee, None
        ] = SENTINEL,
        subscribers: Union[List[TicketSubscriberRequest], None] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> GetTicketResponse:
        """
        Update ticket

        Parameters
        ----------
        ticket_id : str

        archived : typing.Optional[UpdateTicketRequestArchived]

        subject : typing.Optional[str]

        status : typing.Optional[TicketStatus]

        priority : typing.Optional[TicketPriority]

        deadline_at_unix_secs : typing.Optional[int]

        tag_ids : typing.Optional[typing.Sequence[str]]

        assignee : typing.Optional[UpdateTicketRequestAssignee]

        secondary_assignee : typing.Optional[UpdateTicketRequestSecondaryAssignee]

        subscribers : typing.Optional[typing.Sequence[TicketSubscriberRequest]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetTicketResponse
            Successful Response

        Examples
        --------
        from elevenlabs import ElevenLabs
        from elevenlabs.environment import ElevenLabsEnvironment

        client = ElevenLabs(
            environment=ElevenLabsEnvironment.PRODUCTION,
        )
        client.customer_support.tickets.update(
            ticket_id="ticket_id",
        )
        """

        Validator(str).validate(ticket_id, "ticket_id")

        resolved_config = self._get_resolved_config(
            self._update_config, request_options
        )

        request_body = build_request_model(
            UpdateTicketRequest,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "archived": archived,
                        "subject": subject,
                        "status": status,
                        "priority": priority,
                        "deadline_at_unix_secs": deadline_at_unix_secs,
                        "tag_ids": tag_ids,
                        "assignee": assignee,
                        "secondary_assignee": secondary_assignee,
                        "subscribers": subscribers,
                    }.items()
                    if v is not SENTINEL
                }
            ),
        )
        Validator(UpdateTicketRequest).validate(request_body, "request_body")
        serialized_request = (
            Serializer(
                f"{self._resolve_base_url(resolved_config) or ElevenLabsEnvironment.DEFAULT.url}/v1/support/tickets/{{ticket_id}}",
                [],
                resolved_config,
            )
            .add_header("xi-api-key", self._global_headers.get("xi-api-key"))
            .add_path("ticket_id", ticket_id)
            .serialize()
            .set_method("PATCH")
            .set_body(request_body)
        )

        response, status, _ = self.send_request(serialized_request)
        return _typing_cast(
            GetTicketResponse,
            (
                None
                if response in (b"", "")
                else (
                    GetTicketResponse.model_validate(response)
                    if should_validate_response(resolved_config)
                    else construct_lenient(GetTicketResponse, response)
                )
            ),
        )


class RawTicketsClient:
    """
    Raw-response client for TicketsClient.

    Each method delegates to the matching :class:`TicketsClient` method and wraps the result in
    an ``HttpResponse[T]`` so callers can read ``.data`` alongside ``.status_code`` and
    ``.headers``.
    """

    def __init__(self, client: TicketsClient):
        self._client = client
        self._client_wrapper = client._client_wrapper

    def list(
        self,
        *,
        page_size: Union[int, None] = SENTINEL,
        cursor: Union[str, None] = SENTINEL,
        search: Union[str, None] = SENTINEL,
        status: Union[List[TicketStatus], None] = SENTINEL,
        priority: Union[List[TicketPriority], None] = SENTINEL,
        sla_status: Union[List[TicketSlaStatus], None] = SENTINEL,
        deadline_status: Union[List[TicketDeadlineStatus], None] = SENTINEL,
        requester_user_id: Union[List[str], None] = SENTINEL,
        assignee_id: Union[List[str], None] = SENTINEL,
        tag_ids: Union[List[str], None] = SENTINEL,
        unassigned: Union[bool, None] = SENTINEL,
        sort_by: Union[TicketSortBy, None] = SENTINEL,
        sort_direction: Union[SortDirection, None] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[PaginatedResultTicketListItemResponse]:
        data = TicketsClient.list(
            self._client,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "page_size": page_size,
                        "cursor": cursor,
                        "search": search,
                        "status": status,
                        "priority": priority,
                        "sla_status": sla_status,
                        "deadline_status": deadline_status,
                        "requester_user_id": requester_user_id,
                        "assignee_id": assignee_id,
                        "tag_ids": tag_ids,
                        "unassigned": unassigned,
                        "sort_by": sort_by,
                        "sort_direction": sort_direction,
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
        author: CreateTicketRequestAuthor,
        subject: str,
        requester: Union[CreateTicketRequestRequester, None] = SENTINEL,
        description: Union[str, None] = SENTINEL,
        priority: Optional[TicketPriority] = SENTINEL,
        deadline_at_unix_secs: Union[int, None] = SENTINEL,
        tag_ids: Optional[List[str]] = SENTINEL,
        assignee: Union[CreateTicketRequestAssignee, None] = SENTINEL,
        secondary_assignee: Union[
            CreateTicketRequestSecondaryAssignee, None
        ] = SENTINEL,
        subscribers: Optional[List[TicketSubscriberRequest]] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[GetTicketResponse]:
        data = TicketsClient.create(
            self._client,
            author=author,
            subject=subject,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "requester": requester,
                        "description": description,
                        "priority": priority,
                        "deadline_at_unix_secs": deadline_at_unix_secs,
                        "tag_ids": tag_ids,
                        "assignee": assignee,
                        "secondary_assignee": secondary_assignee,
                        "subscribers": subscribers,
                    }.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)

    def create_message(
        self,
        ticket_id: str,
        *,
        author: CreateTicketMessageRequestAuthor,
        body: str,
        visibility: TicketEventVisibility,
        status: Optional[TicketStatus] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[CreateTicketMessageResponse]:
        data = TicketsClient.create_message(
            self._client,
            ticket_id,
            author=author,
            body=body,
            visibility=visibility,
            **dict[str, Any](
                {k: v for k, v in {"status": status}.items() if v is not SENTINEL}
            ),
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)

    def get(
        self, ticket_id: str, *, request_options: Optional[RequestOptions] = None
    ) -> HttpResponse[GetTicketResponse]:
        data = TicketsClient.get(
            self._client, ticket_id, request_options=request_options
        )
        return HttpResponse(data=data, response=self._client._last_response)

    def update(
        self,
        ticket_id: str,
        *,
        archived: Union[UpdateTicketRequestArchived, None] = SENTINEL,
        subject: Union[str, None] = SENTINEL,
        status: Optional[TicketStatus] = SENTINEL,
        priority: Optional[TicketPriority] = SENTINEL,
        deadline_at_unix_secs: Union[int, None] = SENTINEL,
        tag_ids: Union[List[str], None] = SENTINEL,
        assignee: Union[UpdateTicketRequestAssignee, None] = SENTINEL,
        secondary_assignee: Union[
            UpdateTicketRequestSecondaryAssignee, None
        ] = SENTINEL,
        subscribers: Union[List[TicketSubscriberRequest], None] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[GetTicketResponse]:
        data = TicketsClient.update(
            self._client,
            ticket_id,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "archived": archived,
                        "subject": subject,
                        "status": status,
                        "priority": priority,
                        "deadline_at_unix_secs": deadline_at_unix_secs,
                        "tag_ids": tag_ids,
                        "assignee": assignee,
                        "secondary_assignee": secondary_assignee,
                        "subscribers": subscribers,
                    }.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)


class AsyncTicketsClient(TicketsClient):
    """
    Async wrapper for TicketsClient. Mirrors the sync client's endpoints (awaitable) and, for a
    resource with sub-resources, its lazy child accessors (returning the async child clients).
    """

    @property
    def with_raw_response(self) -> "AsyncRawTicketsClient":  # type: ignore[override]
        """
        Returns an async raw-response client whose methods mirror this resource but return
        ``HttpResponse[T]`` (parsed body plus the raw status code and headers).
        """
        return AsyncRawTicketsClient(self)

    def list(  # type: ignore[override]
        self,
        *,
        page_size: Union[int, None] = SENTINEL,
        cursor: Union[str, None] = SENTINEL,
        search: Union[str, None] = SENTINEL,
        status: Union[List[TicketStatus], None] = SENTINEL,
        priority: Union[List[TicketPriority], None] = SENTINEL,
        sla_status: Union[List[TicketSlaStatus], None] = SENTINEL,
        deadline_status: Union[List[TicketDeadlineStatus], None] = SENTINEL,
        requester_user_id: Union[List[str], None] = SENTINEL,
        assignee_id: Union[List[str], None] = SENTINEL,
        tag_ids: Union[List[str], None] = SENTINEL,
        unassigned: Union[bool, None] = SENTINEL,
        sort_by: Union[TicketSortBy, None] = SENTINEL,
        sort_direction: Union[SortDirection, None] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> Awaitable[PaginatedResultTicketListItemResponse]:
        """
        List tickets

        Parameters
        ----------
        page_size : typing.Optional[int]

        cursor : typing.Optional[str]
            Used for fetching next page. Cursor is returned in the response.

        search : typing.Optional[str]

        status : typing.Optional[typing.Sequence[TicketStatus]]

        priority : typing.Optional[typing.Sequence[TicketPriority]]

        sla_status : typing.Optional[typing.Sequence[TicketSlaStatus]]

        deadline_status : typing.Optional[typing.Sequence[TicketDeadlineStatus]]

        requester_user_id : typing.Optional[typing.Sequence[str]]

        assignee_id : typing.Optional[typing.Sequence[str]]

        tag_ids : typing.Optional[typing.Sequence[str]]
            Only return tickets with any of these tag IDs.

        unassigned : typing.Optional[bool]

        sort_by : typing.Optional[TicketSortBy]
            The field to sort the results by

        sort_direction : typing.Optional[SortDirection]
            The direction to sort the results

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PaginatedResultTicketListItemResponse
            Successful Response

        Examples
        --------
        import asyncio

        from elevenlabs import AsyncElevenLabs
        from elevenlabs.environment import ElevenLabsEnvironment
        from elevenlabs.types import TicketSortBy, SortDirection

        client = AsyncElevenLabs(
            environment=ElevenLabsEnvironment.PRODUCTION,
        )


        async def main() -> None:
            await client.customer_support.tickets.list(
                page_size=30,
                cursor="cursor",
                search="search",
                status=[
                    "open"
                ],
                priority=[
                    "low"
                ],
                sla_status=[
                    "overdue"
                ],
                deadline_status=[
                    "overdue"
                ],
                requester_user_id=[
                    "requester_user_id"
                ],
                assignee_id=[
                    "assignee_id"
                ],
                tag_ids=[
                    "tag_ids"
                ],
                unassigned=True,
                sort_by="updated_at",
                sort_direction="asc",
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
                        "status": status,
                        "priority": priority,
                        "sla_status": sla_status,
                        "deadline_status": deadline_status,
                        "requester_user_id": requester_user_id,
                        "assignee_id": assignee_id,
                        "tag_ids": tag_ids,
                        "unassigned": unassigned,
                        "sort_by": sort_by,
                        "sort_direction": sort_direction,
                    }.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )

    def create(  # type: ignore[override]
        self,
        *,
        author: CreateTicketRequestAuthor,
        subject: str,
        requester: Union[CreateTicketRequestRequester, None] = SENTINEL,
        description: Union[str, None] = SENTINEL,
        priority: Optional[TicketPriority] = SENTINEL,
        deadline_at_unix_secs: Union[int, None] = SENTINEL,
        tag_ids: Optional[List[str]] = SENTINEL,
        assignee: Union[CreateTicketRequestAssignee, None] = SENTINEL,
        secondary_assignee: Union[
            CreateTicketRequestSecondaryAssignee, None
        ] = SENTINEL,
        subscribers: Optional[List[TicketSubscriberRequest]] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> Awaitable[GetTicketResponse]:
        """
        Create ticket

        Parameters
        ----------
        author : CreateTicketRequestAuthor

        subject : str

        requester : typing.Optional[CreateTicketRequestRequester]

        description : typing.Optional[str]

        priority : typing.Optional[TicketPriority]

        deadline_at_unix_secs : typing.Optional[int]

        tag_ids : typing.Optional[typing.Sequence[str]]

        assignee : typing.Optional[CreateTicketRequestAssignee]

        secondary_assignee : typing.Optional[CreateTicketRequestSecondaryAssignee]

        subscribers : typing.Optional[typing.Sequence[TicketSubscriberRequest]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetTicketResponse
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
            await client.customer_support.tickets.create(
                requester={
                    "value": "value"
                },
                author={},
                subject="subject",
            )


        asyncio.run(main())
        """
        return to_async(super().create)(
            author=author,
            subject=subject,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "requester": requester,
                        "description": description,
                        "priority": priority,
                        "deadline_at_unix_secs": deadline_at_unix_secs,
                        "tag_ids": tag_ids,
                        "assignee": assignee,
                        "secondary_assignee": secondary_assignee,
                        "subscribers": subscribers,
                    }.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )

    def create_message(  # type: ignore[override]
        self,
        ticket_id: str,
        *,
        author: CreateTicketMessageRequestAuthor,
        body: str,
        visibility: TicketEventVisibility,
        status: Optional[TicketStatus] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> Awaitable[CreateTicketMessageResponse]:
        """
        Create ticket message

        Parameters
        ----------
        ticket_id : str

        author : CreateTicketMessageRequestAuthor

        body : str

        visibility : TicketEventVisibility

        status : typing.Optional[TicketStatus]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CreateTicketMessageResponse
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
            await client.customer_support.tickets.create_message(
                ticket_id="ticket_id",
                author={},
                body="body",
                visibility="public",
            )


        asyncio.run(main())
        """
        return to_async(super().create_message)(
            ticket_id,
            author=author,
            body=body,
            visibility=visibility,
            **dict[str, Any](
                {k: v for k, v in {"status": status}.items() if v is not SENTINEL}
            ),
            request_options=request_options,
        )

    def get(  # type: ignore[override]
        self, ticket_id: str, *, request_options: Optional[RequestOptions] = None
    ) -> Awaitable[GetTicketResponse]:
        """
        Get ticket

        Parameters
        ----------
        ticket_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetTicketResponse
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
            await client.customer_support.tickets.get(
                ticket_id="ticket_id",
            )


        asyncio.run(main())
        """
        return to_async(super().get)(ticket_id, request_options=request_options)

    def update(  # type: ignore[override]
        self,
        ticket_id: str,
        *,
        archived: Union[UpdateTicketRequestArchived, None] = SENTINEL,
        subject: Union[str, None] = SENTINEL,
        status: Optional[TicketStatus] = SENTINEL,
        priority: Optional[TicketPriority] = SENTINEL,
        deadline_at_unix_secs: Union[int, None] = SENTINEL,
        tag_ids: Union[List[str], None] = SENTINEL,
        assignee: Union[UpdateTicketRequestAssignee, None] = SENTINEL,
        secondary_assignee: Union[
            UpdateTicketRequestSecondaryAssignee, None
        ] = SENTINEL,
        subscribers: Union[List[TicketSubscriberRequest], None] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> Awaitable[GetTicketResponse]:
        """
        Update ticket

        Parameters
        ----------
        ticket_id : str

        archived : typing.Optional[UpdateTicketRequestArchived]

        subject : typing.Optional[str]

        status : typing.Optional[TicketStatus]

        priority : typing.Optional[TicketPriority]

        deadline_at_unix_secs : typing.Optional[int]

        tag_ids : typing.Optional[typing.Sequence[str]]

        assignee : typing.Optional[UpdateTicketRequestAssignee]

        secondary_assignee : typing.Optional[UpdateTicketRequestSecondaryAssignee]

        subscribers : typing.Optional[typing.Sequence[TicketSubscriberRequest]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetTicketResponse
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
            await client.customer_support.tickets.update(
                ticket_id="ticket_id",
            )


        asyncio.run(main())
        """
        return to_async(super().update)(
            ticket_id,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "archived": archived,
                        "subject": subject,
                        "status": status,
                        "priority": priority,
                        "deadline_at_unix_secs": deadline_at_unix_secs,
                        "tag_ids": tag_ids,
                        "assignee": assignee,
                        "secondary_assignee": secondary_assignee,
                        "subscribers": subscribers,
                    }.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )


class AsyncRawTicketsClient:
    """
    Async raw-response client for AsyncTicketsClient.
    """

    def __init__(self, client: AsyncTicketsClient):
        self._client = client
        self._client_wrapper = client._client_wrapper

    async def list(
        self,
        *,
        page_size: Union[int, None] = SENTINEL,
        cursor: Union[str, None] = SENTINEL,
        search: Union[str, None] = SENTINEL,
        status: Union[List[TicketStatus], None] = SENTINEL,
        priority: Union[List[TicketPriority], None] = SENTINEL,
        sla_status: Union[List[TicketSlaStatus], None] = SENTINEL,
        deadline_status: Union[List[TicketDeadlineStatus], None] = SENTINEL,
        requester_user_id: Union[List[str], None] = SENTINEL,
        assignee_id: Union[List[str], None] = SENTINEL,
        tag_ids: Union[List[str], None] = SENTINEL,
        unassigned: Union[bool, None] = SENTINEL,
        sort_by: Union[TicketSortBy, None] = SENTINEL,
        sort_direction: Union[SortDirection, None] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[PaginatedResultTicketListItemResponse]:
        data = await AsyncTicketsClient.list(
            self._client,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "page_size": page_size,
                        "cursor": cursor,
                        "search": search,
                        "status": status,
                        "priority": priority,
                        "sla_status": sla_status,
                        "deadline_status": deadline_status,
                        "requester_user_id": requester_user_id,
                        "assignee_id": assignee_id,
                        "tag_ids": tag_ids,
                        "unassigned": unassigned,
                        "sort_by": sort_by,
                        "sort_direction": sort_direction,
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
        author: CreateTicketRequestAuthor,
        subject: str,
        requester: Union[CreateTicketRequestRequester, None] = SENTINEL,
        description: Union[str, None] = SENTINEL,
        priority: Optional[TicketPriority] = SENTINEL,
        deadline_at_unix_secs: Union[int, None] = SENTINEL,
        tag_ids: Optional[List[str]] = SENTINEL,
        assignee: Union[CreateTicketRequestAssignee, None] = SENTINEL,
        secondary_assignee: Union[
            CreateTicketRequestSecondaryAssignee, None
        ] = SENTINEL,
        subscribers: Optional[List[TicketSubscriberRequest]] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[GetTicketResponse]:
        data = await AsyncTicketsClient.create(
            self._client,
            author=author,
            subject=subject,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "requester": requester,
                        "description": description,
                        "priority": priority,
                        "deadline_at_unix_secs": deadline_at_unix_secs,
                        "tag_ids": tag_ids,
                        "assignee": assignee,
                        "secondary_assignee": secondary_assignee,
                        "subscribers": subscribers,
                    }.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)

    async def create_message(
        self,
        ticket_id: str,
        *,
        author: CreateTicketMessageRequestAuthor,
        body: str,
        visibility: TicketEventVisibility,
        status: Optional[TicketStatus] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[CreateTicketMessageResponse]:
        data = await AsyncTicketsClient.create_message(
            self._client,
            ticket_id,
            author=author,
            body=body,
            visibility=visibility,
            **dict[str, Any](
                {k: v for k, v in {"status": status}.items() if v is not SENTINEL}
            ),
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)

    async def get(
        self, ticket_id: str, *, request_options: Optional[RequestOptions] = None
    ) -> HttpResponse[GetTicketResponse]:
        data = await AsyncTicketsClient.get(
            self._client, ticket_id, request_options=request_options
        )
        return HttpResponse(data=data, response=self._client._last_response)

    async def update(
        self,
        ticket_id: str,
        *,
        archived: Union[UpdateTicketRequestArchived, None] = SENTINEL,
        subject: Union[str, None] = SENTINEL,
        status: Optional[TicketStatus] = SENTINEL,
        priority: Optional[TicketPriority] = SENTINEL,
        deadline_at_unix_secs: Union[int, None] = SENTINEL,
        tag_ids: Union[List[str], None] = SENTINEL,
        assignee: Union[UpdateTicketRequestAssignee, None] = SENTINEL,
        secondary_assignee: Union[
            UpdateTicketRequestSecondaryAssignee, None
        ] = SENTINEL,
        subscribers: Union[List[TicketSubscriberRequest], None] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[GetTicketResponse]:
        data = await AsyncTicketsClient.update(
            self._client,
            ticket_id,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "archived": archived,
                        "subject": subject,
                        "status": status,
                        "priority": priority,
                        "deadline_at_unix_secs": deadline_at_unix_secs,
                        "tag_ids": tag_ids,
                        "assignee": assignee,
                        "secondary_assignee": secondary_assignee,
                        "subscribers": subscribers,
                    }.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)
