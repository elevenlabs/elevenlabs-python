from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Union
from .utils.base_model import BaseModel


class ResellerWorkspaceOnboardingResponse(BaseModel):
    """ResellerWorkspaceOnboardingResponse

    :param onboarding_completed_at_unix: onboarding_completed_at_unix
    :type onboarding_completed_at_unix: int
    :param customer_facing_agent_id: The receptionist onboarding created or promoted.
    :type customer_facing_agent_id: str
    """

    onboarding_completed_at_unix: Optional[int]
    customer_facing_agent_id: str = Field(
        description="The receptionist onboarding created or promoted."
    )
