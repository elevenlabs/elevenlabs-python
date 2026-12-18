from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel
from .webhook_types import WebhookTypes


class BodySendTestWebhookEventV1WorkspaceWebhooksWebhookIdTestPost(BaseModel):
    """BodySendTestWebhookEventV1WorkspaceWebhooksWebhookIdTestPost

    :param webhook_type: webhook_type
    :type webhook_type: WebhookTypes
    """

    webhook_type: WebhookTypes
