from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel
from .soft_timeout_config_override_config import SoftTimeoutConfigOverrideConfig


class TurnConfigOverrideConfig(BaseModel):
    """TurnConfigOverrideConfig

    :param soft_timeout_config: soft_timeout_config, defaults to None
    :type soft_timeout_config: SoftTimeoutConfigOverrideConfig, optional
    :param noisy_environment_message: Whether to allow overriding the noisy_environment_message field., defaults to None
    :type noisy_environment_message: bool, optional
    """

    soft_timeout_config: Optional[SoftTimeoutConfigOverrideConfig] = Field(default=None)
    noisy_environment_message: Optional[bool] = Field(
        default=None,
        description="Whether to allow overriding the noisy_environment_message field.",
    )
