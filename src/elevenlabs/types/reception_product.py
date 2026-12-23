from __future__ import annotations
from typing import List
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Union
from typing import Dict
from .utils.base_model import BaseModel
from .pricing_mode import PricingMode
from .reception_intake_question import ReceptionIntakeQuestion
from .reception_group_membership import ReceptionGroupMembership
from .order_fulfillment_type import OrderFulfillmentType


class ReceptionProduct(BaseModel):
    """Represents a product, menu item, or catalog item. Used for restaurants (menu), e-commerce (products), salons (retail items), etc.

    :param pricing_mode: Whether a catalog item's price and duration are known up front. - `fixed`: the catalog price and duration apply (the default). - `quote`: neither is known until the owner has seen the job. The receptionist collects intake answers and files a quote request instead of booking a slot or taking an order., defaults to None
    :type pricing_mode: PricingMode, optional
    :param intake_questions: Questions the agent asks before booking or ordering this item. Required for a useful `pricing_mode='quote'` item -- without them a quote request arrives with nothing to price -- but also valid on fixed-price items that need extra detail (current hair color before a dye job, allergies before a treatment)., defaults to None
    :type intake_questions: List[ReceptionIntakeQuestion], optional
    :param groups: Group memberships for this item. Each entry carries the group label and the item's 0-based rank within that group., defaults to None
    :type groups: List[ReceptionGroupMembership], optional
    :param ungrouped_rank: Display position among items with no group; `null` sorts last. Change it with the reorder endpoint., defaults to None
    :type ungrouped_rank: int, optional
    :param name: name
    :type name: str
    :param description: description, defaults to None
    :type description: str, optional
    :param price: Price of the product; null for no listed price., defaults to None
    :type price: float, optional
    :param is_active: False hides the product without deleting it., defaults to None
    :type is_active: bool, optional
    :param orderable: False keeps the product listed (callers can ask about it) but not orderable., defaults to None
    :type orderable: bool, optional
    :param allowed_fulfillment_types: Fulfillment options customers may choose when ordering this product., defaults to None
    :type allowed_fulfillment_types: List[OrderFulfillmentType], optional
    :param location_ids: Locations where this product is sold; empty list means all locations., defaults to None
    :type location_ids: List[str], optional
    :param stock: On-hand quantity by location. None means unlimited. A missing location key means zero., defaults to None
    :type stock: Dict[str, int], optional
    :param id: The product's ID.
    :type id: str
    :param created_at_unix: Unix timestamp (seconds since epoch), defaults to None
    :type created_at_unix: int, optional
    :param updated_at_unix: Unix timestamp (seconds since epoch), defaults to None
    :type updated_at_unix: int, optional
    """

    pricing_mode: Optional[PricingMode] = Field(
        default=None,
        description="Whether a catalog item's price and duration are known up front. - `fixed`: the catalog price and duration apply (the default). - `quote`: neither is known until the owner has seen the job. The receptionist collects intake answers and files a quote request instead of booking a slot or taking an order.",
    )
    intake_questions: Optional[List[ReceptionIntakeQuestion]] = Field(
        default=None,
        description="Questions the agent asks before booking or ordering this item. Required for a useful `pricing_mode='quote'` item -- without them a quote request arrives with nothing to price -- but also valid on fixed-price items that need extra detail (current hair color before a dye job, allergies before a treatment).",
    )
    groups: Optional[List[ReceptionGroupMembership]] = Field(
        default=None,
        description="Group memberships for this item. Each entry carries the group label and the item's 0-based rank within that group.",
    )
    ungrouped_rank: Optional[int] = Field(
        default=None,
        description="Display position among items with no group; `null` sorts last. Change it with the reorder endpoint.",
    )
    name: str
    description: Optional[str] = Field(default=None)
    price: Optional[float] = Field(
        default=None, description="Price of the product; null for no listed price."
    )
    is_active: Optional[bool] = Field(
        default=None, description="False hides the product without deleting it."
    )
    orderable: Optional[bool] = Field(
        default=None,
        description="False keeps the product listed (callers can ask about it) but not orderable.",
    )
    allowed_fulfillment_types: Optional[List[OrderFulfillmentType]] = Field(
        default=None,
        description="Fulfillment options customers may choose when ordering this product.",
    )
    location_ids: Optional[List[str]] = Field(
        default=None,
        description="Locations where this product is sold; empty list means all locations.",
    )
    stock: Optional[Dict[str, int]] = Field(
        default=None,
        description="On-hand quantity by location. None means unlimited. A missing location key means zero.",
    )
    id: str = Field(description="The product's ID.")
    created_at_unix: Optional[int] = Field(
        default=None, description="Unix timestamp (seconds since epoch)"
    )
    updated_at_unix: Optional[int] = Field(
        default=None, description="Unix timestamp (seconds since epoch)"
    )
