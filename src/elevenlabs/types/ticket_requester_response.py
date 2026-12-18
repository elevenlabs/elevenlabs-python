from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Union
from .utils.base_model import BaseModel


class TicketRequesterResponse(BaseModel):
    """TicketRequesterResponse

    :param id: id
    :type id: str
    :param first_name: first_name
    :type first_name: str
    :param last_name: last_name
    :type last_name: str
    :param full_name: full_name
    :type full_name: str
    :param email: email
    :type email: str
    """

    id: str
    first_name: Optional[str]
    last_name: Optional[str]
    full_name: Optional[str]
    email: Optional[str]
