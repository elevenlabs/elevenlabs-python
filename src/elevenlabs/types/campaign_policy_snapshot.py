from __future__ import annotations
from typing import List
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Union
from .utils.base_model import BaseModel
from .retry_policy import RetryPolicy
from .calling_period_policy import CallingPeriodPolicy
from .date_override_policy import DateOverridePolicy
from .data_collection_policy import DataCollectionPolicy
from .followup_context_policy import FollowupContextPolicy


class CampaignPolicySnapshot(BaseModel):
    """The policy the campaign took when it was created, laid out like a submitted `policy`.

    :param timezone: timezone
    :type timezone: str
    :param retry: retry
    :type retry: RetryPolicy
    :param calling_periods: calling_periods
    :type calling_periods: List[CallingPeriodPolicy]
    :param date_overrides: date_overrides, defaults to None
    :type date_overrides: List[DateOverridePolicy], optional
    :param data_collection: data_collection
    :type data_collection: DataCollectionPolicy
    :param followup_context: Which `campaign__` dynamic variables follow-up calls get.
    :type followup_context: FollowupContextPolicy
    """

    timezone: str
    retry: RetryPolicy
    calling_periods: List[CallingPeriodPolicy]
    date_overrides: Optional[List[DateOverridePolicy]] = Field(default=None)
    data_collection: DataCollectionPolicy
    followup_context: FollowupContextPolicy = Field(
        description="Which `campaign__` dynamic variables follow-up calls get."
    )
