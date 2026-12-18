from typing import Any, Optional, cast as _typing_cast, List, Union
from ...services.utils.validator import Validator
from ...services.utils.base_service import BaseService
from ...types.utils.sentinel import SENTINEL
from ...types.utils.cast_models import cast_models
from ...types.utils.base_model import construct_lenient
from ...types.utils.base_model import build_request_model
from ...types.update_phone_numbers_response import UpdatePhoneNumbersResponse_adapter
from ...types.list_phone_numbers_response import ListPhoneNumbersResponse_adapter
from ...types.get_phone_numbers_response import GetPhoneNumbersResponse_adapter
from ...types import (
    CreatePhoneNumberResponseModel,
    CreatePhoneNumbersRequestBody,
    GetPhoneNumbersPageResponseModel,
    GetPhoneNumbersResponse,
    GetSipLogMessagesResponse,
    HttpValidationError,
    InboundSipTrunkConfigRequestModel,
    ListPhoneNumbersResponse,
    LivekitStackType,
    OutboundSipTrunkConfigRequestModel,
    PhoneNumberSortBy,
    SortDirection,
    TelephonyProvider,
    UpdatePhoneNumberRequest,
    UpdatePhoneNumbersResponse,
)
from ...net.transport.serializer import Serializer
from ...net.transport.http_response import HttpResponse
from ...net.sdk_config import should_validate_response
from ...net.sdk_config import SdkConfig
from ...net.environment.environment import ElevenLabsEnvironment
from ...core.request_options import RequestOptions
from ...services.async_.utils.to_async import to_async
from typing import Awaitable


