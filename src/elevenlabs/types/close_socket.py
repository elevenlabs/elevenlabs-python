from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel


class CloseSocket(BaseModel):
    """CloseSocket

    :param close_socket: close_socket, defaults to None
    :type close_socket: bool, optional
    """

    close_socket: Optional[bool] = Field(default=None)
