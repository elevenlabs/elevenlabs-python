from __future__ import annotations
import typing
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Union
from .utils.base_model import BaseModel
from .template_run_status import TemplateRunStatus

TemplateBooleanOutputFailureReason = typing.Union[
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

TemplateBooleanOutputType = typing.Union[typing.Literal["boolean"], typing.Any]


class TemplateBooleanOutput(BaseModel):
    """A `boolean` output, delivered as `content` once completed.

    :param id: The id of the generation behind this output. Pass it as a `generation` reference to use the output as an input elsewhere.
    :type id: str
    :param status: Where a run, or one of its outputs, is in its lifecycle. The run's is rolled up from its outputs' (``aggregate_output_statuses``). A class rather than a ``Literal`` so it publishes as one named enum instead of being inlined into every kind.
    :type status: TemplateRunStatus
    :param failure_reason: The category of failure. Present only when `status` is `failed`., defaults to None
    :type failure_reason: TemplateBooleanOutputFailureReason, optional
    :param error_message: A human-readable description of the failure. Present only when `status` is `failed`. Failed generations are not charged., defaults to None
    :type error_message: str, optional
    :param type: The kind of output: the `type` of the port's `content_schema`.
    :type type: TemplateBooleanOutputType
    :param content: The generated boolean. Present only when `status` is `completed`. Reserved: no template produces this kind of output yet; it is published so that templates which do can be run with the same client., defaults to None
    :type content: bool, optional
    """

    id: str = Field(
        description="The id of the generation behind this output. Pass it as a `generation` reference to use the output as an input elsewhere."
    )
    status: TemplateRunStatus = Field(
        description="Where a run, or one of its outputs, is in its lifecycle. The run's is rolled up from its outputs' (``aggregate_output_statuses``). A class rather than a ``Literal`` so it publishes as one named enum instead of being inlined into every kind."
    )
    failure_reason: Optional[TemplateBooleanOutputFailureReason] = Field(
        default=None,
        description="The category of failure. Present only when `status` is `failed`.",
    )
    error_message: Optional[str] = Field(
        default=None,
        description="A human-readable description of the failure. Present only when `status` is `failed`. Failed generations are not charged.",
    )
    type: TemplateBooleanOutputType = Field(
        default="boolean",
        description="The kind of output: the `type` of the port's `content_schema`.",
    )
    content: Optional[bool] = Field(
        default=None,
        description="The generated boolean. Present only when `status` is `completed`. Reserved: no template produces this kind of output yet; it is published so that templates which do can be run with the same client.",
    )
