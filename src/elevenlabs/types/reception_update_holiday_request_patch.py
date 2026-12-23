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


class ReceptionUpdateHolidayRequestPatch(BaseModel):
    """ReceptionUpdateHolidayRequestPatch

    :param name: Display name of the closure or time off., defaults to None
    :type name: str, optional
    :param start_date: Represents a calendar date as individual numeric components., defaults to None
    :type start_date: DateModel, optional
    :param end_date: Represents a calendar date as individual numeric components., defaults to None
    :type end_date: DateModel, optional
    :param holiday_type: Whether the entry closes the target for the whole range or replaces its working hours., defaults to None
    :type holiday_type: HolidayType, optional
    :param override_hours: Replacement working hours when holiday_type is 'override'., defaults to None
    :type override_hours: List[TimeRangeModel], optional
    :param time_off_type: What a time-off entry blocks: a staff member, an asset, or a location., defaults to None
    :type time_off_type: TimeOffType, optional
    :param resource_id: The staff member or asset ID; required when time_off_type is 'staff' or 'asset'., defaults to None
    :type resource_id: str, optional
    :param location_id: For LOCATION type: the location this closure applies to., defaults to None
    :type location_id: str, optional
    :param reason: Optional note on why the closure or time off happens, up to 500 characters., defaults to None
    :type reason: str, optional
    """

    name: Optional[str] = Field(
        default=None, description="Display name of the closure or time off."
    )
    start_date: Optional[DateModel] = Field(
        default=None,
        description="Represents a calendar date as individual numeric components.",
    )
    end_date: Optional[DateModel] = Field(
        default=None,
        description="Represents a calendar date as individual numeric components.",
    )
    holiday_type: Optional[HolidayType] = Field(
        default=None,
        description="Whether the entry closes the target for the whole range or replaces its working hours.",
    )
    override_hours: Optional[List[TimeRangeModel]] = Field(
        default=None,
        description="Replacement working hours when holiday_type is 'override'.",
    )
    time_off_type: Optional[TimeOffType] = Field(
        default=None,
        description="What a time-off entry blocks: a staff member, an asset, or a location.",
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
