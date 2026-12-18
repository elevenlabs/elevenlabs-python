from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel


class FlushContext(BaseModel):
    """FlushContext

    :param context_id: context_id
    :type context_id: str
    :param text: text, defaults to None
    :type text: str, optional
    :param flush: flush
    :type flush: bool
    """

    context_id: str
    text: Optional[str] = Field(default=None)
    flush: bool
