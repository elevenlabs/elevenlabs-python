from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Union
from .utils.base_model import BaseModel
from .webhook_outcome import WebhookOutcome


class WebhookSendResultResponseModel(BaseModel):
    """WebhookSendResultResponseModel

    :param delivery_id: The delivery ID, also sent in the ElevenLabs-Webhook-Delivery-Id header.
    :type delivery_id: str
    :param outcome: outcome
    :type outcome: WebhookOutcome
    :param response_code: The HTTP status your endpoint returned, if it answered.
    :type response_code: int
    :param latency_ms: How long your endpoint took to answer, in milliseconds.
    :type latency_ms: int
    :param response_content_type: The Content-Type your endpoint answered with, if it answered.
    :type response_content_type: str
    :param response_body_bytes: The size of your endpoint's response body in bytes, if it answered. The body itself is never stored or returned.
    :type response_body_bytes: int
    :param failure_origin: Where a failure came from: recipient, configuration, external_transport or timeout.
    :type failure_origin: str
    """

    delivery_id: str = Field(
        description="The delivery ID, also sent in the ElevenLabs-Webhook-Delivery-Id header."
    )
    outcome: WebhookOutcome
    response_code: Optional[int] = Field(
        description="The HTTP status your endpoint returned, if it answered."
    )
    latency_ms: Optional[int] = Field(
        description="How long your endpoint took to answer, in milliseconds."
    )
    response_content_type: Optional[str] = Field(
        description="The Content-Type your endpoint answered with, if it answered."
    )
    response_body_bytes: Optional[int] = Field(
        description="The size of your endpoint's response body in bytes, if it answered. The body itself is never stored or returned."
    )
    failure_origin: Optional[str] = Field(
        description="Where a failure came from: recipient, configuration, external_transport or timeout."
    )
