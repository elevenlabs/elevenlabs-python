from __future__ import annotations
from typing import List
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Union
from .utils.base_model import BaseModel
from .conversation_initiation_client_data_request_input import (
    ConversationInitiationClientDataRequestInput,
)


class SubmitCampaignRecipient(BaseModel):
    """SubmitCampaignRecipient

    :param phone_number: The number to call, in E.164 format such as `+14155550100`., defaults to None
    :type phone_number: str, optional
    :param phone_numbers: More numbers to call, in order after `phone_number`. The lead moves on to the next one when calls to its current number keep failing., defaults to None
    :type phone_numbers: List[str], optional
    :param whatsapp_user_id: The contact's WhatsApp user ID. WhatsApp campaigns use it instead of the phone numbers., defaults to None
    :type whatsapp_user_id: str, optional
    :param id: Your identifier for the recipient, returned as its lead's `recipient_id`., defaults to None
    :type id: str, optional
    :param timezone_override: IANA timezone to read the calling windows and callback times in for this recipient, overriding the campaign's., defaults to None
    :type timezone_override: str, optional
    :param conversation_initiation_client_data: Dynamic variables and overrides for this recipient's calls., defaults to None
    :type conversation_initiation_client_data: ConversationInitiationClientDataRequestInput, optional
    """

    phone_number: Optional[str] = Field(
        default=None,
        description="The number to call, in E.164 format such as `+14155550100`.",
    )
    phone_numbers: Optional[List[str]] = Field(
        default=None,
        description="More numbers to call, in order after `phone_number`. The lead moves on to the next one when calls to its current number keep failing.",
    )
    whatsapp_user_id: Optional[str] = Field(
        default=None,
        description="The contact's WhatsApp user ID. WhatsApp campaigns use it instead of the phone numbers.",
    )
    id: Optional[str] = Field(
        default=None,
        description="Your identifier for the recipient, returned as its lead's `recipient_id`.",
    )
    timezone_override: Optional[str] = Field(
        default=None,
        description="IANA timezone to read the calling windows and callback times in for this recipient, overriding the campaign's.",
    )
    conversation_initiation_client_data: Optional[
        ConversationInitiationClientDataRequestInput
    ] = Field(
        default=None,
        description="Dynamic variables and overrides for this recipient's calls.",
    )
