from __future__ import annotations
import typing
from typing import Any

CampaignStatus = typing.Union[
    typing.Literal[
        "draft",
        "active",
        "paused",
        "stopping",
        "stopped",
        "completed",
        "failed",
        "attention",
    ],
    typing.Any,
]
