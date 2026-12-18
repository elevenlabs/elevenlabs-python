from __future__ import annotations
import typing
from typing import Any

KnowledgeSourceStatus = typing.Union[
    typing.Literal["processing", "ready", "error"], typing.Any
]
