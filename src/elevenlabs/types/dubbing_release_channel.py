from __future__ import annotations
import typing
from typing import Any

DubbingReleaseChannel = typing.Union[
    typing.Literal["stable", "release", "experimental"], typing.Any
]
