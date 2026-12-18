from __future__ import annotations
import typing
from typing import Any

AgentDefinitionSource = typing.Union[
    typing.Literal["cli", "ui", "api", "template", "architect", "mcp", "unknown"],
    typing.Any,
]
