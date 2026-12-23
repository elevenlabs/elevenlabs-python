from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Union
from .utils.base_model import BaseModel
from .seat_type import SeatType


class ReceptionTeamInviteResponse(BaseModel):
    """ReceptionTeamInviteResponse

    :param email: The invited email address.
    :type email: str
    :param seat_type: Seat types for workspace members.
    :type seat_type: SeatType
    :param inviting_user_email: Email address of the member who sent the invite, if known., defaults to None
    :type inviting_user_email: str, optional
    :param created_at_unix: When the invite was sent, as a Unix timestamp in seconds., defaults to None
    :type created_at_unix: int, optional
    """

    email: str = Field(description="The invited email address.")
    seat_type: SeatType = Field(description="Seat types for workspace members.")
    inviting_user_email: Optional[str] = Field(
        default=None,
        description="Email address of the member who sent the invite, if known.",
    )
    created_at_unix: Optional[int] = Field(
        default=None,
        description="When the invite was sent, as a Unix timestamp in seconds.",
    )
