from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel


class ReceptionGroupMembership(BaseModel):
    """Membership of an item in a single user-defined group, with its display rank inside that group.

    :param label: label
    :type label: str
    :param rank: 0-based display position within this group. Change it with the reorder endpoint; send back the value you read to keep the order, a membership sent without it goes to position 0., defaults to None
    :type rank: int, optional
    """

    label: str
    rank: Optional[int] = Field(
        default=None,
        description="0-based display position within this group. Change it with the reorder endpoint; send back the value you read to keep the order, a membership sent without it goes to position 0.",
    )
