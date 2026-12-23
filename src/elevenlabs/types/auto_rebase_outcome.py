from __future__ import annotations
import typing
from typing import Any

AutoRebaseOutcome = typing.Union[
    typing.Literal["succeeded", "conflict", "no_common_ancestor", "rejected", "error"],
    typing.Any,
]
