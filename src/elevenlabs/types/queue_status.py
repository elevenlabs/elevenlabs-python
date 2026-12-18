from __future__ import annotations
import typing
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel

QueueStatusQueueStatusEventStatus = typing.Union[
    typing.Literal["waiting", "admitted", "timed_out"], typing.Any
]


class QueueStatusQueueStatusEvent(BaseModel):
    """Data for concurrency wait-queue status events.

    :param status: status
    :type status: QueueStatusQueueStatusEventStatus
    """

    status: QueueStatusQueueStatusEventStatus


QueueStatusType = typing.Union[typing.Literal["queue_status"], typing.Any]


class QueueStatus(BaseModel):
    """Status of a caller held in the concurrency wait queue. Sent once when the wait starts (`waiting`) and once when it ends: `admitted` when the caller is connected to the agent, or `timed_out` right before the connection is closed with code 4300. Hold audio arrives as regular `audio` events while the caller waits.

    :param queue_status_event: Data for concurrency wait-queue status events.
    :type queue_status_event: QueueStatusQueueStatusEvent
    :param type: type, defaults to None
    :type type: QueueStatusType, optional
    """

    queue_status_event: QueueStatusQueueStatusEvent = Field(
        description="Data for concurrency wait-queue status events."
    )
    type: Optional[QueueStatusType] = Field(default=None)
