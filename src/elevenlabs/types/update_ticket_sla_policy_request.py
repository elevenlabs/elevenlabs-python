from __future__ import annotations
from typing import List
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Union
from .utils.base_model import BaseModel
from .ticket_sla_policy_target_input import TicketSlaPolicyTargetInput


class UpdateTicketSlaPolicyRequest(BaseModel):
    """UpdateTicketSlaPolicyRequest

    :param name: name, defaults to None
    :type name: str, optional
    :param description: description, defaults to None
    :type description: str, optional
    :param targets: targets, defaults to None
    :type targets: List[TicketSlaPolicyTargetInput], optional
    :param archived: archived, defaults to None
    :type archived: bool, optional
    """

    name: Optional[str] = Field(default=None)
    description: Optional[str] = Field(default=None)
    targets: Optional[List[TicketSlaPolicyTargetInput]] = Field(default=None)
    archived: Optional[bool] = Field(default=None)
