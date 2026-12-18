from __future__ import annotations
import typing
from typing import List
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Union
from typing import TYPE_CHECKING
from .utils.base_model import BaseModel
from .template_run_status import TemplateRunStatus
from .template_image_output import TemplateImageOutput
from .template_video_output import TemplateVideoOutput
from .template_audio_output import TemplateAudioOutput
from .template_string_output import TemplateStringOutput
from .template_integer_output import TemplateIntegerOutput
from .template_number_output import TemplateNumberOutput
from .template_boolean_output import TemplateBooleanOutput

if TYPE_CHECKING:
    from .template_output import TemplateOutput, TemplateOutput_adapter
    from .template_object_output import TemplateObjectOutput

TemplateArrayOutputFailureReason = typing.Union[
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

TemplateArrayOutputType = typing.Union[typing.Literal["array"], typing.Any]


class TemplateArrayOutput(BaseModel):
    """An `array` output, delivered as `content` once the list exists: one output per element, each an output in its own right with its own `status`, and the array's `status` the roll-up of theirs. A list can be arbitrarily long, so `content` is its first page; when `has_more` is true, `next_cursor` leads to the rest.

    :param id: The id of the generation behind this output. Pass it as a `generation` reference to use the output as an input elsewhere.
    :type id: str
    :param status: Where a run, or one of its outputs, is in its lifecycle. The run's is rolled up from its outputs' (``aggregate_output_statuses``). A class rather than a ``Literal`` so it publishes as one named enum instead of being inlined into every kind.
    :type status: TemplateRunStatus
    :param failure_reason: The category of failure. Present only when `status` is `failed`., defaults to None
    :type failure_reason: TemplateArrayOutputFailureReason, optional
    :param error_message: A human-readable description of the failure. Present only when `status` is `failed`. Failed generations are not charged., defaults to None
    :type error_message: str, optional
    :param type: The kind of output: the `type` of the port's `content_schema`.
    :type type: TemplateArrayOutputType
    :param content: The first elements of the list, in order, each following the shape of the schema's `items`. Present once the list exists, possibly before `status` is `completed`; its length and element ids never change after. When `has_more` is true this is not the whole list. Reserved: no template produces this kind of output yet; it is published so that templates which do can be run with the same client., defaults to None
    :type content: List[TemplateOutput], optional
    :param next_cursor: Pass as `cursor` to a later endpoint to fetch the elements after `content`. `null` when `content` holds the whole list, or before the list exists. Reserved: no template produces this kind of output yet; it is published so that templates which do can be run with the same client., defaults to None
    :type next_cursor: str, optional
    :param has_more: Whether the list has elements beyond `content`., defaults to None
    :type has_more: bool, optional
    """

    id: str = Field(
        description="The id of the generation behind this output. Pass it as a `generation` reference to use the output as an input elsewhere."
    )
    status: TemplateRunStatus = Field(
        description="Where a run, or one of its outputs, is in its lifecycle. The run's is rolled up from its outputs' (``aggregate_output_statuses``). A class rather than a ``Literal`` so it publishes as one named enum instead of being inlined into every kind."
    )
    failure_reason: Optional[TemplateArrayOutputFailureReason] = Field(
        default=None,
        description="The category of failure. Present only when `status` is `failed`.",
    )
    error_message: Optional[str] = Field(
        default=None,
        description="A human-readable description of the failure. Present only when `status` is `failed`. Failed generations are not charged.",
    )
    type: TemplateArrayOutputType = Field(
        default="array",
        description="The kind of output: the `type` of the port's `content_schema`.",
    )
    content: Optional[List[TemplateOutput]] = Field(
        default=None,
        description="The first elements of the list, in order, each following the shape of the schema's `items`. Present once the list exists, possibly before `status` is `completed`; its length and element ids never change after. When `has_more` is true this is not the whole list. Reserved: no template produces this kind of output yet; it is published so that templates which do can be run with the same client.",
    )
    next_cursor: Optional[str] = Field(
        default=None,
        description="Pass as `cursor` to a later endpoint to fetch the elements after `content`. `null` when `content` holds the whole list, or before the list exists. Reserved: no template produces this kind of output yet; it is published so that templates which do can be run with the same client.",
    )
    has_more: Optional[bool] = Field(
        default=None, description="Whether the list has elements beyond `content`."
    )


# Note: This model has circular dependencies with: template_output
# Forward references will be resolved when model_rebuild() is called from models/__init__.py


from . import _complete_models

_complete_models(TemplateArrayOutput)
