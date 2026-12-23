from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Union
from .utils.base_model import BaseModel
from .working_hours import WorkingHours
from .reception_location_deactivation_reason import ReceptionLocationDeactivationReason


class ReceptionLocationResponse(BaseModel):
    """A business location.

    :param name: name
    :type name: str
    :param address: address, defaults to None
    :type address: str, optional
    :param notes: notes, defaults to None
    :type notes: str, optional
    :param operating_hours: operating_hours, defaults to None
    :type operating_hours: WorkingHours, optional
    :param customer_facing_name: customer_facing_name, defaults to None
    :type customer_facing_name: str, optional
    :param max_concurrent_appointments: Maximum number of appointments that may overlap at this location at a single instant. Only enforced while the booking page setting concurrent_limit_enabled is on., defaults to None
    :type max_concurrent_appointments: int, optional
    :param id: The location's ID.
    :type id: str
    :param deactivated_at_unix: Unix timestamp when this location was deactivated. None when active., defaults to None
    :type deactivated_at_unix: int, optional
    :param deactivation_reason: Why this location was deactivated. None when active., defaults to None
    :type deactivation_reason: ReceptionLocationDeactivationReason, optional
    :param is_active: Whether the location is active. Inactive locations take no bookings., defaults to None
    :type is_active: bool, optional
    """

    name: str
    address: Optional[str] = Field(default=None)
    notes: Optional[str] = Field(default=None)
    operating_hours: Optional[WorkingHours] = Field(default=None)
    customer_facing_name: Optional[str] = Field(default=None)
    max_concurrent_appointments: Optional[int] = Field(
        default=None,
        description="Maximum number of appointments that may overlap at this location at a single instant. Only enforced while the booking page setting concurrent_limit_enabled is on.",
    )
    id: str = Field(description="The location's ID.")
    deactivated_at_unix: Optional[int] = Field(
        default=None,
        description="Unix timestamp when this location was deactivated. None when active.",
    )
    deactivation_reason: Optional[ReceptionLocationDeactivationReason] = Field(
        default=None, description="Why this location was deactivated. None when active."
    )
    is_active: Optional[bool] = Field(
        default=None,
        description="Whether the location is active. Inactive locations take no bookings.",
    )
