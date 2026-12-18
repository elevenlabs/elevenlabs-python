from __future__ import annotations
import typing
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel

TriggerUserVerificationParamsSmbToolType = typing.Union[
    typing.Literal["trigger_user_verification"], typing.Any
]


class TriggerUserVerificationParams(BaseModel):
    """TriggerUserVerificationParams

    :param smb_tool_type: smb_tool_type, defaults to None
    :type smb_tool_type: TriggerUserVerificationParamsSmbToolType, optional
    """

    smb_tool_type: Optional[TriggerUserVerificationParamsSmbToolType] = Field(
        default=None
    )
