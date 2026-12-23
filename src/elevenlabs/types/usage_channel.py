from __future__ import annotations
import typing
from typing import Any

UsageChannel = typing.Union[
    typing.Literal["phone", "web_voice", "human_first", "chat_message"], typing.Any
]
