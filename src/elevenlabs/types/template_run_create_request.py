from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Union
from typing import Dict
from .utils.base_model import BaseModel
from .template_run_input import TemplateRunInput, TemplateRunInput_adapter
from .generation_reference import GenerationReference
from .static_asset_reference import StaticAssetReference
from .voice_reference import VoiceReference
from .inline_base_64_reference import InlineBase64Reference
from .webhook_target import WebhookTarget, WebhookTarget_adapter
from .webhook_target_all import WebhookTargetAll
from .webhook_target_ids import WebhookTargetIds


class TemplateRunCreateRequest(BaseModel):
    """Request body of ``POST /v1/flows/templates/{template_id}/runs``.

    :param inputs: Input values keyed by input port id. Every input port of the version being run must be given; a missing or unknown id is rejected. Pass `{}` for a template with no inputs.
    :type inputs: Dict[str, TemplateRunInput]
    :param version_id: The template snapshot to run. Pass a specific version id to pin that snapshot, or `latest` (the default when omitted) to run the template's most recently published version. Only published versions can be pinned, except by the template's owner, who may also pin an unpublished saved snapshot to try it out before publishing. The live draft is never run through this API., defaults to None
    :type version_id: str, optional
    :param webhook: Include to send the run's result to the workspace's configured flows webhooks once the run's `status` reaches `completed` or `failed`. One event for the whole run: the `flows_template_run` event's `data` matches the terminal response of `GET /v1/flows/templates/{template_id}/runs/{run_id}`., defaults to None
    :type webhook: WebhookTarget, optional
    """

    inputs: Dict[str, TemplateRunInput] = Field(
        description="Input values keyed by input port id. Every input port of the version being run must be given; a missing or unknown id is rejected. Pass `{}` for a template with no inputs."
    )
    version_id: Optional[str] = Field(
        default=None,
        description="The template snapshot to run. Pass a specific version id to pin that snapshot, or `latest` (the default when omitted) to run the template's most recently published version. Only published versions can be pinned, except by the template's owner, who may also pin an unpublished saved snapshot to try it out before publishing. The live draft is never run through this API.",
    )
    webhook: Optional[WebhookTarget] = Field(
        default=None,
        description="Include to send the run's result to the workspace's configured flows webhooks once the run's `status` reaches `completed` or `failed`. One event for the whole run: the `flows_template_run` event's `data` matches the terminal response of `GET /v1/flows/templates/{template_id}/runs/{run_id}`.",
    )
