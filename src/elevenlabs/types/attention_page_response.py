from __future__ import annotations
from typing import List
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Union
from .utils.base_model import BaseModel
from .attention_view import AttentionView


class AttentionPageResponse(BaseModel):
    """AttentionPageResponse

    :param attention: attention
    :type attention: List[AttentionView]
    :param next_cursor: next_cursor
    :type next_cursor: str
    :param has_more: has_more
    :type has_more: bool
    """

    attention: List[AttentionView]
    next_cursor: Optional[str]
    has_more: bool
