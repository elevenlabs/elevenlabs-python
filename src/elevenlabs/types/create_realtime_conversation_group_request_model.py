from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Union
from .utils.base_model import BaseModel


class CreateRealtimeConversationGroupRequestModel(BaseModel):
    """CreateRealtimeConversationGroupRequestModel

    :param title: Name of the conversation group. Names are unique per workspace, ignoring case and extra whitespace, and at most 64 characters.
    :type title: str
    :param description: Optional description of the conversation group., defaults to None
    :type description: str, optional
    """

    title: str = Field(
        description="Name of the conversation group. Names are unique per workspace, ignoring case and extra whitespace, and at most 64 characters."
    )
    description: Optional[str] = Field(
        default=None, description="Optional description of the conversation group."
    )
