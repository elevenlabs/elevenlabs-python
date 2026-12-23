from __future__ import annotations
import typing
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel

TranscriptEditErrorKind = typing.Union[typing.Literal["error"], typing.Any]

TranscriptEditErrorErrorType = typing.Union[typing.Literal["edit_failed"], typing.Any]


class TranscriptEditError(BaseModel):
    """An error returned in place of an edited transcript when the edit could not be produced.

    :param kind: kind
    :type kind: TranscriptEditErrorKind
    :param error_type: edit_failed: the edit could not be produced.
    :type error_type: TranscriptEditErrorErrorType
    :param message: A short, user-facing explanation of the failure.
    :type message: str
    """

    kind: TranscriptEditErrorKind = Field(default="error")
    error_type: TranscriptEditErrorErrorType = Field(
        default="edit_failed",
        description="edit_failed: the edit could not be produced.",
    )
    message: str = Field(description="A short, user-facing explanation of the failure.")
