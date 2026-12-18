from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Union
from .utils.base_model import BaseModel


class ReceptionServiceVariant(BaseModel):
    """A variant of a service identified by its duration, with optional price override.

    :param id: Stable ID of this option; keep it when editing so bookings and promotions still match., defaults to None
    :type id: str, optional
    :param duration_minutes: How long this option takes, in minutes.
    :type duration_minutes: int
    :param price: Price of this option in the workspace's currency; null means no listed price., defaults to None
    :type price: float, optional
    :param is_active: Whether customers can book this option., defaults to None
    :type is_active: bool, optional
    """

    id: Optional[str] = Field(
        default=None,
        description="Stable ID of this option; keep it when editing so bookings and promotions still match.",
    )
    duration_minutes: int = Field(description="How long this option takes, in minutes.")
    price: Optional[float] = Field(
        default=None,
        description="Price of this option in the workspace's currency; null means no listed price.",
    )
    is_active: Optional[bool] = Field(
        default=None, description="Whether customers can book this option."
    )
