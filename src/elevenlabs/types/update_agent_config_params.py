from __future__ import annotations
import typing
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel

UpdateAgentConfigParamsSmbToolType = typing.Union[
    typing.Literal["update_agent_config"], typing.Any
]


class UpdateAgentConfigParams(BaseModel):
    """UpdateAgentConfigParams

    :param smb_tool_type: smb_tool_type, defaults to None
    :type smb_tool_type: UpdateAgentConfigParamsSmbToolType, optional
    """

    smb_tool_type: Optional[UpdateAgentConfigParamsSmbToolType] = Field(default=None)
