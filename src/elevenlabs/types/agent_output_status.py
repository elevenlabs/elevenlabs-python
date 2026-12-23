from __future__ import annotations
import typing
from typing import Any

AgentOutputStatus = typing.Union[
    typing.Literal[
        "in_progress",
        "completed",
        "requires_action",
        "failed",
        "timed_out",
        "interrupted",
    ],
    typing.Any,
]
