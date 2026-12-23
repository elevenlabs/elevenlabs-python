from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel
from .sla_metric import SlaMetric
from .ticket_priority import TicketPriority


class TicketSlaPolicyTargetInput(BaseModel):
    """TicketSlaPolicyTargetInput

    :param metric: metric
    :type metric: SlaMetric
    :param priority: priority, defaults to None
    :type priority: TicketPriority, optional
    :param duration_secs: duration_secs
    :type duration_secs: int
    """

    metric: SlaMetric
    priority: Optional[TicketPriority] = Field(default=None)
    duration_secs: int
