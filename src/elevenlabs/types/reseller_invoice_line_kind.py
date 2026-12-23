from __future__ import annotations
import typing
from typing import Any

ResellerInvoiceLineKind = typing.Union[
    typing.Literal["plan", "telephony", "overage", "proration", "adjustment"],
    typing.Any,
]
