from __future__ import annotations
from typing import List
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Union
from .utils.base_model import BaseModel
from .reception_team_member_response import ReceptionTeamMemberResponse
from .reception_team_invite_response import ReceptionTeamInviteResponse


class ReceptionResellerWorkspaceTeamResponse(BaseModel):
    """ReceptionResellerWorkspaceTeamResponse

    :param members: members
    :type members: List[ReceptionTeamMemberResponse]
    :param invites: invites
    :type invites: List[ReceptionTeamInviteResponse]
    :param max_team_members: max_team_members
    :type max_team_members: int
    :param seats_used: Members plus pending invites, as the invite check counts them.
    :type seats_used: int
    """

    members: List[ReceptionTeamMemberResponse]
    invites: List[ReceptionTeamInviteResponse]
    max_team_members: int
    seats_used: int = Field(
        description="Members plus pending invites, as the invite check counts them."
    )
