from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Union
from .utils.base_model import BaseModel
from .reception_phone_provider import ReceptionPhoneProvider
from .reception_phone_assignment_deactivation_reason import (
    ReceptionPhoneAssignmentDeactivationReason,
)
from .reception_phone_regulatory_status import ReceptionPhoneRegulatoryStatus
from .application_number_type import ApplicationNumberType


class ReceptionPhoneAssignment(BaseModel):
    """A phone number held by the workspace.

    :param phone_number: Phone number in E.164 format., defaults to None
    :type phone_number: str, optional
    :param is_byo: True when the phone is bring-your-own: registered by the workspace using their own telephony provider (Twilio credentials or SIP trunk). BYO phones are never part of the shared pool, do not count against the plan's phone number limit, and are deleted (rather than returned to the pool) on release., defaults to None
    :type is_byo: bool, optional
    :param provider: How calls to the number reach ElevenLabs: through Twilio or a SIP trunk., defaults to None
    :type provider: ReceptionPhoneProvider, optional
    :param nanp_area_code: US/Canada NANP area code (NPA) as an integer., defaults to None
    :type nanp_area_code: int, optional
    :param customer_facing_agent_id: The receptionist that answers this number. Null when the workspace holds the number but no receptionist answers it yet., defaults to None
    :type customer_facing_agent_id: str, optional
    :param deactivated_at_unix: Unix timestamp when this number was deactivated; it is released 14 days later. Null when active., defaults to None
    :type deactivated_at_unix: int, optional
    :param deactivation_reason: Why this number was deactivated. Null when active., defaults to None
    :type deactivation_reason: ReceptionPhoneAssignmentDeactivationReason, optional
    :param regulatory_status: Null for numbers that need no paperwork. `held` while the workspace's own application is under review, `approved` once it passed and the number is fully usable., defaults to None
    :type regulatory_status: ReceptionPhoneRegulatoryStatus, optional
    :param regulatory_number_type: The regulated number type this number was issued as. Null for numbers that need no paperwork., defaults to None
    :type regulatory_number_type: ApplicationNumberType, optional
    :param regulatory_country: ISO country the regulated number was issued in. Null for numbers that need no paperwork., defaults to None
    :type regulatory_country: str, optional
    :param id: The phone number assignment's ID.
    :type id: str
    :param created_at_unix: Unix timestamp (seconds since epoch), defaults to None
    :type created_at_unix: int, optional
    :param updated_at_unix: Unix timestamp (seconds since epoch), defaults to None
    :type updated_at_unix: int, optional
    :param is_active: Whether the number is active; false during the 14 days before a deactivated number is released., defaults to None
    :type is_active: bool, optional
    :param accepts_public_calls: Whether inbound calls from the public may reach the receptionist., defaults to None
    :type accepts_public_calls: bool, optional
    """

    phone_number: Optional[str] = Field(
        default=None, description="Phone number in E.164 format."
    )
    is_byo: Optional[bool] = Field(
        default=None,
        description="True when the phone is bring-your-own: registered by the workspace using their own telephony provider (Twilio credentials or SIP trunk). BYO phones are never part of the shared pool, do not count against the plan's phone number limit, and are deleted (rather than returned to the pool) on release.",
    )
    provider: Optional[ReceptionPhoneProvider] = Field(
        default=None,
        description="How calls to the number reach ElevenLabs: through Twilio or a SIP trunk.",
    )
    nanp_area_code: Optional[int] = Field(
        default=None, description="US/Canada NANP area code (NPA) as an integer."
    )
    customer_facing_agent_id: Optional[str] = Field(
        default=None,
        description="The receptionist that answers this number. Null when the workspace holds the number but no receptionist answers it yet.",
    )
    deactivated_at_unix: Optional[int] = Field(
        default=None,
        description="Unix timestamp when this number was deactivated; it is released 14 days later. Null when active.",
    )
    deactivation_reason: Optional[ReceptionPhoneAssignmentDeactivationReason] = Field(
        default=None, description="Why this number was deactivated. Null when active."
    )
    regulatory_status: Optional[ReceptionPhoneRegulatoryStatus] = Field(
        default=None,
        description="Null for numbers that need no paperwork. `held` while the workspace's own application is under review, `approved` once it passed and the number is fully usable.",
    )
    regulatory_number_type: Optional[ApplicationNumberType] = Field(
        default=None,
        description="The regulated number type this number was issued as. Null for numbers that need no paperwork.",
    )
    regulatory_country: Optional[str] = Field(
        default=None,
        description="ISO country the regulated number was issued in. Null for numbers that need no paperwork.",
    )
    id: str = Field(description="The phone number assignment's ID.")
    created_at_unix: Optional[int] = Field(
        default=None, description="Unix timestamp (seconds since epoch)"
    )
    updated_at_unix: Optional[int] = Field(
        default=None, description="Unix timestamp (seconds since epoch)"
    )
    is_active: Optional[bool] = Field(
        default=None,
        description="Whether the number is active; false during the 14 days before a deactivated number is released.",
    )
    accepts_public_calls: Optional[bool] = Field(
        default=None,
        description="Whether inbound calls from the public may reach the receptionist.",
    )
