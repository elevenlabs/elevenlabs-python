from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel


class CreateTicketTagRequest(BaseModel):
    """CreateTicketTagRequest

    :param name: name
    :type name: str
    """

    name: str
