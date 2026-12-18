from __future__ import annotations
import typing
from typing import Any

EvaluationResultFilter = typing.Union[
    typing.Literal["success", "failure", "unknown", "error"], typing.Any
]
