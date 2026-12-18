from __future__ import annotations
from typing import List
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Union
from .utils.base_model import BaseModel
from .ticket_sla_policy_target_output import TicketSlaPolicyTargetOutput


class TicketSlaPolicyResponse(BaseModel):
    """TicketSlaPolicyResponse

    :param id: id
    :type id: str
    :param name: name
    :type name: str
    :param description: description
    :type description: str
    :param targets: targets
    :type targets: List[TicketSlaPolicyTargetOutput]
    :param archived: archived
    :type archived: bool
    :param created_at_unix_secs: created_at_unix_secs
    :type created_at_unix_secs: int
    :param updated_at_unix_secs: updated_at_unix_secs
    :type updated_at_unix_secs: int
    """

    id: str
    name: str
    description: Optional[str]
    targets: List[TicketSlaPolicyTargetOutput]
    archived: bool
    created_at_unix_secs: int
    updated_at_unix_secs: int
