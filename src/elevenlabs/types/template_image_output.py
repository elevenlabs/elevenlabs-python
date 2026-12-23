from __future__ import annotations
import typing
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Union
from .utils.base_model import BaseModel
from .template_run_status import TemplateRunStatus

TemplateImageOutputFailureReason = typing.Union[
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

TemplateImageOutputType = typing.Union[typing.Literal["image"], typing.Any]


class TemplateImageOutput(BaseModel):
    """An `image` output, downloaded from `content_url` once completed.

    :param id: The id of the generation behind this output. Pass it as a `generation` reference to use the output as an input elsewhere.
    :type id: str
    :param status: Where a run, or one of its outputs, is in its lifecycle. The run's is rolled up from its outputs' (``aggregate_output_statuses``). A class rather than a ``Literal`` so it publishes as one named enum instead of being inlined into every kind.
    :type status: TemplateRunStatus
    :param failure_reason: The category of failure. Present only when `status` is `failed`., defaults to None
    :type failure_reason: TemplateImageOutputFailureReason, optional
    :param error_message: A human-readable description of the failure. Present only when `status` is `failed`. Failed generations are not charged., defaults to None
    :type error_message: str, optional
    :param content_url: A signed URL to download the generated media from. Present only when `status` is `completed`. It expires about an hour after this response is returned; fetch the run again for a fresh URL., defaults to None
    :type content_url: str, optional
    :param content_mime_type: The MIME type of the generated media. Present only when `status` is `completed`., defaults to None
    :type content_mime_type: str, optional
    :param type: The kind of output: the `type` of the port's `content_schema`.
    :type type: TemplateImageOutputType
    """

    id: str = Field(
        description="The id of the generation behind this output. Pass it as a `generation` reference to use the output as an input elsewhere."
    )
    status: TemplateRunStatus = Field(
        description="Where a run, or one of its outputs, is in its lifecycle. The run's is rolled up from its outputs' (``aggregate_output_statuses``). A class rather than a ``Literal`` so it publishes as one named enum instead of being inlined into every kind."
    )
    failure_reason: Optional[TemplateImageOutputFailureReason] = Field(
        default=None,
        description="The category of failure. Present only when `status` is `failed`.",
    )
    error_message: Optional[str] = Field(
        default=None,
        description="A human-readable description of the failure. Present only when `status` is `failed`. Failed generations are not charged.",
    )
    content_url: Optional[str] = Field(
        default=None,
        description="A signed URL to download the generated media from. Present only when `status` is `completed`. It expires about an hour after this response is returned; fetch the run again for a fresh URL.",
    )
    content_mime_type: Optional[str] = Field(
        default=None,
        description="The MIME type of the generated media. Present only when `status` is `completed`.",
    )
    type: TemplateImageOutputType = Field(
        default="image",
        description="The kind of output: the `type` of the port's `content_schema`.",
    )
