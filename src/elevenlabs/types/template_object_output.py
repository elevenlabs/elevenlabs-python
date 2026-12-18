from __future__ import annotations
import typing
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Union
from typing import TYPE_CHECKING
from typing import Dict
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
    from .template_array_output import TemplateArrayOutput

TemplateObjectOutputFailureReason = typing.Union[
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

TemplateObjectOutputType = typing.Union[typing.Literal["object"], typing.Any]


class TemplateObjectOutput(BaseModel):
    """An `object` output, delivered as `content` once completed: one output per field of the schema's `properties`, each an output in its own right with its own `status`. There are no dynamic fields.

    :param id: The id of the generation behind this output. Pass it as a `generation` reference to use the output as an input elsewhere.
    :type id: str
    :param status: Where a run, or one of its outputs, is in its lifecycle. The run's is rolled up from its outputs' (``aggregate_output_statuses``). A class rather than a ``Literal`` so it publishes as one named enum instead of being inlined into every kind.
    :type status: TemplateRunStatus
    :param failure_reason: The category of failure. Present only when `status` is `failed`., defaults to None
    :type failure_reason: TemplateObjectOutputFailureReason, optional
    :param error_message: A human-readable description of the failure. Present only when `status` is `failed`. Failed generations are not charged., defaults to None
    :type error_message: str, optional
    :param type: The kind of output: the `type` of the port's `content_schema`.
    :type type: TemplateObjectOutputType
    :param content: One output per field, keyed by field name, each following the shape of that field's schema. Present only when `status` is `completed`. Reserved: no template produces this kind of output yet; it is published so that templates which do can be run with the same client., defaults to None
    :type content: Dict[str, TemplateOutput], optional
    """

    id: str = Field(
        description="The id of the generation behind this output. Pass it as a `generation` reference to use the output as an input elsewhere."
    )
    status: TemplateRunStatus = Field(
        description="Where a run, or one of its outputs, is in its lifecycle. The run's is rolled up from its outputs' (``aggregate_output_statuses``). A class rather than a ``Literal`` so it publishes as one named enum instead of being inlined into every kind."
    )
    failure_reason: Optional[TemplateObjectOutputFailureReason] = Field(
        default=None,
        description="The category of failure. Present only when `status` is `failed`.",
    )
    error_message: Optional[str] = Field(
        default=None,
        description="A human-readable description of the failure. Present only when `status` is `failed`. Failed generations are not charged.",
    )
    type: TemplateObjectOutputType = Field(
        default="object",
        description="The kind of output: the `type` of the port's `content_schema`.",
    )
    content: Optional[Dict[str, TemplateOutput]] = Field(
        default=None,
        description="One output per field, keyed by field name, each following the shape of that field's schema. Present only when `status` is `completed`. Reserved: no template produces this kind of output yet; it is published so that templates which do can be run with the same client.",
    )


# Note: This model has circular dependencies with: template_output
# Forward references will be resolved when model_rebuild() is called from models/__init__.py


from . import _complete_models

_complete_models(TemplateObjectOutput)
