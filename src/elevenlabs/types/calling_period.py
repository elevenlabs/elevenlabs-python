from __future__ import annotations
from typing import List
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel
from .calling_interval_policy import CallingIntervalPolicy


class CallingPeriod(BaseModel):
    """CallingPeriod

    :param weekdays: Days the intervals apply on, from `0` (Monday) to `6` (Sunday).
    :type weekdays: List[int]
    :param intervals: Windows on each of those days. They may not overlap on any day.
    :type intervals: List[CallingIntervalPolicy]
    """

    weekdays: List[int] = Field(
        description="Days the intervals apply on, from `0` (Monday) to `6` (Sunday)."
    )
    intervals: List[CallingIntervalPolicy] = Field(
        description="Windows on each of those days. They may not overlap on any day."
    )
