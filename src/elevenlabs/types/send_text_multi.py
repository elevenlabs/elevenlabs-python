from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel


class SendTextMulti(BaseModel):
    """SendTextMulti

    :param text: text
    :type text: str
    :param context_id: context_id, defaults to None
    :type context_id: str, optional
    :param flush: flush, defaults to None
    :type flush: bool, optional
    """

    text: str
    context_id: Optional[str] = Field(default=None)
    flush: Optional[bool] = Field(default=None)
