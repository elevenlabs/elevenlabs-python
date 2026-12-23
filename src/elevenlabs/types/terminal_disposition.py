from __future__ import annotations
import typing
from typing import Any

TerminalDisposition = typing.Union[
    typing.Literal[
        "campaign_ended",
        "removed",
        "do_not_call",
        "completed",
        "cancelled",
        "suppressed",
        "attempt_ceiling_reached",
        "callback_ceiling_reached",
        "redirect_ceiling_reached",
        "permission_not_granted",
        "permission_declined",
        "permission_request_blocked",
        "permission_expired",
        "callback_time_invalid",
        "redirect_number_invalid",
        "couldnt_process",
    ],
    typing.Any,
]
