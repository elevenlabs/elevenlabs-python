from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel


class ReceptionAdjustProductStockRequest(BaseModel):
    """ReceptionAdjustProductStockRequest

    :param location_id: Location whose count changes.
    :type location_id: str
    :param delta: Signed change to apply to on-hand. Prefer this over an absolute write whenever the intent is 'a few more/fewer'.
    :type delta: int
    """

    location_id: str = Field(description="Location whose count changes.")
    delta: int = Field(
        description="Signed change to apply to on-hand. Prefer this over an absolute write whenever the intent is 'a few more/fewer'."
    )
