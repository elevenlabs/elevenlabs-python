from __future__ import annotations
import typing
from typing import Any

AgentSortBy = typing.Union[
    typing.Literal["name", "created_at", "updated_at", "call_count_7d"], typing.Any
]
