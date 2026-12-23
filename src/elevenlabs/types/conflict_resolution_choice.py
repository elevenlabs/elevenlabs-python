from __future__ import annotations
import typing
from typing import Any

ConflictResolutionChoice = typing.Union[
    typing.Literal["source", "target", "custom"], typing.Any
]
