from __future__ import annotations
from typing import List
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel
from .template_port import TemplatePort


class TemplateVersion(BaseModel):
    """A published snapshot of a template, and the ports it runs with.

    :param version_id: Pass as `version_id` on `POST /v1/flows/templates/{template_id}/runs` to pin a run to this snapshot.
    :type version_id: str
    :param published_at_unix: When this version was published, as a Unix timestamp in seconds.
    :type published_at_unix: int
    :param is_latest: Whether this is the version a run gets when `version_id` is omitted or set to `latest`.
    :type is_latest: bool
    :param inputs: The inputs this version accepts, in canvas order. Every input is required on a run.
    :type inputs: List[TemplatePort]
    :param outputs: The outputs this version produces, in canvas order.
    :type outputs: List[TemplatePort]
    """

    version_id: str = Field(
        description="Pass as `version_id` on `POST /v1/flows/templates/{template_id}/runs` to pin a run to this snapshot."
    )
    published_at_unix: int = Field(
        description="When this version was published, as a Unix timestamp in seconds."
    )
    is_latest: bool = Field(
        description="Whether this is the version a run gets when `version_id` is omitted or set to `latest`."
    )
    inputs: List[TemplatePort] = Field(
        description="The inputs this version accepts, in canvas order. Every input is required on a run."
    )
    outputs: List[TemplatePort] = Field(
        description="The outputs this version produces, in canvas order."
    )
