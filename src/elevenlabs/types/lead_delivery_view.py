from __future__ import annotations
import typing
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Union
from .utils.base_model import BaseModel
from .batch_call_recipient_status import BatchCallRecipientStatus

LeadDeliveryViewStage = typing.Union[
    typing.Literal["queued", "sent", "delivered", "read", "replied", "failed"],
    typing.Any,
]


class LeadDeliveryView(BaseModel):
    """LeadDeliveryView

    :param status: status
    :type status: BatchCallRecipientStatus
    :param stage: The furthest the message got, or `failed` if sending it failed.
    :type stage: LeadDeliveryViewStage
    :param sent_at_unix: sent_at_unix
    :type sent_at_unix: int
    :param delivered_at_unix: delivered_at_unix
    :type delivered_at_unix: int
    :param read_at_unix: read_at_unix
    :type read_at_unix: int
    :param replied_at_unix: replied_at_unix
    :type replied_at_unix: int
    :param failed_at_unix: failed_at_unix
    :type failed_at_unix: int
    :param error_message: Why the message failed to reach the contact.
    :type error_message: str
    """

    status: BatchCallRecipientStatus
    stage: LeadDeliveryViewStage = Field(
        description="The furthest the message got, or `failed` if sending it failed."
    )
    sent_at_unix: Optional[int]
    delivered_at_unix: Optional[int]
    read_at_unix: Optional[int]
    replied_at_unix: Optional[int]
    failed_at_unix: Optional[int]
    error_message: Optional[str] = Field(
        description="Why the message failed to reach the contact."
    )
