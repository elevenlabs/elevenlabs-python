from __future__ import annotations
from typing import List
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Union
from .utils.base_model import BaseModel
from .media_generation_response import (
    MediaGenerationResponse,
    MediaGenerationResponse_adapter,
)
from .media_generation_in_progress_response import MediaGenerationInProgressResponse
from .media_generation_completed_response import MediaGenerationCompletedResponse
from .media_generation_failed_response import MediaGenerationFailedResponse


class MediaGenerationListResponse(BaseModel):
    """One page of the caller's generations, newest first.

    :param generations: The generations on this page, newest first. Each item has the same shape as the corresponding GET endpoint's response.
    :type generations: List[MediaGenerationResponse]
    :param next_cursor: Pass as `cursor` to fetch the next page. `null` when there is no further page.
    :type next_cursor: str
    :param has_more: Whether more generations exist beyond this page., defaults to None
    :type has_more: bool, optional
    """

    generations: List[MediaGenerationResponse] = Field(
        description="The generations on this page, newest first. Each item has the same shape as the corresponding GET endpoint's response."
    )
    next_cursor: Optional[str] = Field(
        description="Pass as `cursor` to fetch the next page. `null` when there is no further page."
    )
    has_more: Optional[bool] = Field(
        default=None, description="Whether more generations exist beyond this page."
    )
