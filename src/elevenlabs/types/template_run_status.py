from __future__ import annotations
import typing
from typing import Any

TemplateRunStatus = typing.Union[
    typing.Literal["pending", "generating", "completed", "failed"], typing.Any
]
