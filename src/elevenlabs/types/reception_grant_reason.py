from __future__ import annotations
import typing
from typing import Any

ReceptionGrantReason = typing.Union[
    typing.Literal[
        "new_subscription",
        "renewal",
        "tier_change",
        "annual_refresh",
        "trial",
        "admin",
        "subscription_ended",
    ],
    typing.Any,
]
