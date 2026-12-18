from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel


class CallingIntervalPolicy(BaseModel):
    """CallingIntervalPolicy

    :param start: Local start time, as `HH:MM`.
    :type start: str
    :param end: Local end time, as `HH:MM`; `24:00` ends at midnight.
    :type end: str
    """

    start: str = Field(description="Local start time, as `HH:MM`.")
    end: str = Field(
        description="Local end time, as `HH:MM`; `24:00` ends at midnight."
    )
