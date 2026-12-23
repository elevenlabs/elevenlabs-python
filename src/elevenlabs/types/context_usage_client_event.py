from __future__ import annotations
import typing
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel
from .context_usage_client_event_data import ContextUsageClientEventData

ContextUsageClientEventType = typing.Union[typing.Literal["context_usage"], typing.Any]


class ContextUsageClientEvent(BaseModel):
    """ContextUsageClientEvent

    :param context_usage_event: context_usage_event
    :type context_usage_event: ContextUsageClientEventData
    :param type: type, defaults to None
    :type type: ContextUsageClientEventType, optional
    """

    context_usage_event: ContextUsageClientEventData
    type: Optional[ContextUsageClientEventType] = Field(default=None)
