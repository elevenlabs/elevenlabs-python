from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Union
from .utils.base_model import BaseModel
from .priority_intent import PriorityIntent


class ReceptionConversationAnalysis(BaseModel):
    """ReceptionConversationAnalysis

    :param title: title
    :type title: str
    :param summary: summary
    :type summary: str
    :param intent: What the caller wanted, e.g. Book Appointment.
    :type intent: str
    :param priority: priority
    :type priority: PriorityIntent
    :param is_spam: As the app's Spam view shows it: the owner's own decision when they made one, else the call analysis', which never counts an emergency or a call that produced a booking, order or quote.
    :type is_spam: bool
    """

    title: Optional[str]
    summary: Optional[str]
    intent: Optional[str] = Field(
        description="What the caller wanted, e.g. Book Appointment."
    )
    priority: Optional[PriorityIntent]
    is_spam: bool = Field(
        description="As the app's Spam view shows it: the owner's own decision when they made one, else the call analysis', which never counts an emergency or a call that produced a booking, order or quote."
    )
