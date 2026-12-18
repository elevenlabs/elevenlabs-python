from __future__ import annotations
import typing
from typing import Any

BulkOperationStatus = typing.Union[
    typing.Literal[
        "pending", "running", "completed", "completed_with_errors", "failed"
    ],
    typing.Any,
]
