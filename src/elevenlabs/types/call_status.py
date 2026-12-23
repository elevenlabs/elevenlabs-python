from __future__ import annotations
import typing
from typing import Any

CallStatus = typing.Union[
    typing.Literal["queued", "submitted", "completed", "cancelled", "attention"],
    typing.Any,
]
