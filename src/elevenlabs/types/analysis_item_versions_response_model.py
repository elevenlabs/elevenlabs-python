from __future__ import annotations
from typing import List
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Union
from .utils.base_model import BaseModel
from .analysis_item_version_response_model import AnalysisItemVersionResponseModel


class AnalysisItemVersionsResponseModel(BaseModel):
    """Published versions, newest first; current_version_id is the main that unpinned refs resolve to.

    :param versions: versions
    :type versions: List[AnalysisItemVersionResponseModel]
    :param current_version_id: current_version_id
    :type current_version_id: str
    :param next_cursor: next_cursor, defaults to None
    :type next_cursor: str, optional
    :param has_more: has_more
    :type has_more: bool
    """

    versions: List[AnalysisItemVersionResponseModel]
    current_version_id: str
    next_cursor: Optional[str] = Field(default=None)
    has_more: bool
