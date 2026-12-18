from __future__ import annotations
import typing
from typing import Any

AgentIssueStatus = typing.Union[
    typing.Literal["open", "in_progress", "resolved", "cancelled", "merged"], typing.Any
]
