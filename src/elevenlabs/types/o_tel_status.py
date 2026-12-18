from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Union
from .utils.base_model import BaseModel


class OTelStatus(BaseModel):
    """OTelStatus

    :param code: code
    :type code: int
    :param message: message, defaults to None
    :type message: str, optional
    """

    code: int
    message: Optional[str] = Field(default=None)
