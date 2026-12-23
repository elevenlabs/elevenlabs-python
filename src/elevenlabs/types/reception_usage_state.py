from __future__ import annotations
import typing
from typing import Any

ReceptionUsageState = typing.Union[
    typing.Literal["within_allowance", "overage", "stopped"], typing.Any
]
