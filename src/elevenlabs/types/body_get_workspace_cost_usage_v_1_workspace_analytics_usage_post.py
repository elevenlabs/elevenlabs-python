from __future__ import annotations
import typing
from typing import List
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Union
from .utils.base_model import BaseModel
from .metronome_usage_column_filter import MetronomeUsageColumnFilter

BodyGetWorkspaceCostUsageV1WorkspaceAnalyticsUsagePostGroupByItem = typing.Union[
    typing.Literal[
        "model",
        "request_source",
        "fiat_charge_type",
        "fiat_currency",
        "user_id",
        "hashed_xi_api_key",
        "region",
        "reporting_workspace_id",
        "billing_group_id",
        "product_type",
        "surface",
        "actor",
    ],
    typing.Any,
]


class BodyGetWorkspaceCostUsageV1WorkspaceAnalyticsUsagePost(BaseModel):
    """BodyGetWorkspaceCostUsageV1WorkspaceAnalyticsUsagePost

    :param start_time: Start of the time range as a Unix timestamp in milliseconds. Must be at least 2020-01-01.
    :type start_time: int
    :param end_time: End of the time range as a Unix timestamp in milliseconds. Must be at least 2020-01-01.
    :type end_time: int
    :param interval_seconds: Bucket size in seconds, in whole UTC days. Pass 86400 for daily buckets or 604800 for weekly buckets, which start on Monday.
    :type interval_seconds: int
    :param group_by: group_by, defaults to None
    :type group_by: List[BodyGetWorkspaceCostUsageV1WorkspaceAnalyticsUsagePostGroupByItem], optional
    :param filters: filters, defaults to None
    :type filters: List[MetronomeUsageColumnFilter], optional
    """

    start_time: int = Field(
        description="Start of the time range as a Unix timestamp in milliseconds. Must be at least 2020-01-01."
    )
    end_time: int = Field(
        description="End of the time range as a Unix timestamp in milliseconds. Must be at least 2020-01-01."
    )
    interval_seconds: int = Field(
        description="Bucket size in seconds, in whole UTC days. Pass 86400 for daily buckets or 604800 for weekly buckets, which start on Monday."
    )
    group_by: Optional[
        List[BodyGetWorkspaceCostUsageV1WorkspaceAnalyticsUsagePostGroupByItem]
    ] = Field(default=None)
    filters: Optional[List[MetronomeUsageColumnFilter]] = Field(default=None)
