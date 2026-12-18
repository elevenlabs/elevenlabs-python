from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Union
from .utils.base_model import BaseModel
from .issue_search_match_field import IssueSearchMatchField


class IssueSearchMatchResponseModel(BaseModel):
    """IssueSearchMatchResponseModel

    :param field: field
    :type field: IssueSearchMatchField
    :param snippet: Whitespace-collapsed excerpt around the match, with an ellipsis where it was cut.
    :type snippet: str
    :param highlight_start: Offset of the match in `snippet`.
    :type highlight_start: int
    :param highlight_end: Exclusive end offset of the match in `snippet`.
    :type highlight_end: int
    :param turn_index: The commented turn, set when `field` is 'turn_comment'., defaults to None
    :type turn_index: int, optional
    """

    field: IssueSearchMatchField
    snippet: str = Field(
        description="Whitespace-collapsed excerpt around the match, with an ellipsis where it was cut."
    )
    highlight_start: int = Field(description="Offset of the match in `snippet`.")
    highlight_end: int = Field(
        description="Exclusive end offset of the match in `snippet`."
    )
    turn_index: Optional[int] = Field(
        default=None,
        description="The commented turn, set when `field` is 'turn_comment'.",
    )
