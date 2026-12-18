from __future__ import annotations
import typing
from typing import Any

AgentChatResponsePartType = typing.Union[
    typing.Literal["start", "delta", "stop"], typing.Any
]
