from __future__ import annotations
import typing
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Union
from .utils.base_model import BaseModel

SelfSubagentExecutionMode = typing.Union[
    typing.Literal["immediate", "async"], typing.Any
]


class SelfSubagent(BaseModel):
    """The agent itself, run on the same branch with none of the conversation.

    :param execution_mode: Whether to wait for the reply, or keep going and get it later in the conversation., defaults to None
    :type execution_mode: SelfSubagentExecutionMode, optional
    :param timeout_secs: How long the agent may run before it's stopped., defaults to None
    :type timeout_secs: int, optional
    :param description: When the agent should hand work to itself. Defaults to a built-in description., defaults to None
    :type description: str, optional
    """

    execution_mode: Optional[SelfSubagentExecutionMode] = Field(
        default=None,
        description="Whether to wait for the reply, or keep going and get it later in the conversation.",
    )
    timeout_secs: Optional[int] = Field(
        default=None, description="How long the agent may run before it's stopped."
    )
    description: Optional[str] = Field(
        default=None,
        description="When the agent should hand work to itself. Defaults to a built-in description.",
    )
