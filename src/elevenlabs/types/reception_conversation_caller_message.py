from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel
from .priority_intent import PriorityIntent


class ReceptionConversationCallerMessage(BaseModel):
    """ReceptionConversationCallerMessage

    :param message_id: message_id
    :type message_id: str
    :param body: body
    :type body: str
    :param from_name: from_name
    :type from_name: str
    :param from_phone: from_phone
    :type from_phone: str
    :param phone_verified: phone_verified
    :type phone_verified: bool
    :param label: What kind of message this is, e.g. Job request.
    :type label: str
    :param priority: priority
    :type priority: PriorityIntent
    :param created_at_unix: created_at_unix
    :type created_at_unix: int
    """

    message_id: str
    body: str
    from_name: str
    from_phone: str
    phone_verified: bool
    label: str = Field(description="What kind of message this is, e.g. Job request.")
    priority: PriorityIntent
    created_at_unix: int
