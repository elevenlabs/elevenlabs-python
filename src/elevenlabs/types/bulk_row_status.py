from __future__ import annotations
import typing
from typing import Any

BulkRowStatus = typing.Union[
    typing.Literal["pending", "running", "succeeded", "failed"], typing.Any
]
