from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel


class ReceptionUpdateProductStockRequest(BaseModel):
    """ReceptionUpdateProductStockRequest

    :param location_id: Location whose count is set.
    :type location_id: str
    :param on_hand: The new on-hand quantity.
    :type on_hand: int
    :param expected_on_hand: On-hand value the caller last saw. The write is rejected with a 409 if it no longer matches, so a sale made while the caller was editing is never overwritten.
    :type expected_on_hand: int
    """

    location_id: str = Field(description="Location whose count is set.")
    on_hand: int = Field(description="The new on-hand quantity.")
    expected_on_hand: int = Field(
        description="On-hand value the caller last saw. The write is rejected with a 409 if it no longer matches, so a sale made while the caller was editing is never overwritten."
    )
