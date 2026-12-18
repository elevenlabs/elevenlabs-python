from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Union
from .utils.base_model import BaseModel
from .working_hours import WorkingHours


class ReceptionLocationRequestPatch(BaseModel):
    """ReceptionLocationRequestPatch

    :param name: name, defaults to None
    :type name: str, optional
    :param address: address, defaults to None
    :type address: str, optional
    :param notes: notes, defaults to None
    :type notes: str, optional
    :param operating_hours: Per-location operating hours. On create, omit to have the server prefill from the most recently added active location., defaults to None
    :type operating_hours: WorkingHours, optional
    :param customer_facing_name: customer_facing_name, defaults to None
    :type customer_facing_name: str, optional
    :param max_concurrent_appointments: Maximum number of appointments that may overlap at this location at a single instant. Only enforced while the booking page setting concurrent_limit_enabled is on., defaults to None
    :type max_concurrent_appointments: int, optional
    :param is_active: Whether the location is active. Inactive locations take no bookings., defaults to None
    :type is_active: bool, optional
    """

    name: Optional[str] = Field(default=None)
    address: Optional[str] = Field(default=None)
    notes: Optional[str] = Field(default=None)
    operating_hours: Optional[WorkingHours] = Field(
        default=None,
        description="Per-location operating hours. On create, omit to have the server prefill from the most recently added active location.",
    )
    customer_facing_name: Optional[str] = Field(default=None)
    max_concurrent_appointments: Optional[int] = Field(
        default=None,
        description="Maximum number of appointments that may overlap at this location at a single instant. Only enforced while the booking page setting concurrent_limit_enabled is on.",
    )
    is_active: Optional[bool] = Field(
        default=None,
        description="Whether the location is active. Inactive locations take no bookings.",
    )
