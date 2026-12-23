from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Union
from typing import Dict
from typing import List
from .utils.base_model import BaseModel
from .time_range_model import TimeRangeModel


class WorkingHours(BaseModel):
    """WorkingHours

    :param hours: Open time ranges per day of the week, keyed 0 (Monday) to 6 (Sunday). A day with no ranges is closed., defaults to None
    :type hours: Dict[str, List[TimeRangeModel]], optional
    :param timezone: Timezone of these hours. Null uses the business's timezone., defaults to None
    :type timezone: str, optional
    """

    hours: Optional[Dict[str, List[TimeRangeModel]]] = Field(
        default=None,
        description="Open time ranges per day of the week, keyed 0 (Monday) to 6 (Sunday). A day with no ranges is closed.",
    )
    timezone: Optional[str] = Field(
        default=None,
        description="Timezone of these hours. Null uses the business's timezone.",
    )
