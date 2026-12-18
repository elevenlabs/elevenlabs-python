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


class AgentPolicyOverrideOutput(BaseModel):
    """Each section set here replaces the whole matching section of the policy.

    :param timezone: timezone, defaults to None
    :type timezone: str, optional
    :param retry: retry, defaults to None
    :type retry: RetryPolicy, optional
    :param calling_periods: calling_periods, defaults to None
    :type calling_periods: List[CallingPeriod], optional
    :param date_overrides: Replaces the inherited date overrides; unset inherits them and an empty list clears them., defaults to None
    :type date_overrides: List[DateOverride], optional
    :param data_collection: data_collection, defaults to None
    :type data_collection: DataCollectionConfig, optional
    :param followup_context: followup_context, defaults to None
    :type followup_context: FollowupContextPolicy, optional
    """

    timezone: Optional[str] = Field(default=None)
    retry: Optional[RetryPolicy] = Field(default=None)
    calling_periods: Optional[List[CallingPeriod]] = Field(default=None)
    date_overrides: Optional[List[DateOverride]] = Field(
        default=None,
        description="Replaces the inherited date overrides; unset inherits them and an empty list clears them.",
    )
    data_collection: Optional[DataCollectionConfig] = Field(default=None)
    followup_context: Optional[FollowupContextPolicy] = Field(default=None)
