from __future__ import annotations
import typing
from typing import Any

PostCallWebhookDeliveryReason = typing.Union[
    typing.Literal[
        "not_configured",
        "webhook_disabled",
        "webhook_auto_disabled",
        "webhook_not_found",
        "configuration_error",
        "redaction_failed",
        "persistent_session",
        "no_audio",
        "internal_error",
        "timeout",
        "connection_error",
        "http_error",
        "retry_queue_full",
    ],
    typing.Any,
]
