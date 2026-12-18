from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Union
from .utils.base_model import BaseModel


class AlertingMonitorConfig(BaseModel):
    """AlertingMonitorConfig

    :param enabled: Whether this monitor is enabled and can notify, defaults to None
    :type enabled: bool, optional
    :param threshold: Failure rate threshold at which this monitor can notify., defaults to None
    :type threshold: float, optional
    :param relative_increase_threshold: Relative increase over the trailing baseline at which this monitor can notify (0.2 = 20% above baseline, 0 = any failure). For conversation_volume_drop it is the share of the usual volume that must be missing, between 0.1 and 0.9 (0.5 = half)., defaults to None
    :type relative_increase_threshold: float, optional
    :param min_failure_count: Minimum failures in the window before this monitor can fire., defaults to None
    :type min_failure_count: int, optional
    :param min_history_bucket_count: Minimum trailing buckets with traffic before spike detection can fire., defaults to None
    :type min_history_bucket_count: int, optional
    :param min_sample_count: Minimum samples in the window before this monitor can fire., defaults to None
    :type min_sample_count: int, optional
    :param suspect_trigger_threshold: How many suspect buckets within the lookback window are required to promote a suspect to an alert., defaults to None
    :type suspect_trigger_threshold: int, optional
    :param auto_resolve_after_inactive_minutes: How many minutes an alert can stay inactive before it is auto-resolved., defaults to None
    :type auto_resolve_after_inactive_minutes: int, optional
    """

    enabled: Optional[bool] = Field(
        default=None, description="Whether this monitor is enabled and can notify"
    )
    threshold: Optional[float] = Field(
        default=None,
        description="Failure rate threshold at which this monitor can notify.",
    )
    relative_increase_threshold: Optional[float] = Field(
        default=None,
        description="Relative increase over the trailing baseline at which this monitor can notify (0.2 = 20% above baseline, 0 = any failure). For conversation_volume_drop it is the share of the usual volume that must be missing, between 0.1 and 0.9 (0.5 = half).",
    )
    min_failure_count: Optional[int] = Field(
        default=None,
        description="Minimum failures in the window before this monitor can fire.",
    )
    min_history_bucket_count: Optional[int] = Field(
        default=None,
        description="Minimum trailing buckets with traffic before spike detection can fire.",
    )
    min_sample_count: Optional[int] = Field(
        default=None,
        description="Minimum samples in the window before this monitor can fire.",
    )
    suspect_trigger_threshold: Optional[int] = Field(
        default=None,
        description="How many suspect buckets within the lookback window are required to promote a suspect to an alert.",
    )
    auto_resolve_after_inactive_minutes: Optional[int] = Field(
        default=None,
        description="How many minutes an alert can stay inactive before it is auto-resolved.",
    )
