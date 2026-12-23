from __future__ import annotations
import typing
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel

SendCustomEmailParamsSmbToolType = typing.Union[
    typing.Literal["send_custom_email"], typing.Any
]


class SendCustomEmailParams(BaseModel):
    """SendCustomEmailParams

    :param smb_tool_type: smb_tool_type, defaults to None
    :type smb_tool_type: SendCustomEmailParamsSmbToolType, optional
    """

    smb_tool_type: Optional[SendCustomEmailParamsSmbToolType] = Field(default=None)
