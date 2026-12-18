from __future__ import annotations
import typing
from typing import Any

ConflictSection = typing.Union[
    typing.Literal[
        "conversation_config", "platform_settings", "procedures", "workflow"
    ],
    typing.Any,
]
