from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Union
from .utils.base_model import BaseModel
from .reception_service import ReceptionService


class ReceptionServiceUpdateResponse(BaseModel):
    """ReceptionServiceUpdateResponse

    :param service: The updated service, or null when the update was held back because it reprices existing bookings., defaults to None
    :type service: ReceptionService, optional
    :param has_affected_events: True when the update changes the price of upcoming bookings and was not saved; send it again to the confirm-update endpoint to apply it.
    :type has_affected_events: bool
    """

    service: Optional[ReceptionService] = Field(
        default=None,
        description="The updated service, or null when the update was held back because it reprices existing bookings.",
    )
    has_affected_events: bool = Field(
        description="True when the update changes the price of upcoming bookings and was not saved; send it again to the confirm-update endpoint to apply it."
    )
