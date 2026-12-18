from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Union
from .utils.base_model import BaseModel


class TurnCommentResponseModel(BaseModel):
    """TurnCommentResponseModel

    :param turn_index: turn_index
    :type turn_index: int
    :param comment: comment
    :type comment: str
    :param created_at_unix_secs: created_at_unix_secs
    :type created_at_unix_secs: int
    :param owner_user_id: owner_user_id
    :type owner_user_id: str
    """

    turn_index: int
    comment: str
    created_at_unix_secs: int
    owner_user_id: Optional[str]
