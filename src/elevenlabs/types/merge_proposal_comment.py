from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel


class MergeProposalComment(BaseModel):
    """MergeProposalComment

    :param id: id
    :type id: str
    :param user_id: user_id
    :type user_id: str
    :param body: body
    :type body: str
    :param created_at: created_at
    :type created_at: int
    """

    id: str
    user_id: str
    body: str
    created_at: int
