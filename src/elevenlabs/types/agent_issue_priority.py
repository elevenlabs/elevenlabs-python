from __future__ import annotations
import typing
from typing import Any

AgentIssuePriority = typing.Union[
    typing.Literal["low", "medium", "high", "urgent"], typing.Any
]
