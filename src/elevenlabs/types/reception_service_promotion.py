from __future__ import annotations
from typing import List
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Union
from .utils.base_model import BaseModel
from .promotion_target import PromotionTarget


class ReceptionServicePromotion(BaseModel):
    """A time-bound promotion on a service/variant or on add-ons.

    :param id: Stable ID of this promotion., defaults to None
    :type id: str, optional
    :param name: name
    :type name: str
    :param target: What a promotion discounts: the service price or add-on prices., defaults to None
    :type target: PromotionTarget, optional
    :param variant_id: When set (target=service), the promotion applies only to this variant., defaults to None
    :type variant_id: str, optional
    :param add_on_id: When set (target=add_on), the promotion applies only to this add-on., defaults to None
    :type add_on_id: str, optional
    :param promotional_price: The final price when this promotion is applied to a matching line item.
    :type promotional_price: float
    :param days_of_week: Days when the promotion is active (0=Monday, 6=Sunday); empty means every day., defaults to None
    :type days_of_week: List[int], optional
    :param start_date: First day the promotion applies, inclusive.
    :type start_date: str
    :param end_date: Last day the promotion applies, inclusive; on or after `start_date`.
    :type end_date: str
    :param is_active: Whether the promotion applies; inactive promotions are ignored., defaults to None
    :type is_active: bool, optional
    """

    id: Optional[str] = Field(default=None, description="Stable ID of this promotion.")
    name: str
    target: Optional[PromotionTarget] = Field(
        default=None,
        description="What a promotion discounts: the service price or add-on prices.",
    )
    variant_id: Optional[str] = Field(
        default=None,
        description="When set (target=service), the promotion applies only to this variant.",
    )
    add_on_id: Optional[str] = Field(
        default=None,
        description="When set (target=add_on), the promotion applies only to this add-on.",
    )
    promotional_price: float = Field(
        description="The final price when this promotion is applied to a matching line item."
    )
    days_of_week: Optional[List[int]] = Field(
        default=None,
        description="Days when the promotion is active (0=Monday, 6=Sunday); empty means every day.",
    )
    start_date: str = Field(description="First day the promotion applies, inclusive.")
    end_date: str = Field(
        description="Last day the promotion applies, inclusive; on or after `start_date`."
    )
    is_active: Optional[bool] = Field(
        default=None,
        description="Whether the promotion applies; inactive promotions are ignored.",
    )
