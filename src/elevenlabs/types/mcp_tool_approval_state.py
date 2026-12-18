from __future__ import annotations
import typing
from typing import Any

McpToolApprovalState = typing.Union[
    typing.Literal["up_to_date", "needs_review", "not_approved"], typing.Any
]
