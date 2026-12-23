from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel


class CloseContext(BaseModel):
    """CloseContext

    :param context_id: context_id
    :type context_id: str
    :param close_context: close_context
    :type close_context: bool
    """

    context_id: str
    close_context: bool
