from __future__ import annotations
import typing
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Union
from .utils.base_model import BaseModel

RealtimeConversationGroupSharingSummaryEveryoneRole = typing.Union[
    typing.Literal["admin", "editor", "commenter", "viewer"], typing.Any
]


class RealtimeConversationGroupSharingSummary(BaseModel):
    """How widely a group is shared, besides its owner and workspace admins (who always have access).

    :param people_count: Distinct people besides the owner with access, whether shared directly or through a workspace group they belong to.
    :type people_count: int
    :param shared_with_everyone: Whether every workspace member has access to the group., defaults to None
    :type shared_with_everyone: bool, optional
    :param everyone_role: The preset role every workspace member has, when shared with everyone. None for a workspace custom role., defaults to None
    :type everyone_role: RealtimeConversationGroupSharingSummaryEveryoneRole, optional
    """

    people_count: int = Field(
        description="Distinct people besides the owner with access, whether shared directly or through a workspace group they belong to."
    )
    shared_with_everyone: Optional[bool] = Field(
        default=None,
        description="Whether every workspace member has access to the group.",
    )
    everyone_role: Optional[RealtimeConversationGroupSharingSummaryEveryoneRole] = (
        Field(
            default=None,
            description="The preset role every workspace member has, when shared with everyone. None for a workspace custom role.",
        )
    )
