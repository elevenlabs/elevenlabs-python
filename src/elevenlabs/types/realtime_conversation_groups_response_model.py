from __future__ import annotations
from typing import List
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Union
from .utils.base_model import BaseModel
from .realtime_conversation_group_response_model import (
    RealtimeConversationGroupResponseModel,
)


class RealtimeConversationGroupsResponseModel(BaseModel):
    """RealtimeConversationGroupsResponseModel

    :param conversation_groups: conversation_groups
    :type conversation_groups: List[RealtimeConversationGroupResponseModel]
    :param next_cursor: Cursor to pass to the next request to fetch the following page., defaults to None
    :type next_cursor: str, optional
    :param has_more: Whether more conversation groups are available beyond this page., defaults to None
    :type has_more: bool, optional
    """

    conversation_groups: List[RealtimeConversationGroupResponseModel]
    next_cursor: Optional[str] = Field(
        default=None,
        description="Cursor to pass to the next request to fetch the following page.",
    )
    has_more: Optional[bool] = Field(
        default=None,
        description="Whether more conversation groups are available beyond this page.",
    )
