from __future__ import annotations
import typing
from typing import Any

DecisionDisposition = typing.Union[
    typing.Literal[
        "completed",
        "retry_queued",
        "callback_queued",
        "redirect_queued",
        "attention",
        "cancelled",
        "do_not_call",
        "suppressed",
        "window_suspended",
        "attempt_ceiling_reached",
        "callback_ceiling_reached",
        "redirect_ceiling_reached",
        "callback_time_invalid",
        "redirect_number_invalid",
        "couldnt_process",
        "suppressed_do_not_call",
        "suppressed_after_stop",
        "permission_not_granted",
        "permission_declined",
        "permission_request_blocked",
        "permission_expired",
    ],
    typing.Any,
]
