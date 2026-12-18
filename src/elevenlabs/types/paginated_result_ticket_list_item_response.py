from __future__ import annotations
from typing import List
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Union
from .utils.base_model import BaseModel
from .ticket_list_item_response import TicketListItemResponse


class PaginatedResultTicketListItemResponse(BaseModel):
    """PaginatedResultTicketListItemResponse

    :param results: results
    :type results: List[TicketListItemResponse]
    :param next_cursor: next_cursor
    :type next_cursor: str
    :param has_more: has_more, defaults to None
    :type has_more: bool, optional
    """

    results: List[TicketListItemResponse]
    next_cursor: Optional[str]
    has_more: Optional[bool] = Field(default=None)
