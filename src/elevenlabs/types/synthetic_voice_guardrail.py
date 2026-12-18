from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel


class SyntheticVoiceGuardrail(BaseModel):
    """Flags caller audio as synthetic. There is no configurable trigger action.

    :param is_enabled: is_enabled, defaults to None
    :type is_enabled: bool, optional
    """

    is_enabled: Optional[bool] = Field(default=None)
