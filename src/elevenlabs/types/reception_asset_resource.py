from __future__ import annotations
from typing import List
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Union
from .utils.base_model import BaseModel
from .reception_group_membership import ReceptionGroupMembership
from .working_hours import WorkingHours


class ReceptionAssetResource(BaseModel):
    """Represents a physical resource that can be booked (rooms, equipment, vehicles).

    :param groups: Group memberships for this item. Each entry carries the group label and the item's 0-based rank within that group., defaults to None
    :type groups: List[ReceptionGroupMembership], optional
    :param ungrouped_rank: Display position among items with no group; `null` sorts last. Change it with the reorder endpoint., defaults to None
    :type ungrouped_rank: int, optional
    :param name: name
    :type name: str
    :param description: description, defaults to None
    :type description: str, optional
    :param is_active: Whether the asset can be booked. Inactive assets keep their booking history., defaults to None
    :type is_active: bool, optional
    :param available_hours: Custom availability hours for this asset. Null means follow the assigned location's operating_hours (requires location_id)., defaults to None
    :type available_hours: WorkingHours, optional
    :param photo_url: URL of a photo of the asset., defaults to None
    :type photo_url: str, optional
    :param location_id: Location this asset belongs to; empty means available at all locations., defaults to None
    :type location_id: str, optional
    :param customer_facing_name: customer_facing_name, defaults to None
    :type customer_facing_name: str, optional
    :param id: The asset's ID.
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
        description="Whether the asset can be booked. Inactive assets keep their booking history.",
    )
    available_hours: Optional[WorkingHours] = Field(
        default=None,
        description="Custom availability hours for this asset. Null means follow the assigned location's operating_hours (requires location_id).",
    )
    photo_url: Optional[str] = Field(
        default=None, description="URL of a photo of the asset."
    )
    location_id: Optional[str] = Field(
        default=None,
        description="Location this asset belongs to; empty means available at all locations.",
    )
    customer_facing_name: Optional[str] = Field(default=None)
    id: str = Field(description="The asset's ID.")
    created_at_unix: Optional[int] = Field(
        default=None, description="Unix timestamp (seconds since epoch)"
    )
    updated_at_unix: Optional[int] = Field(
        default=None, description="Unix timestamp (seconds since epoch)"
    )
