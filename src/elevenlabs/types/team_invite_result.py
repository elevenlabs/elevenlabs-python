from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Union
from .utils.base_model import BaseModel
from .team_invite_outcome import TeamInviteOutcome


class TeamInviteResult(BaseModel):
    """TeamInviteResult

    :param email: email
    :type email: str
    :param outcome: outcome
    :type outcome: TeamInviteOutcome
    :param error_status: error_status, defaults to None
    :type error_status: str, optional
    """

    email: str
    outcome: TeamInviteOutcome
    error_status: Optional[str] = Field(default=None)
