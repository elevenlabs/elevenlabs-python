from __future__ import annotations
import typing
from typing import Any

AgentToolResponseStatus = typing.Union[
    typing.Literal["success", "error", "blocked", "skipped"], typing.Any
]
