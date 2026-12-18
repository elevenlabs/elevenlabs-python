from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Union
from .utils.base_model import BaseModel


class AvatarContextResponseModel(BaseModel):
    """AvatarContextResponseModel

    :param avatar_id: The ID of the avatar., defaults to None
    :type avatar_id: str, optional
    :param avatar_style_id: The ID of the avatar style., defaults to None
    :type avatar_style_id: str, optional
    :param avatar_name: The name of the avatar., defaults to None
    :type avatar_name: str, optional
    :param avatar_style_name: The name of the avatar style., defaults to None
    :type avatar_style_name: str, optional
    """

    avatar_id: Optional[str] = Field(default=None, description="The ID of the avatar.")
    avatar_style_id: Optional[str] = Field(
        default=None, description="The ID of the avatar style."
    )
    avatar_name: Optional[str] = Field(
        default=None, description="The name of the avatar."
    )
    avatar_style_name: Optional[str] = Field(
        default=None, description="The name of the avatar style."
    )
