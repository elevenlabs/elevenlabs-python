from __future__ import annotations
from typing import List
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Union
from .utils.base_model import BaseModel
from .reseller_invoice_status import ResellerInvoiceStatus
from .reseller_invoice_line import ResellerInvoiceLine


class ResellerInvoiceDetail(BaseModel):
    """ResellerInvoiceDetail

    :param invoice_id: invoice_id
    :type invoice_id: str
    :param workspace_id: The workspace this charge paid for.
    :type workspace_id: str
    :param workspace_name: workspace_name
    :type workspace_name: str
    :param status: `open` while the card is still being retried; `void` once retries ran out and the workspace's plan was ended.
    :type status: ResellerInvoiceStatus
    :param amount_cents: Invoice total, in the currency's minor unit.
    :type amount_cents: int
    :param currency: currency
    :type currency: str
    :param created_unix: created_unix
    :type created_unix: int
    :param paid_unix: paid_unix, defaults to None
    :type paid_unix: int, optional
    :param pay_url: Stripe's hosted payment page, only while open., defaults to None
    :type pay_url: str, optional
    :param pdf_url: pdf_url, defaults to None
    :type pdf_url: str, optional
    :param lines: lines
    :type lines: List[ResellerInvoiceLine]
    """

    invoice_id: str
    workspace_id: Optional[str] = Field(
        description="The workspace this charge paid for."
    )
    workspace_name: str
    status: ResellerInvoiceStatus = Field(
        description="`open` while the card is still being retried; `void` once retries ran out and the workspace's plan was ended."
    )
    amount_cents: int = Field(
        description="Invoice total, in the currency's minor unit."
    )
    currency: str
    created_unix: int
    paid_unix: Optional[int] = Field(default=None)
    pay_url: Optional[str] = Field(
        default=None, description="Stripe's hosted payment page, only while open."
    )
    pdf_url: Optional[str] = Field(default=None)
    lines: List[ResellerInvoiceLine]
