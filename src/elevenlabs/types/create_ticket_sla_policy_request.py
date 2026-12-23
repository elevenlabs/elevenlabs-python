from __future__ import annotations
from typing import List
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Union
from .utils.base_model import BaseModel
from .ticket_sla_policy_target_input import TicketSlaPolicyTargetInput


class CreateTicketSlaPolicyRequest(BaseModel):
    """CreateTicketSlaPolicyRequest

    :param name: name
    :type name: str
    :param description: description, defaults to None
    :type description: str, optional
    :param targets: targets
    :type targets: List[TicketSlaPolicyTargetInput]
    """

    name: str
    description: Optional[str] = Field(default=None)
    targets: List[TicketSlaPolicyTargetInput]
