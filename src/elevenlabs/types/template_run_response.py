from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Dict
from .utils.base_model import BaseModel
from .template_run_status import TemplateRunStatus
from .template_output import TemplateOutput, TemplateOutput_adapter
from .template_image_output import TemplateImageOutput
from .template_video_output import TemplateVideoOutput
from .template_audio_output import TemplateAudioOutput
from .template_string_output import TemplateStringOutput
from .template_integer_output import TemplateIntegerOutput
from .template_number_output import TemplateNumberOutput
from .template_boolean_output import TemplateBooleanOutput
from .template_array_output import TemplateArrayOutput
from .template_object_output import TemplateObjectOutput


class TemplateRunResponse(BaseModel):
    """A template run and its outputs. Every output exists from the moment the run is created and reports its own `status`; the run's `status` rolls them up, and the run is finished once it is `completed` or `failed`.

    :param id: The unique identifier of the run.
    :type id: str
    :param template_id: The template this run executed, so a webhook consumer running several templates can tell their runs apart without keeping a run-to-template map.
    :type template_id: str
    :param version_id: The template version this run executed. Resolved when the run is created, so a run started with `latest` records the concrete version it ran.
    :type version_id: str
    :param status: Where a run, or one of its outputs, is in its lifecycle. The run's is rolled up from its outputs' (``aggregate_output_statuses``). A class rather than a ``Literal`` so it publishes as one named enum instead of being inlined into every kind.
    :type status: TemplateRunStatus
    :param outputs: The run's outputs, keyed by output port id. Each is a `TemplateOutput` discriminated on `type`, the `type` of its port's `content_schema`.
    :type outputs: Dict[str, TemplateOutput]
    """

    id: str = Field(description="The unique identifier of the run.")
    template_id: str = Field(
        description="The template this run executed, so a webhook consumer running several templates can tell their runs apart without keeping a run-to-template map."
    )
    version_id: str = Field(
        description="The template version this run executed. Resolved when the run is created, so a run started with `latest` records the concrete version it ran."
    )
    status: TemplateRunStatus = Field(
        description="Where a run, or one of its outputs, is in its lifecycle. The run's is rolled up from its outputs' (``aggregate_output_statuses``). A class rather than a ``Literal`` so it publishes as one named enum instead of being inlined into every kind."
    )
    outputs: Dict[str, TemplateOutput] = Field(
        description="The run's outputs, keyed by output port id. Each is a `TemplateOutput` discriminated on `type`, the `type` of its port's `content_schema`."
    )
