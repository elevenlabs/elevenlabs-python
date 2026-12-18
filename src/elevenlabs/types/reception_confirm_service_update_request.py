from __future__ import annotations
from typing import List
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Union
from .utils.base_model import BaseModel
from .pricing_mode import PricingMode
from .reception_intake_question import ReceptionIntakeQuestion
from .reception_group_membership import ReceptionGroupMembership
from .reception_service_variant import ReceptionServiceVariant
from .reception_service_kind import ReceptionServiceKind
from .service_location_type import ServiceLocationType
from .reception_add_on import ReceptionAddOn
from .reception_service_promotion import ReceptionServicePromotion


class ReceptionConfirmServiceUpdateRequest(BaseModel):
    """ReceptionConfirmServiceUpdateRequest

    :param pricing_mode: Whether a catalog item's price and duration are known up front. - `fixed`: the catalog price and duration apply (the default). - `quote`: neither is known until the owner has seen the job. The receptionist collects intake answers and files a quote request instead of booking a slot or taking an order., defaults to None
    :type pricing_mode: PricingMode, optional
    :param intake_questions: Questions the agent asks before booking or ordering this item. Required for a useful `pricing_mode='quote'` item -- without them a quote request arrives with nothing to price -- but also valid on fixed-price items that need extra detail (current hair color before a dye job, allergies before a treatment)., defaults to None
    :type intake_questions: List[ReceptionIntakeQuestion], optional
    :param groups: Group memberships for this item. Each entry carries the group label and the item's 0-based rank within that group., defaults to None
    :type groups: List[ReceptionGroupMembership], optional
    :param ungrouped_rank: Display position among items with no group; `null` sorts last. Change it with the reorder endpoint., defaults to None
    :type ungrouped_rank: int, optional
    :param name: name, defaults to None
    :type name: str, optional
    :param description: description, defaults to None
    :type description: str, optional
    :param variants: Bookable options for this service. Always non-empty; `variants[0]` is the default option shown when callers don't pick a specific variant. Each entry has its own duration and (optional) price, and uniqueness is keyed by duration., defaults to None
    :type variants: List[ReceptionServiceVariant], optional
    :param kind: What a service books. - `classic`: a staff-delivered service (haircut, consultation, massage, ...). - `rental`: an asset reservation (court, room, equipment). - `group`: seats in a multi-participant session (class, workshop, tour)., defaults to None
    :type kind: ReceptionServiceKind, optional
    :param buffer_minutes: Turnover/cleanup time reserved after each booking. Applies to every service kind; default 0 means no buffer., defaults to None
    :type buffer_minutes: int, optional
    :param service_location: Where a classic service is delivered., defaults to None
    :type service_location: ServiceLocationType, optional
    :param add_ons: Optional extras that can be added to a booking of this service., defaults to None
    :type add_ons: List[ReceptionAddOn], optional
    :param max_participants: Capacity for `kind='group'`: how many seats a single session can sell across all registrations. Must be null for classic and rental services (those are always exclusive to one client per booking)., defaults to None
    :type max_participants: int, optional
    :param capacity: Not used to limit bookings; set `max_participants` on group services instead., defaults to None
    :type capacity: int, optional
    :param is_active: Whether the service is offered; inactive services can't be booked., defaults to None
    :type is_active: bool, optional
    :param any_staff_member: Whether any staff member can deliver the service. When false, only the staff in `staff_ids` can. Ignored for rentals., defaults to None
    :type any_staff_member: bool, optional
    :param staff_ids: Staff assigned to this service; must be empty for kind='rental'., defaults to None
    :type staff_ids: List[str], optional
    :param asset_ids: Assets, such as rooms or equipment, this service can be booked on., defaults to None
    :type asset_ids: List[str], optional
    :param advance_booking_minutes: How far into the future customer-facing channels (public booking page, voice agent) may book this service. Applies to every kind., defaults to None
    :type advance_booking_minutes: int, optional
    :param location_ids: Locations where this service is offered; empty list means all locations., defaults to None
    :type location_ids: List[str], optional
    :param display_on_booking_page: Whether the service is listed on the public booking page., defaults to None
    :type display_on_booking_page: bool, optional
    :param travel_minutes: Travel time in minutes added before/after appointments for customer-location services. Blocks the staff member's calendar but is not visible to the customer. Ignored when `service_location='business'`., defaults to None
    :type travel_minutes: int, optional
    :param travel_before: Add travel time before the appointment (outbound trip)., defaults to None
    :type travel_before: bool, optional
    :param travel_after: Add travel time after the appointment (return trip)., defaults to None
    :type travel_after: bool, optional
    :param promotions: Time-bound discounts applicable to this service or specific variants., defaults to None
    :type promotions: List[ReceptionServicePromotion], optional
    :param duration_minutes: Sets the first variant's duration. Ignored when `variants` is sent., defaults to None
    :type duration_minutes: int, optional
    :param price: Sets the first variant's price. Ignored when `variants` is sent., defaults to None
    :type price: float, optional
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
    name: Optional[str] = Field(default=None)
    description: Optional[str] = Field(default=None)
    variants: Optional[List[ReceptionServiceVariant]] = Field(
        default=None,
        description="Bookable options for this service. Always non-empty; `variants[0]` is the default option shown when callers don't pick a specific variant. Each entry has its own duration and (optional) price, and uniqueness is keyed by duration.",
    )
    kind: Optional[ReceptionServiceKind] = Field(
        default=None,
        description="What a service books. - `classic`: a staff-delivered service (haircut, consultation, massage, ...). - `rental`: an asset reservation (court, room, equipment). - `group`: seats in a multi-participant session (class, workshop, tour).",
    )
    buffer_minutes: Optional[int] = Field(
        default=None,
        description="Turnover/cleanup time reserved after each booking. Applies to every service kind; default 0 means no buffer.",
    )
    service_location: Optional[ServiceLocationType] = Field(
        default=None, description="Where a classic service is delivered."
    )
    add_ons: Optional[List[ReceptionAddOn]] = Field(
        default=None,
        description="Optional extras that can be added to a booking of this service.",
    )
    max_participants: Optional[int] = Field(
        default=None,
        description="Capacity for `kind='group'`: how many seats a single session can sell across all registrations. Must be null for classic and rental services (those are always exclusive to one client per booking).",
    )
    capacity: Optional[int] = Field(
        default=None,
        description="Not used to limit bookings; set `max_participants` on group services instead.",
    )
    is_active: Optional[bool] = Field(
        default=None,
        description="Whether the service is offered; inactive services can't be booked.",
    )
    any_staff_member: Optional[bool] = Field(
        default=None,
        description="Whether any staff member can deliver the service. When false, only the staff in `staff_ids` can. Ignored for rentals.",
    )
    staff_ids: Optional[List[str]] = Field(
        default=None,
        description="Staff assigned to this service; must be empty for kind='rental'.",
    )
    asset_ids: Optional[List[str]] = Field(
        default=None,
        description="Assets, such as rooms or equipment, this service can be booked on.",
    )
    advance_booking_minutes: Optional[int] = Field(
        default=None,
        description="How far into the future customer-facing channels (public booking page, voice agent) may book this service. Applies to every kind.",
    )
    location_ids: Optional[List[str]] = Field(
        default=None,
        description="Locations where this service is offered; empty list means all locations.",
    )
    display_on_booking_page: Optional[bool] = Field(
        default=None,
        description="Whether the service is listed on the public booking page.",
    )
    travel_minutes: Optional[int] = Field(
        default=None,
        description="Travel time in minutes added before/after appointments for customer-location services. Blocks the staff member's calendar but is not visible to the customer. Ignored when `service_location='business'`.",
    )
    travel_before: Optional[bool] = Field(
        default=None,
        description="Add travel time before the appointment (outbound trip).",
    )
    travel_after: Optional[bool] = Field(
        default=None, description="Add travel time after the appointment (return trip)."
    )
    promotions: Optional[List[ReceptionServicePromotion]] = Field(
        default=None,
        description="Time-bound discounts applicable to this service or specific variants.",
    )
    duration_minutes: Optional[int] = Field(
        default=None,
        description="Sets the first variant's duration. Ignored when `variants` is sent.",
    )
    price: Optional[float] = Field(
        default=None,
        description="Sets the first variant's price. Ignored when `variants` is sent.",
    )
