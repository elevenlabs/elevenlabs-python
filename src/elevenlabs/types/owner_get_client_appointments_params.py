from __future__ import annotations
import typing
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel

OwnerGetClientAppointmentsParamsSmbToolType = typing.Union[
    typing.Literal["owner_get_client_appointments"], typing.Any
]


class OwnerGetClientAppointmentsParams(BaseModel):
    """Appointments with the booking channel, internal notes and intake answers.

    :param include_cancelled: include_cancelled, defaults to None
    :type include_cancelled: bool, optional
    :param smb_tool_type: smb_tool_type, defaults to None
    :type smb_tool_type: OwnerGetClientAppointmentsParamsSmbToolType, optional
    """

    include_cancelled: Optional[bool] = Field(default=None)
    smb_tool_type: Optional[OwnerGetClientAppointmentsParamsSmbToolType] = Field(
        default=None
    )
