from __future__ import annotations
import typing
from typing import Any

IdentityVerificationMethod = typing.Union[
    typing.Literal[
        "unverified", "workspace_asserted", "provider_asserted", "challenge_verified"
    ],
    typing.Any,
]
