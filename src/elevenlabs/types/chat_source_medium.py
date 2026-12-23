from __future__ import annotations
import typing
from typing import Any

ChatSourceMedium = typing.Union[
    typing.Literal["audio", "dtmf", "text", "image", "file"], typing.Any
]
