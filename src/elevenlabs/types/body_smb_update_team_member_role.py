from __future__ import annotations
import typing
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel

BodySmbUpdateTeamMemberRoleRole = typing.Union[
    typing.Literal["workspace_admin", "workspace_member"], typing.Any
]


class BodySmbUpdateTeamMemberRole(BaseModel):
    """BodySmbUpdateTeamMemberRole

    :param role: The member's new role.
    :type role: BodySmbUpdateTeamMemberRoleRole
    """

    role: BodySmbUpdateTeamMemberRoleRole = Field(description="The member's new role.")
