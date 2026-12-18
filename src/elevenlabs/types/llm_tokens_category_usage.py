from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel


class LlmTokensCategoryUsage(BaseModel):
    """LlmTokensCategoryUsage

    :param tokens: Number of tokens in this category., defaults to None
    :type tokens: int, optional
    :param price: Price of these tokens in USD., defaults to None
    :type price: float, optional
    """

    tokens: Optional[int] = Field(
        default=None, description="Number of tokens in this category."
    )
    price: Optional[float] = Field(
        default=None, description="Price of these tokens in USD."
    )
