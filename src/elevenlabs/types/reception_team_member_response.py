from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Union
from .utils.base_model import BaseModel


class ReceptionTeamMemberResponse(BaseModel):
    """ReceptionTeamMemberResponse

    :param user_id: The member's user ID.
    :type user_id: str
    :param email: The member's email address.
    :type email: str
    :param first_name: The member's first name, if set., defaults to None
    :type first_name: str, optional
    :param is_owner: Whether the member owns the workspace.
    :type is_owner: bool
    :param is_admin: Whether the member is a workspace admin.
    :type is_admin: bool
    :param picture_url: URL of the member's profile picture, if set., defaults to None
    :type picture_url: str, optional
    :param is_suspended: Whether the member's access to the workspace is suspended., defaults to None
    :type is_suspended: bool, optional
    """

    user_id: str = Field(description="The member's user ID.")
    email: str = Field(description="The member's email address.")
    first_name: Optional[str] = Field(
        default=None, description="The member's first name, if set."
    )
    is_owner: bool = Field(description="Whether the member owns the workspace.")
    is_admin: bool = Field(description="Whether the member is a workspace admin.")
    picture_url: Optional[str] = Field(
        default=None, description="URL of the member's profile picture, if set."
    )
    is_suspended: Optional[bool] = Field(
        default=None,
        description="Whether the member's access to the workspace is suspended.",
    )
