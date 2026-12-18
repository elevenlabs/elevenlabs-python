from __future__ import annotations
from typing import List
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Union
from .utils.base_model import BaseModel
from .analysis_item_response_model import AnalysisItemResponseModel


class AnalysisItemsResponseModel(BaseModel):
    """AnalysisItemsResponseModel

    :param analysis_items: analysis_items
    :type analysis_items: List[AnalysisItemResponseModel]
    :param next_cursor: next_cursor, defaults to None
    :type next_cursor: str, optional
    :param has_more: has_more
    :type has_more: bool
    """

    analysis_items: List[AnalysisItemResponseModel]
    next_cursor: Optional[str] = Field(default=None)
    has_more: bool
