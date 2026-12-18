from __future__ import annotations
import typing
from typing import Any

EndProcedureCompletionBehavior = typing.Union[
    typing.Literal["continue", "end_turn"], typing.Any
]
