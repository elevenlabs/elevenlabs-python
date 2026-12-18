from __future__ import annotations
import typing
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Union
from .utils.base_model import BaseModel

AssignResellerTierRequestBillingPeriod = typing.Union[
    typing.Literal["monthly_period", "annual_period"], typing.Any
]


class AssignResellerTierRequest(BaseModel):
    """Put a workspace with no subscription onto one of the reseller's tiers.

    :param tier_id: tier_id
    :type tier_id: str
    :param billing_period: billing_period, defaults to None
    :type billing_period: AssignResellerTierRequestBillingPeriod, optional
    :param idempotency_key: Client-generated key that makes a retry safe. The same key and body within 24 hours returns the first result without running again. While that first request is still running, a retry gets 409 `idempotency_key_in_progress`; a different body with the same key gets 400 `idempotency_key_reused`. A request that fails is not saved, so it can be retried with the same key., defaults to None
    :type idempotency_key: str, optional
    """

    tier_id: str
    billing_period: Optional[AssignResellerTierRequestBillingPeriod] = Field(
        default=None
    )
    idempotency_key: Optional[str] = Field(
        default=None,
        description="Client-generated key that makes a retry safe. The same key and body within 24 hours returns the first result without running again. While that first request is still running, a retry gets 409 `idempotency_key_in_progress`; a different body with the same key gets 400 `idempotency_key_reused`. A request that fails is not saved, so it can be retried with the same key.",
    )
