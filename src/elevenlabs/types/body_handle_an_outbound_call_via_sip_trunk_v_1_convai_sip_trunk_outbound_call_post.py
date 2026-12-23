from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Union
from .utils.base_model import BaseModel
from .conversation_initiation_client_data_request_input import (
    ConversationInitiationClientDataRequestInput,
)
from .telephony_call_config_input import TelephonyCallConfigInput


class BodyHandleAnOutboundCallViaSipTrunkV1ConvaiSipTrunkOutboundCallPost(BaseModel):
    """BodyHandleAnOutboundCallViaSipTrunkV1ConvaiSipTrunkOutboundCallPost

    :param agent_id: agent_id
    :type agent_id: str
    :param agent_phone_number_id: agent_phone_number_id
    :type agent_phone_number_id: str
    :param to_number: to_number
    :type to_number: str
    :param conversation_initiation_client_data: conversation_initiation_client_data, defaults to None
    :type conversation_initiation_client_data: ConversationInitiationClientDataRequestInput, optional
    :param telephony_call_config: telephony_call_config, defaults to None
    :type telephony_call_config: TelephonyCallConfigInput, optional
    :param async_: Return as soon as the call is dispatched, without waiting for it to be answered. The response then carries the `conversation_id` and `sip_call_id`; busy, no-answer and errors are reported on the conversation and through the `call_initiation_failure` webhook., defaults to None
    :type async_: bool, optional
    """

    agent_id: str
    agent_phone_number_id: str
    to_number: str
    conversation_initiation_client_data: Optional[
        ConversationInitiationClientDataRequestInput
    ] = Field(default=None)
    telephony_call_config: Optional[TelephonyCallConfigInput] = Field(default=None)
    async_: Optional[bool] = Field(
        validation_alias="async",
        serialization_alias="async",
        default=None,
        description="Return as soon as the call is dispatched, without waiting for it to be answered. The response then carries the `conversation_id` and `sip_call_id`; busy, no-answer and errors are reported on the conversation and through the `call_initiation_failure` webhook.",
    )
