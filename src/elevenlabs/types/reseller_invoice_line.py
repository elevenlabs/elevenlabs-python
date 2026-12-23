from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Union
from .utils.base_model import BaseModel
from .reseller_invoice_line_kind import ResellerInvoiceLineKind


class ResellerInvoiceLine(BaseModel):
    """One line of the workspace's invoice; an `adjustment` line covers any remainder, so lines sum to the charge.

    :param kind: kind
    :type kind: ResellerInvoiceLineKind
    :param description: description
    :type description: str
    :param quantity: quantity, defaults to None
    :type quantity: int, optional
    :param amount_cents: Negative for a proration credit.
    :type amount_cents: int
    :param period_start_unix: period_start_unix
    :type period_start_unix: int
    :param period_end_unix: period_end_unix
    :type period_end_unix: int
    """

    kind: ResellerInvoiceLineKind
    description: str
    quantity: Optional[int] = Field(default=None)
    amount_cents: int = Field(description="Negative for a proration credit.")
    period_start_unix: int
    period_end_unix: int
