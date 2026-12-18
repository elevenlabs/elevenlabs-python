from __future__ import annotations
from typing import List
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Union
from .utils.base_model import BaseModel
from .template_version import TemplateVersion


class TemplateSummary(BaseModel):
    """A template the caller can run, and its runnable versions.

    :param id: Pass as `template_id` on `POST /v1/flows/templates/{template_id}/runs`.
    :type id: str
    :param name: The template's name.
    :type name: str
    :param description: The template's description, if it has one., defaults to None
    :type description: str, optional
    :param versions: The published versions this caller can run, newest first. A version whose graph uses a model that is not available to you through the API is left out, as is one whose stored snapshot is gone; either way the list can be empty while the template still has versions the ElevenLabs app can run.
    :type versions: List[TemplateVersion]
    :param has_more_versions: Whether this template has further published versions beyond the `versions_per_template` returned here. Fetch `GET /v1/flows/templates/{template_id}` with a larger `versions_per_template` to see more of them.
    :type has_more_versions: bool
    """

    id: str = Field(
        description="Pass as `template_id` on `POST /v1/flows/templates/{template_id}/runs`."
    )
    name: str = Field(description="The template's name.")
    description: Optional[str] = Field(
        default=None, description="The template's description, if it has one."
    )
    versions: List[TemplateVersion] = Field(
        description="The published versions this caller can run, newest first. A version whose graph uses a model that is not available to you through the API is left out, as is one whose stored snapshot is gone; either way the list can be empty while the template still has versions the ElevenLabs app can run."
    )
    has_more_versions: bool = Field(
        description="Whether this template has further published versions beyond the `versions_per_template` returned here. Fetch `GET /v1/flows/templates/{template_id}` with a larger `versions_per_template` to see more of them."
    )
