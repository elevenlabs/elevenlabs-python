from __future__ import annotations
import typing
from typing import Any

AttentionStatus = typing.Union[
    typing.Literal["open", "resolved", "retrying"], typing.Any
]
