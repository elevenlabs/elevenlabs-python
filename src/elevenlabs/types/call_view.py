from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Union
from typing import Dict
from .utils.base_model import BaseModel
from .campaign_conversation_type import CampaignConversationType
from .call_status import CallStatus
from .batch_call_recipient_status import BatchCallRecipientStatus
from .call_result import CallResult
from .decision_disposition import DecisionDisposition
from .lead_delivery_view import LeadDeliveryView


class CallView(BaseModel):
    """CallView

    :param intent_id: intent_id
    :type intent_id: str
    :param lead_id: lead_id
    :type lead_id: str
    :param intent_type: intent_type
    :type intent_type: CampaignConversationType
    :param cold_attempt: `1` for the first call and `+1` per retry of it; unset for callbacks, redirects and their retries.
    :type cold_attempt: int
    :param status: status
    :type status: CallStatus
    :param phone_number: phone_number
    :type phone_number: str
    :param scheduled_time_unix: When the call is due to be placed.
    :type scheduled_time_unix: int
    :param conversation_id: conversation_id
    :type conversation_id: str
    :param outcome: The call's final dialing status, set once it ends.
    :type outcome: BatchCallRecipientStatus
    :param call_result: How the call ended.
    :type call_result: CallResult
    :param outcome_at_unix: When the call ended.
    :type outcome_at_unix: int
    :param decision_disposition: What the campaign did after the call, such as queue a retry or a callback, or finish the lead.
    :type decision_disposition: DecisionDisposition
    :param collected_dynamic_variables: Data collection results this call copied into the lead's dynamic variables for later calls, with secrets redacted., defaults to None
    :type collected_dynamic_variables: Dict[str, Any], optional
    :param delivery: The message's delivery; set on message campaigns., defaults to None
    :type delivery: LeadDeliveryView, optional
    """

    intent_id: str
    lead_id: str
    intent_type: CampaignConversationType
    cold_attempt: Optional[int] = Field(
        description="`1` for the first call and `+1` per retry of it; unset for callbacks, redirects and their retries."
    )
    status: CallStatus
    phone_number: str
    scheduled_time_unix: int = Field(description="When the call is due to be placed.")
    conversation_id: Optional[str]
    outcome: BatchCallRecipientStatus = Field(
        description="The call's final dialing status, set once it ends."
    )
    call_result: CallResult = Field(description="How the call ended.")
    outcome_at_unix: Optional[int] = Field(description="When the call ended.")
    decision_disposition: Optional[DecisionDisposition] = Field(
        description="What the campaign did after the call, such as queue a retry or a callback, or finish the lead."
    )
    collected_dynamic_variables: Optional[Dict[str, Any]] = Field(
        default=None,
        description="Data collection results this call copied into the lead's dynamic variables for later calls, with secrets redacted.",
    )
    delivery: Optional[LeadDeliveryView] = Field(
        default=None, description="The message's delivery; set on message campaigns."
    )
