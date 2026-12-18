from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel


class DateModel(BaseModel):
    """Represents a calendar date as individual numeric components.

    :param year: Year
    :type year: int
    :param month: Month (1-12)
    :type month: int
    :param day: Day of month (1-31)
    :type day: int
    """

    year: int = Field(description="Year")
    month: int = Field(description="Month (1-12)")
    day: int = Field(description="Day of month (1-31)")