class PhoneNumbersClient(BaseService):
    """
    Fern-style resource client for PhoneNumbersClient.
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
        self._list_v_2_config: SdkConfig = {}
        self._get_sip_messages_config: SdkConfig = {}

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

    def set_list_v_2_config(self, config: SdkConfig):
        """
        Sets method-level configuration for list_v_2.

        :param SdkConfig config: Configuration dictionary to override service-level defaults.
        :return: The service instance for method chaining.
        """
        self._list_v_2_config = config
        return self

    def set_get_sip_messages_config(self, config: SdkConfig):
        """
        Sets method-level configuration for get_sip_messages.

        :param SdkConfig config: Configuration dictionary to override service-level defaults.
        :return: The service instance for method chaining.
        """
        self._get_sip_messages_config = config
        return self

    @property
    def with_raw_response(self) -> "RawPhoneNumbersClient":
        """
        Returns a raw-response client whose methods mirror this resource but return
        ``HttpResponse[T]`` (parsed body plus the raw status code and headers) instead of
        the bare deserialized body.
        """
        return RawPhoneNumbersClient(self)

    @cast_models
    def list(
        self,
        *,
        provider: Union[TelephonyProvider, None] = SENTINEL,
        agent_id: Union[str, None] = SENTINEL,
        branch_id: Union[str, None] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> List[ListPhoneNumbersResponse]:
        """
        Retrieve all Phone Numbers

        Parameters
        ----------
        provider : typing.Optional[TelephonyProvider]
            Filter by telephony provider

        agent_id : typing.Optional[str]
            Filter by assigned agent ID

        branch_id : typing.Optional[str]
            Filter by assigned branch ID

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[ListPhoneNumbersResponse]
            Successful Response

        Examples
        --------
        from elevenlabs import ElevenLabs
        from elevenlabs.environment import ElevenLabsEnvironment
        from elevenlabs.types import TelephonyProvider

        client = ElevenLabs(
            environment=ElevenLabsEnvironment.PRODUCTION,
        )
        client.agents.phone_numbers.list(
            provider="twilio",
            agent_id="agent_id",
            branch_id="branch_id",
        )
        """

        Validator(TelephonyProvider).is_optional().is_nullable().validate(
            provider, "provider"
        )
        Validator(str).is_optional().is_nullable().validate(agent_id, "agent_id")
        Validator(str).is_optional().is_nullable().validate(branch_id, "branch_id")

        resolved_config = self._get_resolved_config(self._list_config, request_options)

        serialized_request = (
            Serializer(
                f"{self._resolve_base_url(resolved_config) or ElevenLabsEnvironment.DEFAULT.url}/v1/convai/phone-numbers",
                [],
                resolved_config,
            )
            .add_header("xi-api-key", self._global_headers.get("xi-api-key"))
            .add_query("provider", provider)
            .add_query("agent_id", agent_id)
            .add_query("branch_id", branch_id)
            .serialize()
            .set_method("GET")
        )

        response, status, _ = self.send_request(serialized_request)
        return _typing_cast(
            List[ListPhoneNumbersResponse],
            (
                [
                    ListPhoneNumbersResponse_adapter.validate_python(item)
                    for item in (response if isinstance(response, list) else [])
                ]
                if should_validate_response(resolved_config)
                else construct_lenient(
                    List[ListPhoneNumbersResponse],
                    (response if isinstance(response, list) else []),
                )
            ),
        )

    @cast_models
    def create(
        self,
        *,
        request: CreatePhoneNumbersRequestBody,
        request_options: Optional[RequestOptions] = None,
    ) -> CreatePhoneNumberResponseModel:
        """
        Import Phone Number from provider configuration (Twilio, Exotel, or SIP trunk)

        Parameters
        ----------
        request : CreatePhoneNumbersRequestBody

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CreatePhoneNumberResponseModel
            Successful Response

        Examples
        --------
        from elevenlabs import ElevenLabs
        from elevenlabs.environment import ElevenLabsEnvironment
        from elevenlabs.types import CreateTwilioPhoneNumberRequest

        client = ElevenLabs(
            environment=ElevenLabsEnvironment.PRODUCTION,
        )
        client.agents.phone_numbers.create(
            request=CreateTwilioPhoneNumberRequest(
                phone_number="phone_number",
                label="label",
                sid="sid",
                token="token"
            ),
        )
        """

        resolved_config = self._get_resolved_config(
            self._create_config, request_options
        )

        request_body = request
        Validator(CreatePhoneNumbersRequestBody).validate(request_body, "request_body")
        serialized_request = (
            Serializer(
                f"{self._resolve_base_url(resolved_config) or ElevenLabsEnvironment.DEFAULT.url}/v1/convai/phone-numbers",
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
            CreatePhoneNumberResponseModel,
            (
                None
                if response in (b"", "")
                else (
                    CreatePhoneNumberResponseModel.model_validate(response)
                    if should_validate_response(resolved_config)
                    else construct_lenient(CreatePhoneNumberResponseModel, response)
                )
            ),
        )

    @cast_models
    def get(
        self, phone_number_id: str, *, request_options: Optional[RequestOptions] = None
    ) -> GetPhoneNumbersResponse:
        """
        Retrieve Phone Number details by ID

        Parameters
        ----------
        phone_number_id : str
            The phone number ID. This is returned when a phone number is imported.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetPhoneNumbersResponse
            Successful Response

        Examples
        --------
        from elevenlabs import ElevenLabs
        from elevenlabs.environment import ElevenLabsEnvironment

        client = ElevenLabs(
            environment=ElevenLabsEnvironment.PRODUCTION,
        )
        client.agents.phone_numbers.get(
            phone_number_id="TeaqRRdTcIfIu2i7BYfT",
        )
        """

        Validator(str).validate(phone_number_id, "phone_number_id")

        resolved_config = self._get_resolved_config(self._get_config, request_options)

        serialized_request = (
            Serializer(
                f"{self._resolve_base_url(resolved_config) or ElevenLabsEnvironment.DEFAULT.url}/v1/convai/phone-numbers/{{phone_number_id}}",
                [],
                resolved_config,
            )
            .add_header("xi-api-key", self._global_headers.get("xi-api-key"))
            .add_path("phone_number_id", phone_number_id)
            .serialize()
            .set_method("GET")
        )

        response, status, _ = self.send_request(serialized_request)
        return _typing_cast(
            GetPhoneNumbersResponse,
            (
                None
                if response in (b"", "")
                else (
                    GetPhoneNumbersResponse_adapter.validate_python(response)
                    if should_validate_response(resolved_config)
                    else construct_lenient(GetPhoneNumbersResponse, response)
                )
            ),
        )

    @cast_models
    def update(
        self,
        phone_number_id: str,
        *,
        agent_id: Union[str, None] = SENTINEL,
        label: Union[str, None] = SENTINEL,
        inbound_trunk_config: Optional[InboundSipTrunkConfigRequestModel] = SENTINEL,
        outbound_trunk_config: Optional[OutboundSipTrunkConfigRequestModel] = SENTINEL,
        livekit_stack: Optional[LivekitStackType] = SENTINEL,
        store_sip_messages: Union[bool, None] = SENTINEL,
        environment: Union[str, None] = SENTINEL,
        branch_id: Union[str, None] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> UpdatePhoneNumbersResponse:
        """
        Update assigned agent of a phone number

        Parameters
        ----------
        phone_number_id : str
            The phone number ID. This is returned when a phone number is imported.

        agent_id : typing.Optional[str]

        label : typing.Optional[str]

        inbound_trunk_config : typing.Optional[InboundSipTrunkConfigRequestModel]

        outbound_trunk_config : typing.Optional[OutboundSipTrunkConfigRequestModel]

        livekit_stack : typing.Optional[LivekitStackType]

        store_sip_messages : typing.Optional[bool]

        environment : typing.Optional[str]
            Environment to use for resolving environment variables on calls to this number.

        branch_id : typing.Optional[str]
            Agent branch to use for calls to this number.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        UpdatePhoneNumbersResponse
            Successful Response

        Examples
        --------
        from elevenlabs import ElevenLabs
        from elevenlabs.environment import ElevenLabsEnvironment

        client = ElevenLabs(
            environment=ElevenLabsEnvironment.PRODUCTION,
        )
        client.agents.phone_numbers.update(
            phone_number_id="TeaqRRdTcIfIu2i7BYfT",
        )
        """

        Validator(str).validate(phone_number_id, "phone_number_id")

        resolved_config = self._get_resolved_config(
            self._update_config, request_options
        )

        request_body = build_request_model(
            UpdatePhoneNumberRequest,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "agent_id": agent_id,
                        "label": label,
                        "inbound_trunk_config": inbound_trunk_config,
                        "outbound_trunk_config": outbound_trunk_config,
                        "livekit_stack": livekit_stack,
                        "store_sip_messages": store_sip_messages,
                        "environment": environment,
                        "branch_id": branch_id,
                    }.items()
                    if v is not SENTINEL
                }
            ),
        )
        Validator(UpdatePhoneNumberRequest).validate(request_body, "request_body")
        serialized_request = (
            Serializer(
                f"{self._resolve_base_url(resolved_config) or ElevenLabsEnvironment.DEFAULT.url}/v1/convai/phone-numbers/{{phone_number_id}}",
                [],
                resolved_config,
            )
            .add_header("xi-api-key", self._global_headers.get("xi-api-key"))
            .add_path("phone_number_id", phone_number_id)
            .serialize()
            .set_method("PATCH")
            .set_body(request_body)
        )

        response, status, _ = self.send_request(serialized_request)
        return _typing_cast(
            UpdatePhoneNumbersResponse,
            (
                None
                if response in (b"", "")
                else (
                    UpdatePhoneNumbersResponse_adapter.validate_python(response)
                    if should_validate_response(resolved_config)
                    else construct_lenient(UpdatePhoneNumbersResponse, response)
                )
            ),
        )

    @cast_models
    def delete(
        self, phone_number_id: str, *, request_options: Optional[RequestOptions] = None
    ) -> Any:
        """
        Delete Phone Number by ID

        Parameters
        ----------
        phone_number_id : str
            The phone number ID. This is returned when a phone number is imported.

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
        client.agents.phone_numbers.delete(
            phone_number_id="TeaqRRdTcIfIu2i7BYfT",
        )
        """

        Validator(str).validate(phone_number_id, "phone_number_id")

        resolved_config = self._get_resolved_config(
            self._delete_config, request_options
        )

        serialized_request = (
            Serializer(
                f"{self._resolve_base_url(resolved_config) or ElevenLabsEnvironment.DEFAULT.url}/v1/convai/phone-numbers/{{phone_number_id}}",
                [],
                resolved_config,
            )
            .add_header("xi-api-key", self._global_headers.get("xi-api-key"))
            .add_path("phone_number_id", phone_number_id)
            .serialize()
            .set_method("DELETE")
        )

        response, status, _ = self.send_request(serialized_request)
        return _typing_cast(Any, response)

    @cast_models
    def list_v_2(
        self,
        *,
        page_size: Union[int, None] = SENTINEL,
        search: Union[str, None] = SENTINEL,
        label: Union[str, None] = SENTINEL,
        phone_number: Union[str, None] = SENTINEL,
        provider: Union[TelephonyProvider, None] = SENTINEL,
        supports_outbound: Union[bool, None] = SENTINEL,
        agent_id: Union[str, None] = SENTINEL,
        branch_id: Union[str, None] = SENTINEL,
        sort_by: Union[PhoneNumberSortBy, None] = SENTINEL,
        sort_direction: Union[SortDirection, None] = SENTINEL,
        cursor: Union[str, None] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> GetPhoneNumbersPageResponseModel:
        """
        Retrieve a page of Phone Numbers

        Parameters
        ----------
        page_size : typing.Optional[int]
            Number of phone numbers per page

        search : typing.Optional[str]
            Filter by phone number ID, label, or phone number. A phone number ID must match exactly; label and phone number matching is a case-insensitive substring.

        label : typing.Optional[str]
            Filter by label. Matching is a case-insensitive substring.

        phone_number : typing.Optional[str]
            Filter by phone number

        provider : typing.Optional[TelephonyProvider]
            Filter by telephony provider

        supports_outbound : typing.Optional[bool]
            Filter by whether the phone number can place outbound calls

        agent_id : typing.Optional[str]
            Filter by assigned agent ID

        branch_id : typing.Optional[str]
            Filter by assigned branch ID

        sort_by : typing.Optional[PhoneNumberSortBy]
            The field to sort the results by

        sort_direction : typing.Optional[SortDirection]
            The direction to sort the results

        cursor : typing.Optional[str]
            Used for fetching next page. Cursor is returned in the response.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetPhoneNumbersPageResponseModel
            Successful Response

        Examples
        --------
        from elevenlabs import ElevenLabs
        from elevenlabs.environment import ElevenLabsEnvironment
        from elevenlabs.types import TelephonyProvider, PhoneNumberSortBy, SortDirection

        client = ElevenLabs(
            environment=ElevenLabsEnvironment.PRODUCTION,
        )
        client.agents.phone_numbers.list_v_2(
            page_size=100,
            search="search",
            label="label",
            phone_number="phone_number",
            provider="twilio",
            supports_outbound=False,
            agent_id="agent_id",
            branch_id="branch_id",
            sort_by="label",
            sort_direction="asc",
            cursor="cursor",
        )
        """

        Validator(int).is_optional().is_nullable().validate(page_size, "page_size")
        Validator(str).is_optional().is_nullable().validate(search, "search")
        Validator(str).is_optional().is_nullable().validate(label, "label")
        Validator(str).is_optional().is_nullable().validate(
            phone_number, "phone_number"
        )
        Validator(TelephonyProvider).is_optional().is_nullable().validate(
            provider, "provider"
        )
        Validator(bool).is_optional().is_nullable().validate(
            supports_outbound, "supports_outbound"
        )
        Validator(str).is_optional().is_nullable().validate(agent_id, "agent_id")
        Validator(str).is_optional().is_nullable().validate(branch_id, "branch_id")
        Validator(PhoneNumberSortBy).is_optional().is_nullable().validate(
            sort_by, "sort_by"
        )
        Validator(SortDirection).is_optional().is_nullable().validate(
            sort_direction, "sort_direction"
        )
        Validator(str).is_optional().is_nullable().validate(cursor, "cursor")

        resolved_config = self._get_resolved_config(
            self._list_v_2_config, request_options
        )

        serialized_request = (
            Serializer(
                f"{self._resolve_base_url(resolved_config) or ElevenLabsEnvironment.DEFAULT.url}/v1/convai/v2/phone-numbers",
                [],
                resolved_config,
            )
            .add_header("xi-api-key", self._global_headers.get("xi-api-key"))
            .add_query("page_size", page_size)
            .add_query("search", search)
            .add_query("label", label)
            .add_query("phone_number", phone_number)
            .add_query("provider", provider)
            .add_query("supports_outbound", supports_outbound)
            .add_query("agent_id", agent_id)
            .add_query("branch_id", branch_id)
            .add_query("sort_by", sort_by)
            .add_query("sort_direction", sort_direction)
            .add_query("cursor", cursor)
            .serialize()
            .set_method("GET")
        )

        response, status, _ = self.send_request(serialized_request)
        return _typing_cast(
            GetPhoneNumbersPageResponseModel,
            (
                None
                if response in (b"", "")
                else (
                    GetPhoneNumbersPageResponseModel.model_validate(response)
                    if should_validate_response(resolved_config)
                    else construct_lenient(GetPhoneNumbersPageResponseModel, response)
                )
            ),
        )

    @cast_models
    def get_sip_messages(
        self,
        phone_number_id: str,
        *,
        page_size: Union[int, None] = SENTINEL,
        cursor: Union[str, None] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> GetSipLogMessagesResponse:
        """
        Get SIP messages for a phone number

        Parameters
        ----------
        phone_number_id : str
            The phone number ID. This is returned when a phone number is imported.

        page_size : typing.Optional[int]

        cursor : typing.Optional[str]
            Used for fetching next page. Cursor is returned in the response.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetSipLogMessagesResponse
            Successful Response

        Examples
        --------
        from elevenlabs import ElevenLabs
        from elevenlabs.environment import ElevenLabsEnvironment

        client = ElevenLabs(
            environment=ElevenLabsEnvironment.PRODUCTION,
        )
        client.agents.phone_numbers.get_sip_messages(
            phone_number_id="TeaqRRdTcIfIu2i7BYfT",
            page_size=20,
            cursor="cursor",
        )
        """

        Validator(str).validate(phone_number_id, "phone_number_id")
        Validator(int).is_optional().is_nullable().validate(page_size, "page_size")
        Validator(str).is_optional().is_nullable().validate(cursor, "cursor")

        resolved_config = self._get_resolved_config(
            self._get_sip_messages_config, request_options
        )

        serialized_request = (
            Serializer(
                f"{self._resolve_base_url(resolved_config) or ElevenLabsEnvironment.DEFAULT.url}/v1/convai/phone-numbers/{{phone_number_id}}/sip-messages",
                [],
                resolved_config,
            )
            .add_header("xi-api-key", self._global_headers.get("xi-api-key"))
            .add_path("phone_number_id", phone_number_id)
            .add_query("page_size", page_size)
            .add_query("cursor", cursor)
            .serialize()
            .set_method("GET")
        )

        response, status, _ = self.send_request(serialized_request)
        return _typing_cast(
            GetSipLogMessagesResponse,
            (
                None
                if response in (b"", "")
                else (
                    GetSipLogMessagesResponse.model_validate(response)
                    if should_validate_response(resolved_config)
                    else construct_lenient(GetSipLogMessagesResponse, response)
                )
            ),
        )


class RawPhoneNumbersClient:
    """
    Raw-response client for PhoneNumbersClient.

    Each method delegates to the matching :class:`PhoneNumbersClient` method and wraps the result in
    an ``HttpResponse[T]`` so callers can read ``.data`` alongside ``.status_code`` and
    ``.headers``.
    """

    def __init__(self, client: PhoneNumbersClient):
        self._client = client
        self._client_wrapper = client._client_wrapper

    def list(
        self,
        *,
        provider: Union[TelephonyProvider, None] = SENTINEL,
        agent_id: Union[str, None] = SENTINEL,
        branch_id: Union[str, None] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[List[ListPhoneNumbersResponse]]:
        data = PhoneNumbersClient.list(
            self._client,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "provider": provider,
                        "agent_id": agent_id,
                        "branch_id": branch_id,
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
        request: CreatePhoneNumbersRequestBody,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[CreatePhoneNumberResponseModel]:
        data = PhoneNumbersClient.create(
            self._client, request=request, request_options=request_options
        )
        return HttpResponse(data=data, response=self._client._last_response)

    def get(
        self, phone_number_id: str, *, request_options: Optional[RequestOptions] = None
    ) -> HttpResponse[GetPhoneNumbersResponse]:
        data = PhoneNumbersClient.get(
            self._client, phone_number_id, request_options=request_options
        )
        return HttpResponse(data=data, response=self._client._last_response)

    def update(
        self,
        phone_number_id: str,
        *,
        agent_id: Union[str, None] = SENTINEL,
        label: Union[str, None] = SENTINEL,
        inbound_trunk_config: Optional[InboundSipTrunkConfigRequestModel] = SENTINEL,
        outbound_trunk_config: Optional[OutboundSipTrunkConfigRequestModel] = SENTINEL,
        livekit_stack: Optional[LivekitStackType] = SENTINEL,
        store_sip_messages: Union[bool, None] = SENTINEL,
        environment: Union[str, None] = SENTINEL,
        branch_id: Union[str, None] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[UpdatePhoneNumbersResponse]:
        data = PhoneNumbersClient.update(
            self._client,
            phone_number_id,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "agent_id": agent_id,
                        "label": label,
                        "inbound_trunk_config": inbound_trunk_config,
                        "outbound_trunk_config": outbound_trunk_config,
                        "livekit_stack": livekit_stack,
                        "store_sip_messages": store_sip_messages,
                        "environment": environment,
                        "branch_id": branch_id,
                    }.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)

    def delete(
        self, phone_number_id: str, *, request_options: Optional[RequestOptions] = None
    ) -> HttpResponse[Any]:
        data = PhoneNumbersClient.delete(
            self._client, phone_number_id, request_options=request_options
        )
        return HttpResponse(data=data, response=self._client._last_response)

    def list_v_2(
        self,
        *,
        page_size: Union[int, None] = SENTINEL,
        search: Union[str, None] = SENTINEL,
        label: Union[str, None] = SENTINEL,
        phone_number: Union[str, None] = SENTINEL,
        provider: Union[TelephonyProvider, None] = SENTINEL,
        supports_outbound: Union[bool, None] = SENTINEL,
        agent_id: Union[str, None] = SENTINEL,
        branch_id: Union[str, None] = SENTINEL,
        sort_by: Union[PhoneNumberSortBy, None] = SENTINEL,
        sort_direction: Union[SortDirection, None] = SENTINEL,
        cursor: Union[str, None] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[GetPhoneNumbersPageResponseModel]:
        data = PhoneNumbersClient.list_v_2(
            self._client,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "page_size": page_size,
                        "search": search,
                        "label": label,
                        "phone_number": phone_number,
                        "provider": provider,
                        "supports_outbound": supports_outbound,
                        "agent_id": agent_id,
                        "branch_id": branch_id,
                        "sort_by": sort_by,
                        "sort_direction": sort_direction,
                        "cursor": cursor,
                    }.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)

    def get_sip_messages(
        self,
        phone_number_id: str,
        *,
        page_size: Union[int, None] = SENTINEL,
        cursor: Union[str, None] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[GetSipLogMessagesResponse]:
        data = PhoneNumbersClient.get_sip_messages(
            self._client,
            phone_number_id,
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


class AsyncPhoneNumbersClient(PhoneNumbersClient):
    """
    Async wrapper for PhoneNumbersClient. Mirrors the sync client's endpoints (awaitable) and, for a
    resource with sub-resources, its lazy child accessors (returning the async child clients).
    """

    @property
    def with_raw_response(self) -> "AsyncRawPhoneNumbersClient":  # type: ignore[override]
        """
        Returns an async raw-response client whose methods mirror this resource but return
        ``HttpResponse[T]`` (parsed body plus the raw status code and headers).
        """
        return AsyncRawPhoneNumbersClient(self)

    def list(  # type: ignore[override]
        self,
        *,
        provider: Union[TelephonyProvider, None] = SENTINEL,
        agent_id: Union[str, None] = SENTINEL,
        branch_id: Union[str, None] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> Awaitable[List[ListPhoneNumbersResponse]]:
        """
        Retrieve all Phone Numbers

        Parameters
        ----------
        provider : typing.Optional[TelephonyProvider]
            Filter by telephony provider

        agent_id : typing.Optional[str]
            Filter by assigned agent ID

        branch_id : typing.Optional[str]
            Filter by assigned branch ID

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[ListPhoneNumbersResponse]
            Successful Response

        Examples
        --------
        import asyncio

        from elevenlabs import AsyncElevenLabs
        from elevenlabs.environment import ElevenLabsEnvironment
        from elevenlabs.types import TelephonyProvider

        client = AsyncElevenLabs(
            environment=ElevenLabsEnvironment.PRODUCTION,
        )


        async def main() -> None:
            await client.agents.phone_numbers.list(
                provider="twilio",
                agent_id="agent_id",
                branch_id="branch_id",
            )


        asyncio.run(main())
        """
        return to_async(super().list)(
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "provider": provider,
                        "agent_id": agent_id,
                        "branch_id": branch_id,
                    }.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )

    def create(  # type: ignore[override]
        self,
        *,
        request: CreatePhoneNumbersRequestBody,
        request_options: Optional[RequestOptions] = None,
    ) -> Awaitable[CreatePhoneNumberResponseModel]:
        """
        Import Phone Number from provider configuration (Twilio, Exotel, or SIP trunk)

        Parameters
        ----------
        request : CreatePhoneNumbersRequestBody

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CreatePhoneNumberResponseModel
            Successful Response

        Examples
        --------
        import asyncio

        from elevenlabs import AsyncElevenLabs
        from elevenlabs.environment import ElevenLabsEnvironment
        from elevenlabs.types import CreateTwilioPhoneNumberRequest

        client = AsyncElevenLabs(
            environment=ElevenLabsEnvironment.PRODUCTION,
        )


        async def main() -> None:
            await client.agents.phone_numbers.create(
                request=CreateTwilioPhoneNumberRequest(
                    phone_number="phone_number",
                    label="label",
                    sid="sid",
                    token="token"
                ),
            )


        asyncio.run(main())
        """
        return to_async(super().create)(
            request=request, request_options=request_options
        )

    def get(  # type: ignore[override]
        self, phone_number_id: str, *, request_options: Optional[RequestOptions] = None
    ) -> Awaitable[GetPhoneNumbersResponse]:
        """
        Retrieve Phone Number details by ID

        Parameters
        ----------
        phone_number_id : str
            The phone number ID. This is returned when a phone number is imported.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetPhoneNumbersResponse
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
            await client.agents.phone_numbers.get(
                phone_number_id="TeaqRRdTcIfIu2i7BYfT",
            )


        asyncio.run(main())
        """
        return to_async(super().get)(phone_number_id, request_options=request_options)

    def update(  # type: ignore[override]
        self,
        phone_number_id: str,
        *,
        agent_id: Union[str, None] = SENTINEL,
        label: Union[str, None] = SENTINEL,
        inbound_trunk_config: Optional[InboundSipTrunkConfigRequestModel] = SENTINEL,
        outbound_trunk_config: Optional[OutboundSipTrunkConfigRequestModel] = SENTINEL,
        livekit_stack: Optional[LivekitStackType] = SENTINEL,
        store_sip_messages: Union[bool, None] = SENTINEL,
        environment: Union[str, None] = SENTINEL,
        branch_id: Union[str, None] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> Awaitable[UpdatePhoneNumbersResponse]:
        """
        Update assigned agent of a phone number

        Parameters
        ----------
        phone_number_id : str
            The phone number ID. This is returned when a phone number is imported.

        agent_id : typing.Optional[str]

        label : typing.Optional[str]

        inbound_trunk_config : typing.Optional[InboundSipTrunkConfigRequestModel]

        outbound_trunk_config : typing.Optional[OutboundSipTrunkConfigRequestModel]

        livekit_stack : typing.Optional[LivekitStackType]

        store_sip_messages : typing.Optional[bool]

        environment : typing.Optional[str]
            Environment to use for resolving environment variables on calls to this number.

        branch_id : typing.Optional[str]
            Agent branch to use for calls to this number.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        UpdatePhoneNumbersResponse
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
            await client.agents.phone_numbers.update(
                phone_number_id="TeaqRRdTcIfIu2i7BYfT",
            )


        asyncio.run(main())
        """
        return to_async(super().update)(
            phone_number_id,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "agent_id": agent_id,
                        "label": label,
                        "inbound_trunk_config": inbound_trunk_config,
                        "outbound_trunk_config": outbound_trunk_config,
                        "livekit_stack": livekit_stack,
                        "store_sip_messages": store_sip_messages,
                        "environment": environment,
                        "branch_id": branch_id,
                    }.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )

    def delete(  # type: ignore[override]
        self, phone_number_id: str, *, request_options: Optional[RequestOptions] = None
    ) -> Awaitable[Any]:
        """
        Delete Phone Number by ID

        Parameters
        ----------
        phone_number_id : str
            The phone number ID. This is returned when a phone number is imported.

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
            await client.agents.phone_numbers.delete(
                phone_number_id="TeaqRRdTcIfIu2i7BYfT",
            )


        asyncio.run(main())
        """
        return to_async(super().delete)(
            phone_number_id, request_options=request_options
        )

    def list_v_2(  # type: ignore[override]
        self,
        *,
        page_size: Union[int, None] = SENTINEL,
        search: Union[str, None] = SENTINEL,
        label: Union[str, None] = SENTINEL,
        phone_number: Union[str, None] = SENTINEL,
        provider: Union[TelephonyProvider, None] = SENTINEL,
        supports_outbound: Union[bool, None] = SENTINEL,
        agent_id: Union[str, None] = SENTINEL,
        branch_id: Union[str, None] = SENTINEL,
        sort_by: Union[PhoneNumberSortBy, None] = SENTINEL,
        sort_direction: Union[SortDirection, None] = SENTINEL,
        cursor: Union[str, None] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> Awaitable[GetPhoneNumbersPageResponseModel]:
        """
        Retrieve a page of Phone Numbers

        Parameters
        ----------
        page_size : typing.Optional[int]
            Number of phone numbers per page

        search : typing.Optional[str]
            Filter by phone number ID, label, or phone number. A phone number ID must match exactly; label and phone number matching is a case-insensitive substring.

        label : typing.Optional[str]
            Filter by label. Matching is a case-insensitive substring.

        phone_number : typing.Optional[str]
            Filter by phone number

        provider : typing.Optional[TelephonyProvider]
            Filter by telephony provider

        supports_outbound : typing.Optional[bool]
            Filter by whether the phone number can place outbound calls

        agent_id : typing.Optional[str]
            Filter by assigned agent ID

        branch_id : typing.Optional[str]
            Filter by assigned branch ID

        sort_by : typing.Optional[PhoneNumberSortBy]
            The field to sort the results by

        sort_direction : typing.Optional[SortDirection]
            The direction to sort the results

        cursor : typing.Optional[str]
            Used for fetching next page. Cursor is returned in the response.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetPhoneNumbersPageResponseModel
            Successful Response

        Examples
        --------
        import asyncio

        from elevenlabs import AsyncElevenLabs
        from elevenlabs.environment import ElevenLabsEnvironment
        from elevenlabs.types import TelephonyProvider, PhoneNumberSortBy, SortDirection

        client = AsyncElevenLabs(
            environment=ElevenLabsEnvironment.PRODUCTION,
        )


        async def main() -> None:
            await client.agents.phone_numbers.list_v_2(
                page_size=100,
                search="search",
                label="label",
                phone_number="phone_number",
                provider="twilio",
                supports_outbound=False,
                agent_id="agent_id",
                branch_id="branch_id",
                sort_by="label",
                sort_direction="asc",
                cursor="cursor",
            )


        asyncio.run(main())
        """
        return to_async(super().list_v_2)(
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "page_size": page_size,
                        "search": search,
                        "label": label,
                        "phone_number": phone_number,
                        "provider": provider,
                        "supports_outbound": supports_outbound,
                        "agent_id": agent_id,
                        "branch_id": branch_id,
                        "sort_by": sort_by,
                        "sort_direction": sort_direction,
                        "cursor": cursor,
                    }.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )

    def get_sip_messages(  # type: ignore[override]
        self,
        phone_number_id: str,
        *,
        page_size: Union[int, None] = SENTINEL,
        cursor: Union[str, None] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> Awaitable[GetSipLogMessagesResponse]:
        """
        Get SIP messages for a phone number

        Parameters
        ----------
        phone_number_id : str
            The phone number ID. This is returned when a phone number is imported.

        page_size : typing.Optional[int]

        cursor : typing.Optional[str]
            Used for fetching next page. Cursor is returned in the response.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetSipLogMessagesResponse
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
            await client.agents.phone_numbers.get_sip_messages(
                phone_number_id="TeaqRRdTcIfIu2i7BYfT",
                page_size=20,
                cursor="cursor",
            )


        asyncio.run(main())
        """
        return to_async(super().get_sip_messages)(
            phone_number_id,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {"page_size": page_size, "cursor": cursor}.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )


class AsyncRawPhoneNumbersClient:
    """
    Async raw-response client for AsyncPhoneNumbersClient.
    """

    def __init__(self, client: AsyncPhoneNumbersClient):
        self._client = client
        self._client_wrapper = client._client_wrapper

    async def list(
        self,
        *,
        provider: Union[TelephonyProvider, None] = SENTINEL,
        agent_id: Union[str, None] = SENTINEL,
        branch_id: Union[str, None] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[List[ListPhoneNumbersResponse]]:
        data = await AsyncPhoneNumbersClient.list(
            self._client,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "provider": provider,
                        "agent_id": agent_id,
                        "branch_id": branch_id,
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
        request: CreatePhoneNumbersRequestBody,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[CreatePhoneNumberResponseModel]:
        data = await AsyncPhoneNumbersClient.create(
            self._client, request=request, request_options=request_options
        )
        return HttpResponse(data=data, response=self._client._last_response)

    async def get(
        self, phone_number_id: str, *, request_options: Optional[RequestOptions] = None
    ) -> HttpResponse[GetPhoneNumbersResponse]:
        data = await AsyncPhoneNumbersClient.get(
            self._client, phone_number_id, request_options=request_options
        )
        return HttpResponse(data=data, response=self._client._last_response)

    async def update(
        self,
        phone_number_id: str,
        *,
        agent_id: Union[str, None] = SENTINEL,
        label: Union[str, None] = SENTINEL,
        inbound_trunk_config: Optional[InboundSipTrunkConfigRequestModel] = SENTINEL,
        outbound_trunk_config: Optional[OutboundSipTrunkConfigRequestModel] = SENTINEL,
        livekit_stack: Optional[LivekitStackType] = SENTINEL,
        store_sip_messages: Union[bool, None] = SENTINEL,
        environment: Union[str, None] = SENTINEL,
        branch_id: Union[str, None] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[UpdatePhoneNumbersResponse]:
        data = await AsyncPhoneNumbersClient.update(
            self._client,
            phone_number_id,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "agent_id": agent_id,
                        "label": label,
                        "inbound_trunk_config": inbound_trunk_config,
                        "outbound_trunk_config": outbound_trunk_config,
                        "livekit_stack": livekit_stack,
                        "store_sip_messages": store_sip_messages,
                        "environment": environment,
                        "branch_id": branch_id,
                    }.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)

    async def delete(
        self, phone_number_id: str, *, request_options: Optional[RequestOptions] = None
    ) -> HttpResponse[Any]:
        data = await AsyncPhoneNumbersClient.delete(
            self._client, phone_number_id, request_options=request_options
        )
        return HttpResponse(data=data, response=self._client._last_response)

    async def list_v_2(
        self,
        *,
        page_size: Union[int, None] = SENTINEL,
        search: Union[str, None] = SENTINEL,
        label: Union[str, None] = SENTINEL,
        phone_number: Union[str, None] = SENTINEL,
        provider: Union[TelephonyProvider, None] = SENTINEL,
        supports_outbound: Union[bool, None] = SENTINEL,
        agent_id: Union[str, None] = SENTINEL,
        branch_id: Union[str, None] = SENTINEL,
        sort_by: Union[PhoneNumberSortBy, None] = SENTINEL,
        sort_direction: Union[SortDirection, None] = SENTINEL,
        cursor: Union[str, None] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[GetPhoneNumbersPageResponseModel]:
        data = await AsyncPhoneNumbersClient.list_v_2(
            self._client,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "page_size": page_size,
                        "search": search,
                        "label": label,
                        "phone_number": phone_number,
                        "provider": provider,
                        "supports_outbound": supports_outbound,
                        "agent_id": agent_id,
                        "branch_id": branch_id,
                        "sort_by": sort_by,
                        "sort_direction": sort_direction,
                        "cursor": cursor,
                    }.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)

    async def get_sip_messages(
        self,
        phone_number_id: str,
        *,
        page_size: Union[int, None] = SENTINEL,
        cursor: Union[str, None] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[GetSipLogMessagesResponse]:
        data = await AsyncPhoneNumbersClient.get_sip_messages(
            self._client,
            phone_number_id,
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
