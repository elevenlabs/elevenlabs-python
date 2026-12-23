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


class BodyHandleAnOutboundCallViaExotelV1ConvaiExotelOutboundCallPost(BaseModel):
    """BodyHandleAnOutboundCallViaExotelV1ConvaiExotelOutboundCallPost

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
    """

    agent_id: str
    agent_phone_number_id: str
    to_number: str
    conversation_initiation_client_data: Optional[
        ConversationInitiationClientDataRequestInput
    ] = Field(default=None)
    telephony_call_config: Optional[TelephonyCallConfigInput] = Field(default=None)
