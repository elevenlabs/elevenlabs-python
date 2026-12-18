from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Union
from .utils.base_model import BaseModel
from .post_call_webhook_delivery_status import PostCallWebhookDeliveryStatus
from .post_call_webhook_delivery_reason import PostCallWebhookDeliveryReason


class PostCallWebhookDelivery(BaseModel):
    """PostCallWebhookDelivery

    :param status: status
    :type status: PostCallWebhookDeliveryStatus
    :param reason: Why the webhook was skipped or its last attempt failed.
    :type reason: PostCallWebhookDeliveryReason
    :param http_status_code: The status code the endpoint answered with.
    :type http_status_code: int
    :param webhook_id: The webhook the event is sent to; unset when none is configured.
    :type webhook_id: str
    :param attempts: Number of the latest delivery attempt, including a retry skipped or failed before sending; 0 when the first attempt was skipped or failed before sending.
    :type attempts: int
    :param updated_at_unix_secs: When this status was recorded.
    :type updated_at_unix_secs: int
    """

    status: PostCallWebhookDeliveryStatus
    reason: Optional[PostCallWebhookDeliveryReason] = Field(
        description="Why the webhook was skipped or its last attempt failed."
    )
    http_status_code: Optional[int] = Field(
        description="The status code the endpoint answered with."
    )
    webhook_id: Optional[str] = Field(
        description="The webhook the event is sent to; unset when none is configured."
    )
    attempts: int = Field(
        description="Number of the latest delivery attempt, including a retry skipped or failed before sending; 0 when the first attempt was skipped or failed before sending."
    )
    updated_at_unix_secs: int = Field(description="When this status was recorded.")
