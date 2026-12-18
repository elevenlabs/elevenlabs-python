from __future__ import annotations
import typing
from typing import Any

AsrProvider = typing.Union[
    typing.Literal[
        "elevenlabs",
        "scribe_realtime",
        "scribe_v2_turbo",
        "scribe_v3_live",
        "scribe_v3_live_medical",
    ],
    typing.Any,
]
