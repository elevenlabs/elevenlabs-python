from __future__ import annotations
import typing
from typing import Any

TwilioAnsweredBy = typing.Union[
    typing.Literal[
        "human",
        "fax",
        "unknown",
        "machine_start",
        "machine_end_beep",
        "machine_end_silence",
        "machine_end_other",
    ],
    typing.Any,
]
