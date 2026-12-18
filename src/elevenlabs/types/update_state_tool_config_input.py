from __future__ import annotations
import typing
from typing import List
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel
from .state_update_input import StateUpdateInput

UpdateStateToolConfigInputSystemToolType = typing.Union[
    typing.Literal["update_state"], typing.Any
]


class UpdateStateToolConfigInput(BaseModel):
    """Allows the agent to update the conversation state (e.g. dynamic variables) using user-defined expressions.

    :param system_tool_type: system_tool_type, defaults to None
    :type system_tool_type: UpdateStateToolConfigInputSystemToolType, optional
    :param updates: List of state updates to apply.
    :type updates: List[StateUpdateInput]
    """

    system_tool_type: Optional[UpdateStateToolConfigInputSystemToolType] = Field(
        default=None
    )
    updates: List[StateUpdateInput] = Field(
        description="List of state updates to apply."
    )
