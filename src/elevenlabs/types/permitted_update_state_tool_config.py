from __future__ import annotations
import typing
from typing import List
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel
from .permitted_state_update import PermittedStateUpdate

PermittedUpdateStateToolConfigSystemToolType = typing.Union[
    typing.Literal["update_state"], typing.Any
]


class PermittedUpdateStateToolConfig(BaseModel):
    """PermittedUpdateStateToolConfig

    :param system_tool_type: system_tool_type
    :type system_tool_type: PermittedUpdateStateToolConfigSystemToolType
    :param updates: List of state updates to apply.
    :type updates: List[PermittedStateUpdate]
    """

    system_tool_type: PermittedUpdateStateToolConfigSystemToolType = Field(
        default="update_state"
    )
    updates: List[PermittedStateUpdate] = Field(
        description="List of state updates to apply."
    )
