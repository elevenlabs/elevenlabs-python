from __future__ import annotations
import typing
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Union
from .utils.base_model import BaseModel
from .template_run_status import TemplateRunStatus

TemplateNumberOutputFailureReason = typing.Union[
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

TemplateNumberOutputType = typing.Union[typing.Literal["number"], typing.Any]


class TemplateNumberOutput(BaseModel):
    """A `number` output, delivered as `content` once completed.

    :param id: The id of the generation behind this output. Pass it as a `generation` reference to use the output as an input elsewhere.
    :type id: str
    :param status: Where a run, or one of its outputs, is in its lifecycle. The run's is rolled up from its outputs' (``aggregate_output_statuses``). A class rather than a ``Literal`` so it publishes as one named enum instead of being inlined into every kind.
    :type status: TemplateRunStatus
    :param failure_reason: The category of failure. Present only when `status` is `failed`., defaults to None
    :type failure_reason: TemplateNumberOutputFailureReason, optional
    :param error_message: A human-readable description of the failure. Present only when `status` is `failed`. Failed generations are not charged., defaults to None
    :type error_message: str, optional
    :param type: The kind of output: the `type` of the port's `content_schema`.
    :type type: TemplateNumberOutputType
    :param content: The generated number. Present only when `status` is `completed`. Reserved: no template produces this kind of output yet; it is published so that templates which do can be run with the same client., defaults to None
    :type content: float, optional
    """

    id: str = Field(
        description="The id of the generation behind this output. Pass it as a `generation` reference to use the output as an input elsewhere."
    )
    status: TemplateRunStatus = Field(
        description="Where a run, or one of its outputs, is in its lifecycle. The run's is rolled up from its outputs' (``aggregate_output_statuses``). A class rather than a ``Literal`` so it publishes as one named enum instead of being inlined into every kind."
    )
    failure_reason: Optional[TemplateNumberOutputFailureReason] = Field(
        default=None,
        description="The category of failure. Present only when `status` is `failed`.",
    )
    error_message: Optional[str] = Field(
        default=None,
        description="A human-readable description of the failure. Present only when `status` is `failed`. Failed generations are not charged.",
    )
    type: TemplateNumberOutputType = Field(
        default="number",
        description="The kind of output: the `type` of the port's `content_schema`.",
    )
    content: Optional[float] = Field(
        default=None,
        description="The generated number. Present only when `status` is `completed`. Reserved: no template produces this kind of output yet; it is published so that templates which do can be run with the same client.",
    )
