from __future__ import annotations
import typing
from typing import Any

TopicSortBy = typing.Union[
    typing.Literal["conversations", "sentiment", "success_rate", "frustration"],
    typing.Any,
]
