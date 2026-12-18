from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Union
from .utils.base_model import BaseModel


class UpdateTicketTagRequest(BaseModel):
    """UpdateTicketTagRequest

    :param name: name, defaults to None
    :type name: str, optional
    :param archived: archived, defaults to None
    :type archived: bool, optional
    """

    name: Optional[str] = Field(default=None)
    archived: Optional[bool] = Field(default=None)
