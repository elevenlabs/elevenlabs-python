from __future__ import annotations
import typing
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel

SkipTurnToolConfigSystemToolType = typing.Union[typing.Literal["skip_turn"], typing.Any]


class SkipTurnToolConfig(BaseModel):
    """Allows the agent to explicitly skip its turn. This tool should be invoked by the LLM when the user indicates they would like to think or take a short pause before continuing the conversation—e.g. when they say: "Give me a second", "Let me think", or "One moment please". After calling this tool, the assistant should not speak until the user speaks again, or if wait_timeout_secs is set, until that wait elapses and the agent generates a check-in.

    :param system_tool_type: system_tool_type, defaults to None
    :type system_tool_type: SkipTurnToolConfigSystemToolType, optional
    :param wait_timeout_secs: Seconds to wait after skip_turn before the agent generates a contextual check-in. The "End conversation after silence" timer is paused during the wait. -1 disables the wait: after skip_turn the agent stays silent until the caller speaks, and that timer keeps running. Applies to voice conversations only., defaults to None
    :type wait_timeout_secs: float, optional
    """

    system_tool_type: Optional[SkipTurnToolConfigSystemToolType] = Field(default=None)
    wait_timeout_secs: Optional[float] = Field(
        default=None,
        description='Seconds to wait after skip_turn before the agent generates a contextual check-in. The "End conversation after silence" timer is paused during the wait. -1 disables the wait: after skip_turn the agent stays silent until the caller speaks, and that timer keeps running. Applies to voice conversations only.',
    )
