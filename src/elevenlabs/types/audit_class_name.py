from __future__ import annotations
import typing
from typing import Any

AuditClassName = typing.Union[
    typing.Literal[
        "Account Change",
        "Authentication",
        "Entity Management",
        "User Access Management",
        "Group Management",
    ],
    typing.Any,
]
