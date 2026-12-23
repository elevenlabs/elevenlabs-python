from __future__ import annotations
from typing import List
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Union
from .utils.base_model import BaseModel
from .ticket_requester_response import TicketRequesterResponse


class PaginatedResultTicketRequesterResponse(BaseModel):
    """PaginatedResultTicketRequesterResponse

    :param results: results
    :type results: List[TicketRequesterResponse]
    :param next_cursor: next_cursor
    :type next_cursor: str
    :param has_more: has_more, defaults to None
    :type has_more: bool, optional
    """

    results: List[TicketRequesterResponse]
    next_cursor: Optional[str]
    has_more: Optional[bool] = Field(default=None)
