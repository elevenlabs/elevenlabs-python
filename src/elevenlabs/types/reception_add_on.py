from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel


class ReceptionAddOn(BaseModel):
    """A standalone add-on that can be tacked onto a service or rental booking. An add-on is a small, free-form extra (e.g. "Hot towel", "Valet parking") that extends the parent booking's duration and total price without creating a separate calendar event.

    :param id: Stable identifier used by booking requests and calendar snapshots. Survives name/price edits, so rebooking and reporting stay consistent., defaults to None
    :type id: str, optional
    :param name: name
    :type name: str
    :param description: description, defaults to None
    :type description: str, optional
    :param add_duration_minutes: Minutes added to the parent booking when this add-on is selected., defaults to None
    :type add_duration_minutes: int, optional
    :param add_price: Amount added to the parent booking's total when this add-on is selected., defaults to None
    :type add_price: float, optional
    """

    id: Optional[str] = Field(
        default=None,
        description="Stable identifier used by booking requests and calendar snapshots. Survives name/price edits, so rebooking and reporting stay consistent.",
    )
    name: str
    description: Optional[str] = Field(default=None)
    add_duration_minutes: Optional[int] = Field(
        default=None,
        description="Minutes added to the parent booking when this add-on is selected.",
    )
    add_price: Optional[float] = Field(
        default=None,
        description="Amount added to the parent booking's total when this add-on is selected.",
    )
