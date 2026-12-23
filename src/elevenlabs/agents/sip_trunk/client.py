from typing import Any, Optional, cast as _typing_cast, Union
from ...services.utils.validator import Validator
from ...services.utils.base_service import BaseService
from ...types.utils.sentinel import SENTINEL
from ...types.utils.cast_models import cast_models
from ...types.utils.base_model import construct_lenient
from ...types.utils.base_model import build_request_model
from ...types import (
    BodyHandleAnOutboundCallViaSipTrunkV1ConvaiSipTrunkOutboundCallPost,
    ConversationInitiationClientDataRequestInput,
    HttpValidationError,
    SipTrunkOutboundCallResponse,
    TelephonyCallConfigInput,
)
from ...net.transport.serializer import Serializer
from ...net.transport.http_response import HttpResponse
from ...net.sdk_config import should_validate_response
from ...net.sdk_config import SdkConfig
from ...net.environment.environment import ElevenLabsEnvironment
from ...core.request_options import RequestOptions
from ...services.async_.utils.to_async import to_async
from typing import Awaitable


class SipTrunkClient(BaseService):
    """
    Fern-style resource client for SipTrunkClient.
    Exposes this resource's endpoints and, when the resource has sub-resources, lazy
    accessors to its child clients (`client.<parent>.<child>.method(...)`).
    Inherits authentication, base-url and request handling from BaseService.
    """

    def __init__(self, *args, **kwargs):
        """Initialize the resource client, its child clients and method-level configs."""
        super().__init__(*args, **kwargs)
        self._raw_client = self.with_raw_response
        self._outbound_call_config: SdkConfig = {}

    def set_outbound_call_config(self, config: SdkConfig):
        """
        Sets method-level configuration for outbound_call.

        :param SdkConfig config: Configuration dictionary to override service-level defaults.
        :return: The service instance for method chaining.
        """
        self._outbound_call_config = config
        return self

    @property
    def with_raw_response(self) -> "RawSipTrunkClient":
        """
        Returns a raw-response client whose methods mirror this resource but return
        ``HttpResponse[T]`` (parsed body plus the raw status code and headers) instead of
        the bare deserialized body.
        """
        return RawSipTrunkClient(self)

    @cast_models
    def outbound_call(
        self,
        *,
        agent_id: str,
        agent_phone_number_id: str,
        to_number: str,
        conversation_initiation_client_data: Optional[
            ConversationInitiationClientDataRequestInput
        ] = SENTINEL,
        telephony_call_config: Optional[TelephonyCallConfigInput] = SENTINEL,
        async_: Optional[bool] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> SipTrunkOutboundCallResponse:
        """
        Handle an outbound call via SIP trunk

        Parameters
        ----------
        agent_id : str

        agent_phone_number_id : str

        to_number : str

        conversation_initiation_client_data : typing.Optional[ConversationInitiationClientDataRequestInput]

        telephony_call_config : typing.Optional[TelephonyCallConfigInput]

        async_ : typing.Optional[bool]
            Return as soon as the call is dispatched, without waiting for it to be answered. The response then carries the `conversation_id` and `sip_call_id`; busy, no-answer and errors are reported on the conversation and through the `call_initiation_failure` webhook.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SipTrunkOutboundCallResponse
            Successful Response

        Examples
        --------
        from elevenlabs import ElevenLabs
        from elevenlabs.environment import ElevenLabsEnvironment

        client = ElevenLabs(
            environment=ElevenLabsEnvironment.PRODUCTION,
        )
        client.agents.sip_trunk.outbound_call(
            agent_id="agent_id",
            agent_phone_number_id="agent_phone_number_id",
            to_number="to_number",
        )
        """

        resolved_config = self._get_resolved_config(
            self._outbound_call_config, request_options
        )

        request_body = build_request_model(
            BodyHandleAnOutboundCallViaSipTrunkV1ConvaiSipTrunkOutboundCallPost,
            agent_id=agent_id,
            agent_phone_number_id=agent_phone_number_id,
            to_number=to_number,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "conversation_initiation_client_data": conversation_initiation_client_data,
                        "telephony_call_config": telephony_call_config,
                        "async_": async_,
                    }.items()
                    if v is not SENTINEL
                }
            ),
        )
        Validator(
            BodyHandleAnOutboundCallViaSipTrunkV1ConvaiSipTrunkOutboundCallPost
        ).validate(request_body, "request_body")
        serialized_request = (
            Serializer(
                f"{self._resolve_base_url(resolved_config) or ElevenLabsEnvironment.DEFAULT.url}/v1/convai/sip-trunk/outbound-call",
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
            SipTrunkOutboundCallResponse,
            (
                None
                if response in (b"", "")
                else (
                    SipTrunkOutboundCallResponse.model_validate(response)
                    if should_validate_response(resolved_config)
                    else construct_lenient(SipTrunkOutboundCallResponse, response)
                )
            ),
        )


class RawSipTrunkClient:
    """
    Raw-response client for SipTrunkClient.

    Each method delegates to the matching :class:`SipTrunkClient` method and wraps the result in
    an ``HttpResponse[T]`` so callers can read ``.data`` alongside ``.status_code`` and
    ``.headers``.
    """

    def __init__(self, client: SipTrunkClient):
        self._client = client
        self._client_wrapper = client._client_wrapper

    def outbound_call(
        self,
        *,
        agent_id: str,
        agent_phone_number_id: str,
        to_number: str,
        conversation_initiation_client_data: Optional[
            ConversationInitiationClientDataRequestInput
        ] = SENTINEL,
        telephony_call_config: Optional[TelephonyCallConfigInput] = SENTINEL,
        async_: Optional[bool] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[SipTrunkOutboundCallResponse]:
        data = SipTrunkClient.outbound_call(
            self._client,
            agent_id=agent_id,
            agent_phone_number_id=agent_phone_number_id,
            to_number=to_number,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "conversation_initiation_client_data": conversation_initiation_client_data,
                        "telephony_call_config": telephony_call_config,
                        "async_": async_,
                    }.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)


class AsyncSipTrunkClient(SipTrunkClient):
    """
    Async wrapper for SipTrunkClient. Mirrors the sync client's endpoints (awaitable) and, for a
    resource with sub-resources, its lazy child accessors (returning the async child clients).
    """

    @property
    def with_raw_response(self) -> "AsyncRawSipTrunkClient":  # type: ignore[override]
        """
        Returns an async raw-response client whose methods mirror this resource but return
        ``HttpResponse[T]`` (parsed body plus the raw status code and headers).
        """
        return AsyncRawSipTrunkClient(self)

    def outbound_call(  # type: ignore[override]
        self,
        *,
        agent_id: str,
        agent_phone_number_id: str,
        to_number: str,
        conversation_initiation_client_data: Optional[
            ConversationInitiationClientDataRequestInput
        ] = SENTINEL,
        telephony_call_config: Optional[TelephonyCallConfigInput] = SENTINEL,
        async_: Optional[bool] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> Awaitable[SipTrunkOutboundCallResponse]:
        """
        Handle an outbound call via SIP trunk

        Parameters
        ----------
        agent_id : str

        agent_phone_number_id : str

        to_number : str

        conversation_initiation_client_data : typing.Optional[ConversationInitiationClientDataRequestInput]

        telephony_call_config : typing.Optional[TelephonyCallConfigInput]

        async_ : typing.Optional[bool]
            Return as soon as the call is dispatched, without waiting for it to be answered. The response then carries the `conversation_id` and `sip_call_id`; busy, no-answer and errors are reported on the conversation and through the `call_initiation_failure` webhook.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SipTrunkOutboundCallResponse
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
            await client.agents.sip_trunk.outbound_call(
                agent_id="agent_id",
                agent_phone_number_id="agent_phone_number_id",
                to_number="to_number",
            )


        asyncio.run(main())
        """
        return to_async(super().outbound_call)(
            agent_id=agent_id,
            agent_phone_number_id=agent_phone_number_id,
            to_number=to_number,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "conversation_initiation_client_data": conversation_initiation_client_data,
                        "telephony_call_config": telephony_call_config,
                        "async_": async_,
                    }.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )


class AsyncRawSipTrunkClient:
    """
    Async raw-response client for AsyncSipTrunkClient.
    """

    def __init__(self, client: AsyncSipTrunkClient):
        self._client = client
        self._client_wrapper = client._client_wrapper

    async def outbound_call(
        self,
        *,
        agent_id: str,
        agent_phone_number_id: str,
        to_number: str,
        conversation_initiation_client_data: Optional[
            ConversationInitiationClientDataRequestInput
        ] = SENTINEL,
        telephony_call_config: Optional[TelephonyCallConfigInput] = SENTINEL,
        async_: Optional[bool] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[SipTrunkOutboundCallResponse]:
        data = await AsyncSipTrunkClient.outbound_call(
            self._client,
            agent_id=agent_id,
            agent_phone_number_id=agent_phone_number_id,
            to_number=to_number,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "conversation_initiation_client_data": conversation_initiation_client_data,
                        "telephony_call_config": telephony_call_config,
                        "async_": async_,
                    }.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)
