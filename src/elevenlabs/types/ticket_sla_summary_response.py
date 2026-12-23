from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel
from .sla_metric import SlaMetric


class TicketSlaSummaryResponse(BaseModel):
    """TicketSlaSummaryResponse

    :param metric: metric
    :type metric: SlaMetric
    :param duration_secs: duration_secs
    :type duration_secs: int
    :param started_at_unix_secs: started_at_unix_secs
    :type started_at_unix_secs: int
    :param due_at_unix_secs: due_at_unix_secs
    :type due_at_unix_secs: int
    """

    metric: SlaMetric
    duration_secs: int
    started_at_unix_secs: int
    due_at_unix_secs: int
