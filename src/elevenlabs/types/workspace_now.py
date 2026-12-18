from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel
from .date_model import DateModel


class WorkspaceNow(BaseModel):
    """WorkspaceNow

    :param today: Represents a calendar date as individual numeric components.
    :type today: DateModel
    :param hour: Current hour (0-23)
    :type hour: int
    :param minute: Current minute (0-59)
    :type minute: int
    :param fetched_at_ms: Unix timestamp in milliseconds when this was generated
    :type fetched_at_ms: int
    """

    today: DateModel = Field(
        description="Represents a calendar date as individual numeric components."
    )
    hour: int = Field(description="Current hour (0-23)")
    minute: int = Field(description="Current minute (0-59)")
    fetched_at_ms: int = Field(
        description="Unix timestamp in milliseconds when this was generated"
    )
