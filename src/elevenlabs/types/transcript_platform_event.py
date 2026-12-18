from __future__ import annotations
import typing
from typing import Any

TranscriptPlatformEvent = typing.Union[
    typing.Literal["user_turn_timeout", "skip_turn_wait_elapsed", "turn_stopped"],
    typing.Any,
]
