from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel


class BulkOperationError(BaseModel):
    """BulkOperationError

    :param code: code
    :type code: str
    :param message: message
    :type message: str
    """

    code: str
    message: str
