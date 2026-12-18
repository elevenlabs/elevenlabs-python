from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Union
from .utils.base_model import BaseModel


class UpdateRealtimeConversationGroupRequestModel(BaseModel):
    """Only fields present in the request are applied; `description=None` clears it.

    :param title: Name of the conversation group. Names are unique per workspace, ignoring case and extra whitespace, and at most 64 characters., defaults to None
    :type title: str, optional
    :param description: New description of the conversation group., defaults to None
    :type description: str, optional
    """

    title: Optional[str] = Field(
        default=None,
        description="Name of the conversation group. Names are unique per workspace, ignoring case and extra whitespace, and at most 64 characters.",
    )
    description: Optional[str] = Field(
        default=None, description="New description of the conversation group."
    )
