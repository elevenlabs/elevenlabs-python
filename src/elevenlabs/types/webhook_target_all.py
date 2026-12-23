from __future__ import annotations
import typing
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel

WebhookTargetAllType = typing.Union[typing.Literal["all"], typing.Any]


class WebhookTargetAll(BaseModel):
    """Deliver the result to all of the workspace's configured flows webhooks.

    :param type: Send the result to all of the workspace's configured flows webhooks.
    :type type: WebhookTargetAllType
    """

    type: WebhookTargetAllType = Field(
        default="all",
        description="Send the result to all of the workspace's configured flows webhooks.",
    )
