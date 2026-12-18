from __future__ import annotations
import typing
from typing import List
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Union
from .utils.base_model import BaseModel
from .sub_agent_output import SubAgentOutput
from .self_subagent import SelfSubagent

SubagentConfigOutputPreToolSpeech = typing.Union[
    typing.Literal["force", "off"], typing.Any
]


class SubagentConfigOutput(BaseModel):
    """SubagentConfigOutput

    :param agents: Agents this agent can hand a single turn to., defaults to None
    :type agents: List[SubAgentOutput], optional
    :param self_subagent: Lets this agent hand a single turn to a fresh copy of itself., defaults to None
    :type self_subagent: SelfSubagent, optional
    :param pre_tool_speech: Whether the agent says a short line before it runs a sub-agent. 'force' always asks it to, 'off' never does., defaults to None
    :type pre_tool_speech: SubagentConfigOutputPreToolSpeech, optional
    """

    agents: Optional[List[SubAgentOutput]] = Field(
        default=None, description="Agents this agent can hand a single turn to."
    )
    self_subagent: Optional[SelfSubagent] = Field(
        default=None,
        description="Lets this agent hand a single turn to a fresh copy of itself.",
    )
    pre_tool_speech: Optional[SubagentConfigOutputPreToolSpeech] = Field(
        default=None,
        description="Whether the agent says a short line before it runs a sub-agent. 'force' always asks it to, 'off' never does.",
    )
