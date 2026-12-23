from __future__ import annotations
import typing
from typing import Any

PostCallWebhookType = typing.Union[
    typing.Literal["transcript", "unredacted_transcript", "audio", "unredacted_audio"],
    typing.Any,
]
