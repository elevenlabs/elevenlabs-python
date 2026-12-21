from __future__ import annotations
from typing import List
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Union
from .utils.base_model import BaseModel
from .reception_conversation import ReceptionConversation


class ReceptionConversationsPage(BaseModel):
    """ReceptionConversationsPage

    :param conversations: conversations
    :type conversations: List[ReceptionConversation]
    :param next_cursor: next_cursor
    :type next_cursor: str
    :param has_more: has_more
    :type has_more: bool
    """

    conversations: List[ReceptionConversation]
    next_cursor: Optional[str]
    has_more: bool
