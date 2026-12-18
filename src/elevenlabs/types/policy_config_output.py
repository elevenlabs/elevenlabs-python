from __future__ import annotations
from typing import List
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Union
from .utils.base_model import BaseModel
from .retry_policy import RetryPolicy
from .calling_period import CallingPeriod
from .date_override import DateOverride
from .data_collection_config import DataCollectionConfig
from .followup_context_policy import FollowupContextPolicy


class PolicyConfigOutput(BaseModel):
    """PolicyConfigOutput

    :param timezone: IANA timezone the calling periods are read in., defaults to None
    :type timezone: str, optional
    :param retry: retry, defaults to None
    :type retry: RetryPolicy, optional
    :param calling_periods: The weekly windows calls may be placed in., defaults to None
    :type calling_periods: List[CallingPeriod], optional
    :param date_overrides: Local dates in `timezone` whose calling windows replace `calling_periods`. Date ranges may not overlap., defaults to None
    :type date_overrides: List[DateOverride], optional
    :param data_collection: The agent's data collection items that steer follow-up calls. Each defaults to the built-in item for its purpose; `null` turns it off., defaults to None
    :type data_collection: DataCollectionConfig, optional
    :param followup_context: Which `campaign__` dynamic variables follow-up calls get., defaults to None
    :type followup_context: FollowupContextPolicy, optional
    """

    timezone: Optional[str] = Field(
        default=None, description="IANA timezone the calling periods are read in."
    )
    retry: Optional[RetryPolicy] = Field(default=None)
    calling_periods: Optional[List[CallingPeriod]] = Field(
        default=None, description="The weekly windows calls may be placed in."
    )
    date_overrides: Optional[List[DateOverride]] = Field(
        default=None,
        description="Local dates in `timezone` whose calling windows replace `calling_periods`. Date ranges may not overlap.",
    )
    data_collection: Optional[DataCollectionConfig] = Field(
        default=None,
        description="The agent's data collection items that steer follow-up calls. Each defaults to the built-in item for its purpose; `null` turns it off.",
    )
    followup_context: Optional[FollowupContextPolicy] = Field(
        default=None,
        description="Which `campaign__` dynamic variables follow-up calls get.",
    )
