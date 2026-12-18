from __future__ import annotations
import typing
from typing import Any

CampaignConversationType = typing.Union[
    typing.Literal["initial", "retry", "callback", "redirect", "inbound"], typing.Any
]
