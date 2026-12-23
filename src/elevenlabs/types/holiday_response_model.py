from __future__ import annotations
from typing import List
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Union
from .utils.base_model import BaseModel
from .date_model import DateModel
from .holiday_type import HolidayType
from .time_range_model import TimeRangeModel
from .time_off_type import TimeOffType


class HolidayResponseModel(BaseModel):
    """A closure or time-off entry.

    :param name: Display name of the closure or time off.
    :type name: str
    :param start_date: Represents a calendar date as individual numeric components.
    :type start_date: DateModel
    :param end_date: Represents a calendar date as individual numeric components.
    :type end_date: DateModel
    :param holiday_type: Whether the entry closes the target for the whole range or replaces its working hours., defaults to None
    :type holiday_type: HolidayType, optional
    :param override_hours: Replacement working hours when holiday_type is 'override'., defaults to None
    :type override_hours: List[TimeRangeModel], optional
    :param time_off_type: What a time-off entry blocks: a staff member, an asset, or a location.
    :type time_off_type: TimeOffType
    :param resource_id: The staff member or asset ID; required when time_off_type is 'staff' or 'asset'., defaults to None
    :type resource_id: str, optional
    :param location_id: For LOCATION type: the location this closure applies to., defaults to None
    :type location_id: str, optional
    :param reason: Optional note on why the closure or time off happens, up to 500 characters., defaults to None
    :type reason: str, optional
    :param id: The closure or time-off entry's ID.
    :type id: str
    :param created_at_unix: When the entry was created, as a Unix timestamp in seconds.
    :type created_at_unix: int
    :param updated_at_unix: When the entry was last updated, as a Unix timestamp in seconds.
    :type updated_at_unix: int
    """

    name: str = Field(description="Display name of the closure or time off.")
    start_date: DateModel = Field(
        description="Represents a calendar date as individual numeric components."
    )
    end_date: DateModel = Field(
        description="Represents a calendar date as individual numeric components."
    )
    holiday_type: Optional[HolidayType] = Field(
        default=None,
        description="Whether the entry closes the target for the whole range or replaces its working hours.",
    )
    override_hours: Optional[List[TimeRangeModel]] = Field(
        default=None,
        description="Replacement working hours when holiday_type is 'override'.",
    )
    time_off_type: TimeOffType = Field(
        description="What a time-off entry blocks: a staff member, an asset, or a location."
    )
    resource_id: Optional[str] = Field(
        default=None,
        description="The staff member or asset ID; required when time_off_type is 'staff' or 'asset'.",
    )
    location_id: Optional[str] = Field(
        default=None,
        description="For LOCATION type: the location this closure applies to.",
    )
    reason: Optional[str] = Field(
        default=None,
        description="Optional note on why the closure or time off happens, up to 500 characters.",
    )
    id: str = Field(description="The closure or time-off entry's ID.")
    created_at_unix: int = Field(
        description="When the entry was created, as a Unix timestamp in seconds."
    )
    updated_at_unix: int = Field(
        description="When the entry was last updated, as a Unix timestamp in seconds."
    )
