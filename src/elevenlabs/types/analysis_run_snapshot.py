from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Dict
from .utils.base_model import BaseModel


class AnalysisRunSnapshot(BaseModel):
    """LLM cost of the most recent post-call analysis pass on this conversation.

    :param price: USD price of the LLM usage, whether or not it was charged., defaults to None
    :type price: float, optional
    :param charge: charge, defaults to None
    :type charge: int, optional
    :param price_per_feature: price_per_feature, defaults to None
    :type price_per_feature: Dict[str, float], optional
    :param charge_per_feature: charge_per_feature, defaults to None
    :type charge_per_feature: Dict[str, int], optional
    """

    price: Optional[float] = Field(
        default=None,
        description="USD price of the LLM usage, whether or not it was charged.",
    )
    charge: Optional[int] = Field(default=None)
    price_per_feature: Optional[Dict[str, float]] = Field(default=None)
    charge_per_feature: Optional[Dict[str, int]] = Field(default=None)
