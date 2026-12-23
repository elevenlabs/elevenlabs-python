from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel


class TicketTagResponse(BaseModel):
    """TicketTagResponse

    :param id: id
    :type id: str
    :param name: name
    :type name: str
    :param archived: archived
    :type archived: bool
    """

    id: str
    name: str
    archived: bool
