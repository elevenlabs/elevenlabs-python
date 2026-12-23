from __future__ import annotations
import typing
from typing import Any

AgentDeploymentSource = typing.Union[
    typing.Literal["manual", "branch_merge", "duplicate"], typing.Any
]
