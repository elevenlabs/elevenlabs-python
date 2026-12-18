from typing import Any, Optional, cast as _typing_cast, List, Union
from ....services.utils.validator import Validator
from ....services.utils.base_service import BaseService
from ....types.utils.sentinel import SENTINEL
from ....types.utils.cast_models import cast_models
from ....types.utils.base_model import construct_lenient
from ....types.utils.base_model import build_request_model
from ....types import (
    AddLeadsRequest,
    AddLeadsResponse,
    CampaignLeadsResponse,
    HttpValidationError,
    LeadDetailResponse,
    ListStatusQueryParameter2,
    SubmitCampaignRecipient,
    SuppressLeadResponse,
    TerminalDisposition,
)
from ....net.transport.serializer import Serializer
from ....net.transport.http_response import HttpResponse
from ....net.sdk_config import should_validate_response
from ....net.sdk_config import SdkConfig
from ....net.environment.environment import ElevenLabsEnvironment
from ....core.request_options import RequestOptions
from ....services.async_.utils.to_async import to_async
from typing import Awaitable


class LeadsClient(BaseService):
    """
    Fern-style resource client for LeadsClient.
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
    def with_raw_response(self) -> "RawLeadsClient":
        """
        Returns a raw-response client whose methods mirror this resource but return
        ``HttpResponse[T]`` (parsed body plus the raw status code and headers) instead of
        the bare deserialized body.
        """
        return RawLeadsClient(self)

    @cast_models
    def list(
        self,
        campaign_id: str,
        *,
        page_size: Union[int, None] = SENTINEL,
        search: Union[str, None] = SENTINEL,
        status: Union[ListStatusQueryParameter2, None] = SENTINEL,
        disposition: Union[List[TerminalDisposition], None] = SENTINEL,
        cursor: Union[str, None] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> CampaignLeadsResponse:
        """
        List the leads of an outbound campaign, one per recipient.

        Parameters
        ----------
        campaign_id : str

        page_size : typing.Optional[int]
            How many items to return at most.

        search : typing.Optional[str]
            Only leads whose ID, user ID or phone number contains this text.

        status : typing.Optional[ListStatusQueryParameter2]
            `in_progress` for leads still being called, `finished` for leads that won't be called again.

        disposition : typing.Optional[typing.Sequence[TerminalDisposition]]
            Only leads that finished in one of these ways.

        cursor : typing.Optional[str]
            Used for fetching next page. Cursor is returned in the response.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CampaignLeadsResponse
            Successful Response

        Examples
        --------
        from elevenlabs import ElevenLabs
        from elevenlabs.environment import ElevenLabsEnvironment
        from elevenlabs.types import ListStatusQueryParameter2

        client = ElevenLabs(
            environment=ElevenLabsEnvironment.PRODUCTION,
        )
        client.agents.outbound_campaigns.leads.list(
            campaign_id="campaign_id",
            page_size=100,
            search="search",
            status="in_progress",
            disposition=[
                "campaign_ended"
            ],
            cursor="cursor",
        )
        """

        Validator(str).validate(campaign_id, "campaign_id")
        Validator(int).is_optional().is_nullable().validate(page_size, "page_size")
        Validator(str).is_optional().is_nullable().validate(search, "search")
        Validator(ListStatusQueryParameter2).is_optional().is_nullable().validate(
            status, "status"
        )
        Validator(TerminalDisposition).is_array().is_optional().is_nullable().validate(
            disposition, "disposition"
        )
        Validator(str).is_optional().is_nullable().validate(cursor, "cursor")

        resolved_config = self._get_resolved_config(self._list_config, request_options)

        serialized_request = (
            Serializer(
                f"{self._resolve_base_url(resolved_config) or ElevenLabsEnvironment.DEFAULT.url}/v1/convai/outbound-campaigns/campaigns/{{campaign_id}}/leads",
                [],
                resolved_config,
            )
            .add_header("xi-api-key", self._global_headers.get("xi-api-key"))
            .add_path("campaign_id", campaign_id)
            .add_query("page_size", page_size)
            .add_query("search", search)
            .add_query("status", status)
            .add_query("disposition", disposition)
            .add_query("cursor", cursor)
            .serialize()
            .set_method("GET")
        )

        response, _response_status, _ = self.send_request(serialized_request)
        return _typing_cast(
            CampaignLeadsResponse,
            (
                None
                if response in (b"", "")
                else (
                    CampaignLeadsResponse.model_validate(response)
                    if should_validate_response(resolved_config)
                    else construct_lenient(CampaignLeadsResponse, response)
                )
            ),
        )

    @cast_models
    def create(
        self,
        campaign_id: str,
        *,
        recipients: List[SubmitCampaignRecipient],
        request_options: Optional[RequestOptions] = None,
    ) -> AddLeadsResponse:
        """
        Add recipients to an outbound campaign that isn't a draft, stopping, stopped or failed. Recipients whose `id` the campaign already has are skipped, and a `completed` campaign becomes `active` again.

        Parameters
        ----------
        campaign_id : str

        recipients : typing.Sequence[SubmitCampaignRecipient]
            Who to add. A recipient whose `id` the campaign already has is skipped, so retrying a request with ids is safe. Recipients without an `id` are always added.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AddLeadsResponse
            Successful Response

        Examples
        --------
        from elevenlabs import ElevenLabs
        from elevenlabs.environment import ElevenLabsEnvironment

        client = ElevenLabs(
            environment=ElevenLabsEnvironment.PRODUCTION,
        )
        client.agents.outbound_campaigns.leads.create(
            campaign_id="campaign_id",
            recipients=[
                {}
            ],
        )
        """

        Validator(str).validate(campaign_id, "campaign_id")

        resolved_config = self._get_resolved_config(
            self._create_config, request_options
        )

        request_body = build_request_model(AddLeadsRequest, recipients=recipients)
        Validator(AddLeadsRequest).validate(request_body, "request_body")
        serialized_request = (
            Serializer(
                f"{self._resolve_base_url(resolved_config) or ElevenLabsEnvironment.DEFAULT.url}/v1/convai/outbound-campaigns/campaigns/{{campaign_id}}/leads",
                [],
                resolved_config,
            )
            .add_header("xi-api-key", self._global_headers.get("xi-api-key"))
            .add_path("campaign_id", campaign_id)
            .serialize()
            .set_method("POST")
            .set_body(request_body)
        )

        response, status, _ = self.send_request(serialized_request)
        return _typing_cast(
            AddLeadsResponse,
            (
                None
                if response in (b"", "")
                else (
                    AddLeadsResponse.model_validate(response)
                    if should_validate_response(resolved_config)
                    else construct_lenient(AddLeadsResponse, response)
                )
            ),
        )

    @cast_models
    def get(
        self,
        campaign_id: str,
        lead_id: str,
        *,
        request_options: Optional[RequestOptions] = None,
    ) -> LeadDetailResponse:
        """
        Get one lead of an outbound campaign.

        Parameters
        ----------
        campaign_id : str

        lead_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        LeadDetailResponse
            Successful Response

        Examples
        --------
        from elevenlabs import ElevenLabs
        from elevenlabs.environment import ElevenLabsEnvironment

        client = ElevenLabs(
            environment=ElevenLabsEnvironment.PRODUCTION,
        )
        client.agents.outbound_campaigns.leads.get(
            campaign_id="campaign_id",
            lead_id="lead_id",
        )
        """

        Validator(str).validate(campaign_id, "campaign_id")
        Validator(str).validate(lead_id, "lead_id")

        resolved_config = self._get_resolved_config(self._get_config, request_options)

        serialized_request = (
            Serializer(
                f"{self._resolve_base_url(resolved_config) or ElevenLabsEnvironment.DEFAULT.url}/v1/convai/outbound-campaigns/campaigns/{{campaign_id}}/leads/{{lead_id}}",
                [],
                resolved_config,
            )
            .add_header("xi-api-key", self._global_headers.get("xi-api-key"))
            .add_path("campaign_id", campaign_id)
            .add_path("lead_id", lead_id)
            .serialize()
            .set_method("GET")
        )

        response, status, _ = self.send_request(serialized_request)
        return _typing_cast(
            LeadDetailResponse,
            (
                None
                if response in (b"", "")
                else (
                    LeadDetailResponse.model_validate(response)
                    if should_validate_response(resolved_config)
                    else construct_lenient(LeadDetailResponse, response)
                )
            ),
        )

    @cast_models
    def delete(
        self,
        campaign_id: str,
        lead_id: str,
        *,
        request_options: Optional[RequestOptions] = None,
    ) -> SuppressLeadResponse:
        """
        Remove a lead from an outbound campaign so it is never called again. Returns `202` when a call already placed may still go through.

        Parameters
        ----------
        campaign_id : str

        lead_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SuppressLeadResponse
            Successful Response

        Examples
        --------
        from elevenlabs import ElevenLabs
        from elevenlabs.environment import ElevenLabsEnvironment

        client = ElevenLabs(
            environment=ElevenLabsEnvironment.PRODUCTION,
        )
        client.agents.outbound_campaigns.leads.delete(
            campaign_id="campaign_id",
            lead_id="lead_id",
        )
        """

        Validator(str).validate(campaign_id, "campaign_id")
        Validator(str).validate(lead_id, "lead_id")

        resolved_config = self._get_resolved_config(
            self._delete_config, request_options
        )

        serialized_request = (
            Serializer(
                f"{self._resolve_base_url(resolved_config) or ElevenLabsEnvironment.DEFAULT.url}/v1/convai/outbound-campaigns/campaigns/{{campaign_id}}/leads/{{lead_id}}",
                [],
                resolved_config,
            )
            .add_header("xi-api-key", self._global_headers.get("xi-api-key"))
            .add_path("campaign_id", campaign_id)
            .add_path("lead_id", lead_id)
            .serialize()
            .set_method("DELETE")
        )

        response, status, _ = self.send_request(serialized_request)
        return _typing_cast(
            SuppressLeadResponse,
            (
                None
                if response in (b"", "")
                else (
                    SuppressLeadResponse.model_validate(response)
                    if should_validate_response(resolved_config)
                    else construct_lenient(SuppressLeadResponse, response)
                )
            ),
        )


class RawLeadsClient:
    """
    Raw-response client for LeadsClient.

    Each method delegates to the matching :class:`LeadsClient` method and wraps the result in
    an ``HttpResponse[T]`` so callers can read ``.data`` alongside ``.status_code`` and
    ``.headers``.
    """

    def __init__(self, client: LeadsClient):
        self._client = client
        self._client_wrapper = client._client_wrapper

    def list(
        self,
        campaign_id: str,
        *,
        page_size: Union[int, None] = SENTINEL,
        search: Union[str, None] = SENTINEL,
        status: Union[ListStatusQueryParameter2, None] = SENTINEL,
        disposition: Union[List[TerminalDisposition], None] = SENTINEL,
        cursor: Union[str, None] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[CampaignLeadsResponse]:
        data = LeadsClient.list(
            self._client,
            campaign_id,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "page_size": page_size,
                        "search": search,
                        "status": status,
                        "disposition": disposition,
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
        campaign_id: str,
        *,
        recipients: List[SubmitCampaignRecipient],
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[AddLeadsResponse]:
        data = LeadsClient.create(
            self._client,
            campaign_id,
            recipients=recipients,
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)

    def get(
        self,
        campaign_id: str,
        lead_id: str,
        *,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[LeadDetailResponse]:
        data = LeadsClient.get(
            self._client, campaign_id, lead_id, request_options=request_options
        )
        return HttpResponse(data=data, response=self._client._last_response)

    def delete(
        self,
        campaign_id: str,
        lead_id: str,
        *,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[SuppressLeadResponse]:
        data = LeadsClient.delete(
            self._client, campaign_id, lead_id, request_options=request_options
        )
        return HttpResponse(data=data, response=self._client._last_response)


class AsyncLeadsClient(LeadsClient):
    """
    Async wrapper for LeadsClient. Mirrors the sync client's endpoints (awaitable) and, for a
    resource with sub-resources, its lazy child accessors (returning the async child clients).
    """

    @property
    def with_raw_response(self) -> "AsyncRawLeadsClient":  # type: ignore[override]
        """
        Returns an async raw-response client whose methods mirror this resource but return
        ``HttpResponse[T]`` (parsed body plus the raw status code and headers).
        """
        return AsyncRawLeadsClient(self)

    def list(  # type: ignore[override]
        self,
        campaign_id: str,
        *,
        page_size: Union[int, None] = SENTINEL,
        search: Union[str, None] = SENTINEL,
        status: Union[ListStatusQueryParameter2, None] = SENTINEL,
        disposition: Union[List[TerminalDisposition], None] = SENTINEL,
        cursor: Union[str, None] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> Awaitable[CampaignLeadsResponse]:
        """
        List the leads of an outbound campaign, one per recipient.

        Parameters
        ----------
        campaign_id : str

        page_size : typing.Optional[int]
            How many items to return at most.

        search : typing.Optional[str]
            Only leads whose ID, user ID or phone number contains this text.

        status : typing.Optional[ListStatusQueryParameter2]
            `in_progress` for leads still being called, `finished` for leads that won't be called again.

        disposition : typing.Optional[typing.Sequence[TerminalDisposition]]
            Only leads that finished in one of these ways.

        cursor : typing.Optional[str]
            Used for fetching next page. Cursor is returned in the response.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CampaignLeadsResponse
            Successful Response

        Examples
        --------
        import asyncio

        from elevenlabs import AsyncElevenLabs
        from elevenlabs.environment import ElevenLabsEnvironment
        from elevenlabs.types import ListStatusQueryParameter2

        client = AsyncElevenLabs(
            environment=ElevenLabsEnvironment.PRODUCTION,
        )


        async def main() -> None:
            await client.agents.outbound_campaigns.leads.list(
                campaign_id="campaign_id",
                page_size=100,
                search="search",
                status="in_progress",
                disposition=[
                    "campaign_ended"
                ],
                cursor="cursor",
            )


        asyncio.run(main())
        """
        return to_async(super().list)(
            campaign_id,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "page_size": page_size,
                        "search": search,
                        "status": status,
                        "disposition": disposition,
                        "cursor": cursor,
                    }.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )

    def create(  # type: ignore[override]
        self,
        campaign_id: str,
        *,
        recipients: List[SubmitCampaignRecipient],
        request_options: Optional[RequestOptions] = None,
    ) -> Awaitable[AddLeadsResponse]:
        """
        Add recipients to an outbound campaign that isn't a draft, stopping, stopped or failed. Recipients whose `id` the campaign already has are skipped, and a `completed` campaign becomes `active` again.

        Parameters
        ----------
        campaign_id : str

        recipients : typing.Sequence[SubmitCampaignRecipient]
            Who to add. A recipient whose `id` the campaign already has is skipped, so retrying a request with ids is safe. Recipients without an `id` are always added.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AddLeadsResponse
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
            await client.agents.outbound_campaigns.leads.create(
                campaign_id="campaign_id",
                recipients=[
                    {}
                ],
            )


        asyncio.run(main())
        """
        return to_async(super().create)(
            campaign_id, recipients=recipients, request_options=request_options
        )

    def get(  # type: ignore[override]
        self,
        campaign_id: str,
        lead_id: str,
        *,
        request_options: Optional[RequestOptions] = None,
    ) -> Awaitable[LeadDetailResponse]:
        """
        Get one lead of an outbound campaign.

        Parameters
        ----------
        campaign_id : str

        lead_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        LeadDetailResponse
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
            await client.agents.outbound_campaigns.leads.get(
                campaign_id="campaign_id",
                lead_id="lead_id",
            )


        asyncio.run(main())
        """
        return to_async(super().get)(
            campaign_id, lead_id, request_options=request_options
        )

    def delete(  # type: ignore[override]
        self,
        campaign_id: str,
        lead_id: str,
        *,
        request_options: Optional[RequestOptions] = None,
    ) -> Awaitable[SuppressLeadResponse]:
        """
        Remove a lead from an outbound campaign so it is never called again. Returns `202` when a call already placed may still go through.

        Parameters
        ----------
        campaign_id : str

        lead_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SuppressLeadResponse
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
            await client.agents.outbound_campaigns.leads.delete(
                campaign_id="campaign_id",
                lead_id="lead_id",
            )


        asyncio.run(main())
        """
        return to_async(super().delete)(
            campaign_id, lead_id, request_options=request_options
        )


class AsyncRawLeadsClient:
    """
    Async raw-response client for AsyncLeadsClient.
    """

    def __init__(self, client: AsyncLeadsClient):
        self._client = client
        self._client_wrapper = client._client_wrapper

    async def list(
        self,
        campaign_id: str,
        *,
        page_size: Union[int, None] = SENTINEL,
        search: Union[str, None] = SENTINEL,
        status: Union[ListStatusQueryParameter2, None] = SENTINEL,
        disposition: Union[List[TerminalDisposition], None] = SENTINEL,
        cursor: Union[str, None] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[CampaignLeadsResponse]:
        data = await AsyncLeadsClient.list(
            self._client,
            campaign_id,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "page_size": page_size,
                        "search": search,
                        "status": status,
                        "disposition": disposition,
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
        campaign_id: str,
        *,
        recipients: List[SubmitCampaignRecipient],
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[AddLeadsResponse]:
        data = await AsyncLeadsClient.create(
            self._client,
            campaign_id,
            recipients=recipients,
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)

    async def get(
        self,
        campaign_id: str,
        lead_id: str,
        *,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[LeadDetailResponse]:
        data = await AsyncLeadsClient.get(
            self._client, campaign_id, lead_id, request_options=request_options
        )
        return HttpResponse(data=data, response=self._client._last_response)

    async def delete(
        self,
        campaign_id: str,
        lead_id: str,
        *,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[SuppressLeadResponse]:
        data = await AsyncLeadsClient.delete(
            self._client, campaign_id, lead_id, request_options=request_options
        )
        return HttpResponse(data=data, response=self._client._last_response)
