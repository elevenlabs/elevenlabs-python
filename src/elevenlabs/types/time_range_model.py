from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel


class TimeRangeModel(BaseModel):
    """Represents a time-of-day range (e.g., 09:00-17:00) commonly used for working hours, available hours, or recurring schedules.

    :param start_hour: Start hour (0-23)
    :type start_hour: int
    :param start_minute: Start minute (0-59)
    :type start_minute: int
    :param end_hour: End hour (0-24, where 24:00 means midnight end-of-day)
    :type end_hour: int
    :param end_minute: End minute (0-59)
    :type end_minute: int
    """

    start_hour: int = Field(description="Start hour (0-23)")
    start_minute: int = Field(description="Start minute (0-59)")
    end_hour: int = Field(
        description="End hour (0-24, where 24:00 means midnight end-of-day)"
    )
    end_minute: int = Field(description="End minute (0-59)")
