from __future__ import annotations
import typing
from typing import Any

TestRunStatus = typing.Union[
    typing.Literal["pending", "passed", "failed", "cancelled"], typing.Any
]
