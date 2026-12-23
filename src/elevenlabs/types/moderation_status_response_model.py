from __future__ import annotations
import typing
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Union
from .utils.base_model import BaseModel

ModerationStatusResponseModelSafetyStatus = typing.Union[
    typing.Literal["appeal_approved", "appeal_denied", "false_positive"], typing.Any
]

ModerationStatusResponseModelWarningStatus = typing.Union[
    typing.Literal["warning", "warning_cleared"], typing.Any
]


class ModerationStatusResponseModel(BaseModel):
    """ModerationStatusResponseModel

    :param is_in_probation: Whether the user is in probation.
    :type is_in_probation: bool
    :param enterprise_check_nogo_voice: Whether the user's enterprise check nogo voice is enabled.
    :type enterprise_check_nogo_voice: bool
    :param enterprise_check_block_nogo_voice: Whether the user's enterprise check block nogo voice is enabled.
    :type enterprise_check_block_nogo_voice: bool
    :param never_live_moderate: Whether the user's never live moderate is enabled.
    :type never_live_moderate: bool
    :param nogo_voice_similar_voice_upload_count: The number of similar voice uploads that have been blocked.
    :type nogo_voice_similar_voice_upload_count: int
    :param enterprise_background_moderation_enabled: Whether the user's enterprise background moderation is enabled.
    :type enterprise_background_moderation_enabled: bool
    :param is_ivc_captcha_required: Whether captcha is required when creating IVCs.
    :type is_ivc_captcha_required: bool
    :param safety_status: The safety status of the user., defaults to None
    :type safety_status: ModerationStatusResponseModelSafetyStatus, optional
    :param warning_status: The warning status of the user., defaults to None
    :type warning_status: ModerationStatusResponseModelWarningStatus, optional
    :param on_watchlist: Whether the user is on the watchlist.
    :type on_watchlist: bool
    """

    is_in_probation: bool = Field(description="Whether the user is in probation.")
    enterprise_check_nogo_voice: bool = Field(
        description="Whether the user's enterprise check nogo voice is enabled."
    )
    enterprise_check_block_nogo_voice: bool = Field(
        description="Whether the user's enterprise check block nogo voice is enabled."
    )
    never_live_moderate: bool = Field(
        description="Whether the user's never live moderate is enabled."
    )
    nogo_voice_similar_voice_upload_count: int = Field(
        description="The number of similar voice uploads that have been blocked."
    )
    enterprise_background_moderation_enabled: bool = Field(
        description="Whether the user's enterprise background moderation is enabled."
    )
    is_ivc_captcha_required: bool = Field(
        description="Whether captcha is required when creating IVCs."
    )
    safety_status: Optional[ModerationStatusResponseModelSafetyStatus] = Field(
        default=None, description="The safety status of the user."
    )
    warning_status: Optional[ModerationStatusResponseModelWarningStatus] = Field(
        default=None, description="The warning status of the user."
    )
    on_watchlist: bool = Field(description="Whether the user is on the watchlist.")
