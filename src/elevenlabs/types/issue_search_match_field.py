from __future__ import annotations
import typing
from typing import Any

IssueSearchMatchField = typing.Union[
    typing.Literal["title", "description", "comment", "turn_comment"], typing.Any
]
