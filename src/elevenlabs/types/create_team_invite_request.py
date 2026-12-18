from __future__ import annotations
import typing
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel

CreateTeamInviteRequestRole = typing.Union[
    typing.Literal["workspace_admin", "workspace_member"], typing.Any
]


class CreateTeamInviteRequest(BaseModel):
    """CreateTeamInviteRequest

    :param email: The email address to invite.
    :type email: str
    :param role: The role the invitee joins with: 'workspace_admin' or 'workspace_member'., defaults to None
    :type role: CreateTeamInviteRequestRole, optional
    """

    email: str = Field(description="The email address to invite.")
    role: Optional[CreateTeamInviteRequestRole] = Field(
        default=None,
        description="The role the invitee joins with: 'workspace_admin' or 'workspace_member'.",
    )
