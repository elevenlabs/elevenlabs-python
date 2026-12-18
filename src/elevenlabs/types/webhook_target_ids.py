from __future__ import annotations
import typing
from typing import List
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel

WebhookTargetIdsType = typing.Union[typing.Literal["ids"], typing.Any]


class WebhookTargetIds(BaseModel):
    """Deliver the result to specific configured flows webhooks.

    :param type: Send the result to the listed flows webhooks.
    :type type: WebhookTargetIdsType
    :param ids: The IDs of the workspace flows webhooks to deliver the result to. Each must be one of the workspace's configured flows webhooks.
    :type ids: List[str]
    """

    type: WebhookTargetIdsType = Field(
        default="ids", description="Send the result to the listed flows webhooks."
    )
    ids: List[str] = Field(
        description="The IDs of the workspace flows webhooks to deliver the result to. Each must be one of the workspace's configured flows webhooks."
    )
