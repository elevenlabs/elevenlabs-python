from __future__ import annotations
import typing
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Union
from .utils.base_model import BaseModel
from .whats_app_recipient import WhatsAppRecipient
from .whats_app_call_permission_request import WhatsAppCallPermissionRequest
from .call_result import CallResult
from .whats_app_opening_message import WhatsAppOpeningMessage

WhatsAppConversationInfoDirection = typing.Union[
    typing.Literal["inbound", "outbound", "unknown"], typing.Any
]


class WhatsAppConversationInfo(BaseModel):
    """WhatsAppConversationInfo

    :param direction: direction, defaults to None
    :type direction: WhatsAppConversationInfoDirection, optional
    :param whatsapp_phone_number_id: whatsapp_phone_number_id, defaults to None
    :type whatsapp_phone_number_id: str, optional
    :param whatsapp_user_id: whatsapp_user_id
    :type whatsapp_user_id: str
    :param awaiting_first_user_message: awaiting_first_user_message, defaults to None
    :type awaiting_first_user_message: bool, optional
    :param recipient: recipient, defaults to None
    :type recipient: WhatsAppRecipient, optional
    :param call_permission_request: call_permission_request, defaults to None
    :type call_permission_request: WhatsAppCallPermissionRequest, optional
    :param call_result: call_result, defaults to None
    :type call_result: CallResult, optional
    :param opening_message: opening_message, defaults to None
    :type opening_message: WhatsAppOpeningMessage, optional
    :param customer_phone_number: The customer's phone number in E.164. Null when WhatsApp identifies them only by a business-scoped user ID (username), or when the conversation is redacted., defaults to None
    :type customer_phone_number: str, optional
    """

    direction: Optional[WhatsAppConversationInfoDirection] = Field(default=None)
    whatsapp_phone_number_id: Optional[str] = Field(default=None)
    whatsapp_user_id: str
    awaiting_first_user_message: Optional[bool] = Field(default=None)
    recipient: Optional[WhatsAppRecipient] = Field(default=None)
    call_permission_request: Optional[WhatsAppCallPermissionRequest] = Field(
        default=None
    )
    call_result: Optional[CallResult] = Field(default=None)
    opening_message: Optional[WhatsAppOpeningMessage] = Field(default=None)
    customer_phone_number: Optional[str] = Field(
        default=None,
        description="The customer's phone number in E.164. Null when WhatsApp identifies them only by a business-scoped user ID (username), or when the conversation is redacted.",
    )
