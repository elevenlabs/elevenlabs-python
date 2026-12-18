from __future__ import annotations
import typing
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel

GetConversationDetailsParamsSmbToolType = typing.Union[
    typing.Literal["get_conversation_details"], typing.Any
]


class GetConversationDetailsParams(BaseModel):
    """GetConversationDetailsParams

    :param smb_tool_type: smb_tool_type, defaults to None
    :type smb_tool_type: GetConversationDetailsParamsSmbToolType, optional
    """

    smb_tool_type: Optional[GetConversationDetailsParamsSmbToolType] = Field(
        default=None
    )
