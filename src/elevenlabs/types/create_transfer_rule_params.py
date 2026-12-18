from __future__ import annotations
import typing
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel

CreateTransferRuleParamsSmbToolType = typing.Union[
    typing.Literal["create_transfer_rule"], typing.Any
]


class CreateTransferRuleParams(BaseModel):
    """CreateTransferRuleParams

    :param smb_tool_type: smb_tool_type, defaults to None
    :type smb_tool_type: CreateTransferRuleParamsSmbToolType, optional
    :param post_dial_digits_enabled: Whether to offer the post_dial_digits parameter, set from the receptionists' enable_play_keypad_touch_tone_tool config. Digits saved while that is off are dropped when the receptionist is built, so the parameter is hidden rather than accepted and ignored., defaults to None
    :type post_dial_digits_enabled: bool, optional
    """

    smb_tool_type: Optional[CreateTransferRuleParamsSmbToolType] = Field(default=None)
    post_dial_digits_enabled: Optional[bool] = Field(
        default=None,
        description="Whether to offer the post_dial_digits parameter, set from the receptionists' enable_play_keypad_touch_tone_tool config. Digits saved while that is off are dropped when the receptionist is built, so the parameter is hidden rather than accepted and ignored.",
    )
