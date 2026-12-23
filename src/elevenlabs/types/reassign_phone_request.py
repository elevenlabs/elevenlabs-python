from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel


class ReassignPhoneRequest(BaseModel):
    """Body for attaching a phone number to a different receptionist.

    :param customer_facing_agent_id: The receptionist that answers calls to the number from now on.
    :type customer_facing_agent_id: str
    """

    customer_facing_agent_id: str = Field(
        description="The receptionist that answers calls to the number from now on."
    )
