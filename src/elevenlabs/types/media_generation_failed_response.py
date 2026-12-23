from __future__ import annotations
import typing
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel

MediaGenerationFailedResponseStatus = typing.Union[typing.Literal["failed"], typing.Any]

MediaGenerationFailedResponseFailureReason = typing.Union[
    typing.Literal[
        "timeout",
        "model_error",
        "moderated",
        "invalid_parameters",
        "dependency_failed",
        "charging_failed",
        "internal_error",
    ],
    typing.Any,
]


class MediaGenerationFailedResponse(BaseModel):
    """A failed media generation and why it failed.

    :param id: The unique identifier of the generation.
    :type id: str
    :param status: The lifecycle status of the generation.
    :type status: MediaGenerationFailedResponseStatus
    :param failure_reason: The category of failure.
    :type failure_reason: MediaGenerationFailedResponseFailureReason
    :param error_message: A human-readable description of the failure. Failed generations are not charged.
    :type error_message: str
    """

    id: str = Field(description="The unique identifier of the generation.")
    status: MediaGenerationFailedResponseStatus = Field(
        default="failed", description="The lifecycle status of the generation."
    )
    failure_reason: MediaGenerationFailedResponseFailureReason = Field(
        description="The category of failure."
    )
    error_message: str = Field(
        description="A human-readable description of the failure. Failed generations are not charged."
    )
