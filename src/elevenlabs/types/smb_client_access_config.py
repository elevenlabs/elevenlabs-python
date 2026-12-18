from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel


class SmbClientAccessConfig(BaseModel):
    """SmbClientAccessConfig

    :param enable_secure_mode: enable_secure_mode, defaults to None
    :type enable_secure_mode: bool, optional
    :param identity_verification_enabled: identity_verification_enabled, defaults to None
    :type identity_verification_enabled: bool, optional
    :param identity_verification_email_enabled: identity_verification_email_enabled, defaults to None
    :type identity_verification_email_enabled: bool, optional
    :param identity_verification_sms_enabled: identity_verification_sms_enabled, defaults to None
    :type identity_verification_sms_enabled: bool, optional
    """

    enable_secure_mode: Optional[bool] = Field(default=None)
    identity_verification_enabled: Optional[bool] = Field(default=None)
    identity_verification_email_enabled: Optional[bool] = Field(default=None)
    identity_verification_sms_enabled: Optional[bool] = Field(default=None)
