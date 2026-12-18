from __future__ import annotations
import typing
from typing import Any

ExperimentAssignmentSource = typing.Union[
    typing.Literal["server_branch", "client_declared"], typing.Any
]
