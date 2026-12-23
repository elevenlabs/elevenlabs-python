from __future__ import annotations
from typing import List
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel
from .calling_interval_policy import CallingIntervalPolicy


class CallingPeriodPolicy(BaseModel):
    """CallingPeriodPolicy

    :param weekdays: weekdays
    :type weekdays: List[int]
    :param intervals: Windows on each of those days. They may not overlap on any day.
    :type intervals: List[CallingIntervalPolicy]
    """

    weekdays: List[int]
    intervals: List[CallingIntervalPolicy] = Field(
        description="Windows on each of those days. They may not overlap on any day."
    )
