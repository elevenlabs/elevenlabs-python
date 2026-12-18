from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel


class DubbingErrorResponse(BaseModel):
    """DubbingErrorResponse

    :param code: Stable identifier for the failure, safe to branch on. New codes are added over time, so we recommend treating an unrecognized value as `internal_error`.
    :type code: str
    :param message: Human-readable description of the failure, for display. The wording may change at any time, so we recommend branching on `code` instead.
    :type message: str
    :param retryable: Whether resubmitting the same input could succeed. A value of false means the failure describes the input or the account, so an identical retry will fail the same way.
    :type retryable: bool
    """

    code: str = Field(
        description="Stable identifier for the failure, safe to branch on. New codes are added over time, so we recommend treating an unrecognized value as `internal_error`."
    )
    message: str = Field(
        description="Human-readable description of the failure, for display. The wording may change at any time, so we recommend branching on `code` instead."
    )
    retryable: bool = Field(
        description="Whether resubmitting the same input could succeed. A value of false means the failure describes the input or the account, so an identical retry will fail the same way."
    )
