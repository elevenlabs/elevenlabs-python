from __future__ import annotations
import typing
from typing import Any

TicketStatus = typing.Union[
    typing.Literal["open", "pending", "waiting", "resolved"], typing.Any
]
