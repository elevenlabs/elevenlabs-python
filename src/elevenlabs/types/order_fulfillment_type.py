from __future__ import annotations
import typing
from typing import Any

OrderFulfillmentType = typing.Union[
    typing.Literal["pickup", "delivery", "digital"], typing.Any
]
