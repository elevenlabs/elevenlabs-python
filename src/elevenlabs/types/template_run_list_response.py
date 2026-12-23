from __future__ import annotations
from typing import List
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Union
from .utils.base_model import BaseModel
from .template_run_response import TemplateRunResponse


class TemplateRunListResponse(BaseModel):
    """One page of the caller's public-API template runs, newest first.

    :param runs: The runs on this page, newest first. Each item has the same shape as `GET /v1/flows/templates/{template_id}/runs/{run_id}`.
    :type runs: List[TemplateRunResponse]
    :param next_cursor: Pass as `cursor` to fetch the next page. `null` when there is no further page.
    :type next_cursor: str
    :param has_more: Whether more runs exist beyond this page., defaults to None
    :type has_more: bool, optional
    """

    runs: List[TemplateRunResponse] = Field(
        description="The runs on this page, newest first. Each item has the same shape as `GET /v1/flows/templates/{template_id}/runs/{run_id}`."
    )
    next_cursor: Optional[str] = Field(
        description="Pass as `cursor` to fetch the next page. `null` when there is no further page."
    )
    has_more: Optional[bool] = Field(
        default=None, description="Whether more runs exist beyond this page."
    )
