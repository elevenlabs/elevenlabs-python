from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel


class AllowedValues(BaseModel):
    """AllowedValues

    :param dynamic_variable: Name of a dynamic variable that must resolve to a single permitted value, e.g. "ws_alpha", or a JSON array of permitted values, e.g. ["ws_alpha", "ws_beta"]. System variables work only if they resolve to a value or a list.
    :type dynamic_variable: str
    :param skip_if_missing: If true, the guard applies only when the dynamic variable is set; when it is missing, the LLM-provided value is accepted. If false, a missing variable rejects the call., defaults to None
    :type skip_if_missing: bool, optional
    """

    dynamic_variable: str = Field(
        description='Name of a dynamic variable that must resolve to a single permitted value, e.g. "ws_alpha", or a JSON array of permitted values, e.g. ["ws_alpha", "ws_beta"]. System variables work only if they resolve to a value or a list.'
    )
    skip_if_missing: Optional[bool] = Field(
        default=None,
        description="If true, the guard applies only when the dynamic variable is set; when it is missing, the LLM-provided value is accepted. If false, a missing variable rejects the call.",
    )
