from __future__ import annotations
from typing import List
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Union
from .utils.base_model import BaseModel
from .reseller_upcoming_payment import ResellerUpcomingPayment


class ResellerUpcomingPaymentsResponse(BaseModel):
    """ResellerUpcomingPaymentsResponse

    :param payments: payments
    :type payments: List[ResellerUpcomingPayment]
    """

    payments: List[ResellerUpcomingPayment]
