from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Union
from .utils.base_model import BaseModel
from .moderation_status_response_model import ModerationStatusResponseModel
from .subscription_usage_response_model import SubscriptionUsageResponseModel


class SubscriptionExtrasResponseModel(BaseModel):
    """SubscriptionExtrasResponseModel

    :param concurrency: The concurrency of the user.
    :type concurrency: int
    :param convai_concurrency: The Convai concurrency of the user.
    :type convai_concurrency: int
    :param enterprise_music_concurrency: The Music concurrency of the user on enterprise plan., defaults to None
    :type enterprise_music_concurrency: int, optional
    :param music_finetunes_total_limit: Custom total finetunes limit for the user., defaults to None
    :type music_finetunes_total_limit: int, optional
    :param music_finetunes_monthly_limit: Custom monthly finetunes limit for the user., defaults to None
    :type music_finetunes_monthly_limit: int, optional
    :param music_finetunes_concurrency_limit: Custom finetunes concurrency limit for the user., defaults to None
    :type music_finetunes_concurrency_limit: int, optional
    :param convai_chars_per_minute: The Convai characters per minute of the user. This field is deprecated and will always return None., defaults to None
    :type convai_chars_per_minute: int, optional
    :param convai_asr_chars_per_minute: The Convai ASR characters per minute of the user. This field is deprecated and will always return None., defaults to None
    :type convai_asr_chars_per_minute: int, optional
    :param force_logging_disabled: Whether the user's logging is disabled.
    :type force_logging_disabled: bool
    :param can_request_manual_pro_voice_verification: Whether the user can request manual pro voice verification.
    :type can_request_manual_pro_voice_verification: bool
    :param can_bypass_voice_captcha: Whether the user can bypass the voice captcha.
    :type can_bypass_voice_captcha: bool
    :param moderation: moderation
    :type moderation: ModerationStatusResponseModel
    :param unused_characters_rolled_over_from_previous_period: The unused characters rolled over from the previous period., defaults to None
    :type unused_characters_rolled_over_from_previous_period: int, optional
    :param overused_characters_rolled_over_from_previous_period: The overused characters rolled over from the previous period., defaults to None
    :type overused_characters_rolled_over_from_previous_period: int, optional
    :param usage: Data on how the subscription is being used., defaults to None
    :type usage: SubscriptionUsageResponseModel, optional
    """

    concurrency: int = Field(description="The concurrency of the user.")
    convai_concurrency: int = Field(description="The Convai concurrency of the user.")
    enterprise_music_concurrency: Optional[int] = Field(
        default=None,
        description="The Music concurrency of the user on enterprise plan.",
    )
    music_finetunes_total_limit: Optional[int] = Field(
        default=None, description="Custom total finetunes limit for the user."
    )
    music_finetunes_monthly_limit: Optional[int] = Field(
        default=None, description="Custom monthly finetunes limit for the user."
    )
    music_finetunes_concurrency_limit: Optional[int] = Field(
        default=None, description="Custom finetunes concurrency limit for the user."
    )
    convai_chars_per_minute: Optional[int] = Field(
        default=None,
        description="The Convai characters per minute of the user. This field is deprecated and will always return None.",
    )
    convai_asr_chars_per_minute: Optional[int] = Field(
        default=None,
        description="The Convai ASR characters per minute of the user. This field is deprecated and will always return None.",
    )
    force_logging_disabled: bool = Field(
        description="Whether the user's logging is disabled."
    )
    can_request_manual_pro_voice_verification: bool = Field(
        description="Whether the user can request manual pro voice verification."
    )
    can_bypass_voice_captcha: bool = Field(
        description="Whether the user can bypass the voice captcha."
    )
    moderation: ModerationStatusResponseModel
    unused_characters_rolled_over_from_previous_period: Optional[int] = Field(
        default=None,
        description="The unused characters rolled over from the previous period.",
    )
    overused_characters_rolled_over_from_previous_period: Optional[int] = Field(
        default=None,
        description="The overused characters rolled over from the previous period.",
    )
    usage: Optional[SubscriptionUsageResponseModel] = Field(
        default=None, description="Data on how the subscription is being used."
    )
