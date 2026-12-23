from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel


class GuardrailsResult(BaseModel):
    """GuardrailsResult

    :param triggered: triggered, defaults to None
    :type triggered: bool, optional
    """

    triggered: Optional[bool] = Field(default=None)
