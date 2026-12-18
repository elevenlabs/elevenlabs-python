from __future__ import annotations
import typing
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel

ConfirmChangeParamsSmbToolType = typing.Union[
    typing.Literal["smb_confirm_change"], typing.Any
]


class ConfirmChangeParams(BaseModel):
    """The owner's spoken answer to changes the assistant read back to them. Runs in the agent runtime rather than Reception: it needs the conversation's chat to check the owner actually answered after hearing the changes.

    :param smb_tool_type: smb_tool_type, defaults to None
    :type smb_tool_type: ConfirmChangeParamsSmbToolType, optional
    """

    smb_tool_type: Optional[ConfirmChangeParamsSmbToolType] = Field(default=None)
