from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel
from .ticket_message_event_response import TicketMessageEventResponse


class CreateTicketMessageResponse(BaseModel):
    """CreateTicketMessageResponse

    :param ticket_id: ticket_id
    :type ticket_id: str
    :param event: event
    :type event: TicketMessageEventResponse
    """

    ticket_id: str
    event: TicketMessageEventResponse
