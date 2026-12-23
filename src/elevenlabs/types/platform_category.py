from __future__ import annotations
import typing
from typing import Any

PlatformCategory = typing.Union[
    typing.Literal[
        "voice",
        "silence",
        "burst",
        "asr",
        "text_message",
        "reception",
        "v3_addon",
        "v4_addon",
        "rag_addon",
        "other",
    ],
    typing.Any,
]
