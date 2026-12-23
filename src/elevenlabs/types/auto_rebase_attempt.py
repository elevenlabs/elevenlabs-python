from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel
from .auto_rebase_outcome import AutoRebaseOutcome


class AutoRebaseAttempt(BaseModel):
    """AutoRebaseAttempt

    :param outcome: outcome
    :type outcome: AutoRebaseOutcome
    :param attempted_at: Unix seconds when the attempt ran
    :type attempted_at: int
    """

    outcome: AutoRebaseOutcome
    attempted_at: int = Field(description="Unix seconds when the attempt ran")
