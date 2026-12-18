from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Union
from .utils.base_model import BaseModel
from .sla_metric import SlaMetric
from .ticket_priority import TicketPriority


class TicketSlaPolicyTargetOutput(BaseModel):
    """TicketSlaPolicyTargetOutput

    :param metric: metric
    :type metric: SlaMetric
    :param priority: priority
    :type priority: TicketPriority
    :param duration_secs: duration_secs
    :type duration_secs: int
    """

    metric: SlaMetric
    priority: Optional[TicketPriority]
    duration_secs: int
