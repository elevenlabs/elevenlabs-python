from __future__ import annotations
import typing
from typing import Any

Stage = typing.Union[
    typing.Literal["queued", "sent", "delivered", "read", "replied", "failed"],
    typing.Any,
]
