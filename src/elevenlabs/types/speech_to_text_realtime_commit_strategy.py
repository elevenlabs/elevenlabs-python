from __future__ import annotations
import typing
from typing import Any

SpeechToTextRealtimeCommitStrategy = typing.Union[
    typing.Literal["manual", "vad", "turn_prediction"], typing.Any
]
