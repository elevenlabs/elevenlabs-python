from __future__ import annotations
from typing import List
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Union
from typing import Dict
from .utils.base_model import BaseModel
from .reception_reseller_billing_period import ReceptionResellerBillingPeriod


class ReceptionResellerWorkspaceBillingPeriods(BaseModel):
    """ReceptionResellerWorkspaceBillingPeriods

    :param workspace_id: workspace_id
    :type workspace_id: str
    :param business_name: business_name
    :type business_name: str
    :param metadata: Your own key-value pairs for the workspace., defaults to None
    :type metadata: Dict[str, str], optional
    :param periods: Closed periods, newest first.
    :type periods: List[ReceptionResellerBillingPeriod]
    """

    workspace_id: str
    business_name: str
    metadata: Optional[Dict[str, str]] = Field(
        default=None, description="Your own key-value pairs for the workspace."
    )
    periods: List[ReceptionResellerBillingPeriod] = Field(
        description="Closed periods, newest first."
    )
