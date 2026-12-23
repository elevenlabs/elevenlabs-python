from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Union
from .utils.base_model import BaseModel
from .billing_period import BillingPeriod
from .reception_grant_reason import ReceptionGrantReason
from .reseller_period_tier import ResellerPeriodTier
from .reseller_period_counters import ResellerPeriodCounters


class ReceptionResellerBillingPeriod(BaseModel):
    """ReceptionResellerBillingPeriod

    :param billing_cycle_id: billing_cycle_id
    :type billing_cycle_id: str
    :param billing_period: An annual term has one period per monthly allowance.
    :type billing_period: BillingPeriod
    :param start_unix: start_unix
    :type start_unix: int
    :param end_unix: When the period closed; earlier than scheduled after a tier change.
    :type end_unix: int
    :param closed_by: Why a period ended. Stripe values map from ``invoice.billing_reason``.
    :type closed_by: ReceptionGrantReason
    :param tier: tier
    :type tier: ResellerPeriodTier
    :param counters: counters
    :type counters: ResellerPeriodCounters
    """

    billing_cycle_id: str
    billing_period: BillingPeriod = Field(
        description="An annual term has one period per monthly allowance."
    )
    start_unix: int
    end_unix: int = Field(
        description="When the period closed; earlier than scheduled after a tier change."
    )
    closed_by: ReceptionGrantReason = Field(
        description="Why a period ended. Stripe values map from ``invoice.billing_reason``."
    )
    tier: ResellerPeriodTier
    counters: ResellerPeriodCounters
