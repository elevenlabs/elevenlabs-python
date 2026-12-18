from __future__ import annotations
from typing import List
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Union
from .utils.base_model import BaseModel
from .calling_interval_policy import CallingIntervalPolicy


class DateOverride(BaseModel):
    """DateOverride

    :param start_date: First local date the override applies on.
    :type start_date: str
    :param end_date: Last local date the override applies on, inclusive.
    :type end_date: str
    :param intervals: Calling windows on every day from `start_date` to `end_date`, replacing the weekly ones. Empty means no calls on those days., defaults to None
    :type intervals: List[CallingIntervalPolicy], optional
    :param name: What the override is for, such as `Christmas`., defaults to None
    :type name: str, optional
    """

    start_date: str = Field(description="First local date the override applies on.")
    end_date: str = Field(
        description="Last local date the override applies on, inclusive."
    )
    intervals: Optional[List[CallingIntervalPolicy]] = Field(
        default=None,
        description="Calling windows on every day from `start_date` to `end_date`, replacing the weekly ones. Empty means no calls on those days.",
    )
    name: Optional[str] = Field(
        default=None, description="What the override is for, such as `Christmas`."
    )
