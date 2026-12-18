from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel


class SetConversationGroupRequestModel(BaseModel):
    """SetConversationGroupRequestModel

    :param conversation_group_id: The conversation group to place the conversation in. A conversation belongs to at most one group, so this moves it out of any current group.
    :type conversation_group_id: str
    """

    conversation_group_id: str = Field(
        description="The conversation group to place the conversation in. A conversation belongs to at most one group, so this moves it out of any current group."
    )
