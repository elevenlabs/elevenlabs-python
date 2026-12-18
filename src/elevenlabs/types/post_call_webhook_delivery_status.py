from __future__ import annotations
import typing
from typing import Any

PostCallWebhookDeliveryStatus = typing.Union[
    typing.Literal["delivered", "retrying", "failed", "skipped"], typing.Any
]
