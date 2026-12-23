from __future__ import annotations
import typing
from typing import Any

CallResult = typing.Union[
    typing.Literal["answered", "voicemail", "busy", "no_answer", "failed"], typing.Any
]
