from __future__ import annotations
from typing import List
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Union
from typing import Dict
from .utils.base_model import BaseModel
from .terminal_disposition import TerminalDisposition
from .flattened_config_overrides import FlattenedConfigOverrides
from .lead_delivery_view import LeadDeliveryView


class LeadDetailResponse(BaseModel):
    """LeadDetailResponse

    :param lead_id: lead_id
    :type lead_id: str
    :param recipient_id: The `id` given to this recipient when the campaign was created.
    :type recipient_id: str
    :param phone_number: The number the lead's next call dials. It changes when the lead moves on to another listed number or the contact asks to be called on a different one.
    :type phone_number: str
    :param phone_numbers: The lead's listed numbers, in calling order., defaults to None
    :type phone_numbers: List[str], optional
    :param phone_numbers_index: The position in `phone_numbers` of the number being called.
    :type phone_numbers_index: int
    :param timezone_override: The timezone the recipient's calling windows are read in; unset when the lead follows the campaign's., defaults to None
    :type timezone_override: str, optional
    :param user_id: The contact's identity: the `user_id` submitted in `conversation_initiation_client_data`, else the lead's phone number.
    :type user_id: str
    :param attempt_count: Calls placed, counted against the policy's `max_total_calls`.
    :type attempt_count: int
    :param failure_count: Failed calls to the current number; resets on a new number.
    :type failure_count: int
    :param callback_count: Callbacks the contact asked for.
    :type callback_count: int
    :param redirect_count: Times the contact asked to be called on another number.
    :type redirect_count: int
    :param do_not_call: Set when the contact asked not to be called, the lead was removed, or the campaign stopped. The lead isn't called again.
    :type do_not_call: bool
    :param terminal_disposition: Why the lead won't be called again; unset while it may be.
    :type terminal_disposition: TerminalDisposition
    :param created_at_unix: When the lead joined the campaign; unset on older leads.
    :type created_at_unix: int
    :param updated_at_unix: updated_at_unix
    :type updated_at_unix: int
    :param dynamic_variables: The dynamic variables submitted for the lead, with secrets redacted.
    :type dynamic_variables: Dict[str, Any]
    :param overrides: overrides
    :type overrides: FlattenedConfigOverrides
    :param delivery: The lead's latest message delivery; set on message campaigns., defaults to None
    :type delivery: LeadDeliveryView, optional
    """

    lead_id: str
    recipient_id: Optional[str] = Field(
        description="The `id` given to this recipient when the campaign was created."
    )
    phone_number: str = Field(
        description="The number the lead's next call dials. It changes when the lead moves on to another listed number or the contact asks to be called on a different one."
    )
    phone_numbers: Optional[List[str]] = Field(
        default=None, description="The lead's listed numbers, in calling order."
    )
    phone_numbers_index: int = Field(
        description="The position in `phone_numbers` of the number being called."
    )
    timezone_override: Optional[str] = Field(
        default=None,
        description="The timezone the recipient's calling windows are read in; unset when the lead follows the campaign's.",
    )
    user_id: str = Field(
        description="The contact's identity: the `user_id` submitted in `conversation_initiation_client_data`, else the lead's phone number."
    )
    attempt_count: int = Field(
        description="Calls placed, counted against the policy's `max_total_calls`."
    )
    failure_count: int = Field(
        description="Failed calls to the current number; resets on a new number."
    )
    callback_count: int = Field(description="Callbacks the contact asked for.")
    redirect_count: int = Field(
        description="Times the contact asked to be called on another number."
    )
    do_not_call: bool = Field(
        description="Set when the contact asked not to be called, the lead was removed, or the campaign stopped. The lead isn't called again."
    )
    terminal_disposition: TerminalDisposition = Field(
        description="Why the lead won't be called again; unset while it may be."
    )
    created_at_unix: Optional[int] = Field(
        description="When the lead joined the campaign; unset on older leads."
    )
    updated_at_unix: int
    dynamic_variables: Dict[str, Any] = Field(
        description="The dynamic variables submitted for the lead, with secrets redacted."
    )
    overrides: FlattenedConfigOverrides
    delivery: Optional[LeadDeliveryView] = Field(
        default=None,
        description="The lead's latest message delivery; set on message campaigns.",
    )
