from __future__ import annotations
import typing
from typing import Any

WebhookOutcome = typing.Union[
    typing.Literal[
        "delivered",
        "failed_retry_scheduled",
        "failed_exhausted",
        "failed_no_retry",
        "failed_retry_error",
        "dropped_queue_full",
        "dropped_payload_too_large",
        "skipped_disabled",
        "not_sent_configuration",
    ],
    typing.Any,
]
