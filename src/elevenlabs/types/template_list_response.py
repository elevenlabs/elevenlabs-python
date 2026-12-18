from __future__ import annotations
from typing import List
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Union
from .utils.base_model import BaseModel
from .template_summary import TemplateSummary


class TemplateListResponse(BaseModel):
    """One page of the templates the caller can run, most recently updated first.

    :param templates: The templates on this page, most recently updated first. A page can hold fewer than `page_size` templates, or none at all, because templates you cannot run are filtered out after the page is read — keep paging while `has_more` is true.
    :type templates: List[TemplateSummary]
    :param next_cursor: Pass as `cursor` to fetch the next page. `null` when there is no further page.
    :type next_cursor: str
    :param has_more: Whether more templates exist beyond this page., defaults to None
    :type has_more: bool, optional
    """

    templates: List[TemplateSummary] = Field(
        description="The templates on this page, most recently updated first. A page can hold fewer than `page_size` templates, or none at all, because templates you cannot run are filtered out after the page is read — keep paging while `has_more` is true."
    )
    next_cursor: Optional[str] = Field(
        description="Pass as `cursor` to fetch the next page. `null` when there is no further page."
    )
    has_more: Optional[bool] = Field(
        default=None, description="Whether more templates exist beyond this page."
    )
