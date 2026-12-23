from __future__ import annotations
import typing
from typing import Any

EndProcedureToolErrorStatus = typing.Union[
    typing.Literal["not_found", "invalid_id", "not_active"], typing.Any
]
