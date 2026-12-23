from __future__ import annotations
from typing import List
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Union
from .utils.base_model import BaseModel
from .reception_group_membership import ReceptionGroupMembership
from .working_hours import WorkingHours


class ReceptionStaffResource(BaseModel):
    """Represents a staff member who can provide services.

    :param groups: Group memberships for this item. Each entry carries the group label and the item's 0-based rank within that group., defaults to None
    :type groups: List[ReceptionGroupMembership], optional
    :param ungrouped_rank: Display position among items with no group; `null` sorts last. Change it with the reorder endpoint., defaults to None
    :type ungrouped_rank: int, optional
    :param name: name
    :type name: str
    :param description: description, defaults to None
    :type description: str, optional
    :param is_active: Whether the staff member can be booked. Inactive staff keep their booking history., defaults to None
    :type is_active: bool, optional
    :param email: Email address of the staff member., defaults to None
    :type email: str, optional
    :param phone: phone, defaults to None
    :type phone: str, optional
    :param sms_notifications_opted_in: Whether this staff member currently receives SMS booking notifications. Defaults to opted out — a staff member must be explicitly opted in; flipped to False automatically when they reply STOP to the workspace number., defaults to None
    :type sms_notifications_opted_in: bool, optional
    :param photo_url: URL of a photo of the staff member., defaults to None
    :type photo_url: str, optional
    :param location_id: Location this staff member is assigned to; empty means available at all locations., defaults to None
    :type location_id: str, optional
    :param working_hours: Custom working hours for this staff member. Null means follow the assigned location's operating_hours (requires location_id)., defaults to None
    :type working_hours: WorkingHours, optional
    :param display_on_booking_page: Whether customers can see and pick this staff member by name on the booking page. False keeps them bookable, just not shown by name., defaults to None
    :type display_on_booking_page: bool, optional
    :param customer_facing_name: customer_facing_name, defaults to None
    :type customer_facing_name: str, optional
    :param id: The staff member's ID.
    :type id: str
    :param created_at_unix: Unix timestamp (seconds since epoch), defaults to None
    :type created_at_unix: int, optional
    :param updated_at_unix: Unix timestamp (seconds since epoch), defaults to None
    :type updated_at_unix: int, optional
    """

    groups: Optional[List[ReceptionGroupMembership]] = Field(
        default=None,
        description="Group memberships for this item. Each entry carries the group label and the item's 0-based rank within that group.",
    )
    ungrouped_rank: Optional[int] = Field(
        default=None,
        description="Display position among items with no group; `null` sorts last. Change it with the reorder endpoint.",
    )
    name: str
    description: Optional[str] = Field(default=None)
    is_active: Optional[bool] = Field(
        default=None,
        description="Whether the staff member can be booked. Inactive staff keep their booking history.",
    )
    email: Optional[str] = Field(
        default=None, description="Email address of the staff member."
    )
    phone: Optional[str] = Field(default=None)
    sms_notifications_opted_in: Optional[bool] = Field(
        default=None,
        description="Whether this staff member currently receives SMS booking notifications. Defaults to opted out — a staff member must be explicitly opted in; flipped to False automatically when they reply STOP to the workspace number.",
    )
    photo_url: Optional[str] = Field(
        default=None, description="URL of a photo of the staff member."
    )
    location_id: Optional[str] = Field(
        default=None,
        description="Location this staff member is assigned to; empty means available at all locations.",
    )
    working_hours: Optional[WorkingHours] = Field(
        default=None,
        description="Custom working hours for this staff member. Null means follow the assigned location's operating_hours (requires location_id).",
    )
    display_on_booking_page: Optional[bool] = Field(
        default=None,
        description="Whether customers can see and pick this staff member by name on the booking page. False keeps them bookable, just not shown by name.",
    )
    customer_facing_name: Optional[str] = Field(default=None)
    id: str = Field(description="The staff member's ID.")
    created_at_unix: Optional[int] = Field(
        default=None, description="Unix timestamp (seconds since epoch)"
    )
    updated_at_unix: Optional[int] = Field(
        default=None, description="Unix timestamp (seconds since epoch)"
    )
