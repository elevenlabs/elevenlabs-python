from __future__ import annotations
import typing
from typing import List
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel
from .state_update_output import StateUpdateOutput

UpdateStateToolConfigOutputSystemToolType = typing.Union[
    typing.Literal["update_state"], typing.Any
]


class UpdateStateToolConfigOutput(BaseModel):
    """Allows the agent to update the conversation state (e.g. dynamic variables) using user-defined expressions.

    :param system_tool_type: system_tool_type
    :type system_tool_type: UpdateStateToolConfigOutputSystemToolType
    :param updates: List of state updates to apply.
    :type updates: List[StateUpdateOutput]
    """

    system_tool_type: UpdateStateToolConfigOutputSystemToolType = Field(
        default="update_state"
    )
    updates: List[StateUpdateOutput] = Field(
        description="List of state updates to apply."
    )
