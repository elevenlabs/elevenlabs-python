from __future__ import annotations
import typing
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel

ValidateUserVerificationCodeParamsSmbToolType = typing.Union[
    typing.Literal["validate_user_verification_code"], typing.Any
]


class ValidateUserVerificationCodeParams(BaseModel):
    """ValidateUserVerificationCodeParams

    :param smb_tool_type: smb_tool_type, defaults to None
    :type smb_tool_type: ValidateUserVerificationCodeParamsSmbToolType, optional
    """

    smb_tool_type: Optional[ValidateUserVerificationCodeParamsSmbToolType] = Field(
        default=None
    )
