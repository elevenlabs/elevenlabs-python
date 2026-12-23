from __future__ import annotations
import typing
from typing import Any

TtsModelFamily = typing.Union[
    typing.Literal[
        "turbo", "flash", "multilingual", "v3_conversational", "v4", "v4_turbo"
    ],
    typing.Any,
]
