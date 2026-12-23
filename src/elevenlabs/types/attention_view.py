from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Union
from .utils.base_model import BaseModel
from .attention_status import AttentionStatus


class AttentionView(BaseModel):
    """AttentionView

    :param attention_id: attention_id
    :type attention_id: str
    :param campaign_id: campaign_id
    :type campaign_id: str
    :param reason: The cause, such as `agent_unavailable` or `phone_number_unavailable`.
    :type reason: str
    :param detail: What went wrong and how to fix it.
    :type detail: str
    :param status: status
    :type status: AttentionStatus
    :param retryable: Whether a retry places the calls the item holds back. Items that can't be retried are closed by resolving them.
    :type retryable: bool
    :param resolution: The note recorded on resolving the item.
    :type resolution: str
    :param created_at_unix: created_at_unix
    :type created_at_unix: int
    :param updated_at_unix: updated_at_unix
    :type updated_at_unix: int
    """

    attention_id: str
    campaign_id: str
    reason: str = Field(
        description="The cause, such as `agent_unavailable` or `phone_number_unavailable`."
    )
    detail: str = Field(description="What went wrong and how to fix it.")
    status: AttentionStatus
    retryable: bool = Field(
        description="Whether a retry places the calls the item holds back. Items that can't be retried are closed by resolving them."
    )
    resolution: Optional[str] = Field(
        description="The note recorded on resolving the item."
    )
    created_at_unix: int
    updated_at_unix: int
