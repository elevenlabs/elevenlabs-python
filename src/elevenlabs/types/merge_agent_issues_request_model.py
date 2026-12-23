from __future__ import annotations
from typing import List
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Union
from .utils.base_model import BaseModel


class MergeAgentIssuesRequestModel(BaseModel):
    """MergeAgentIssuesRequestModel

    :param source_issue_ids: Open issues of the same agent to fold into this one. They are kept with status 'merged', pointing at this issue.
    :type source_issue_ids: List[str]
    :param source_ticket_ids: Deprecated: use `source_issue_ids`., defaults to None
    :type source_ticket_ids: List[str], optional
    """

    source_issue_ids: List[str] = Field(
        description="Open issues of the same agent to fold into this one. They are kept with status 'merged', pointing at this issue."
    )
    source_ticket_ids: Optional[List[str]] = Field(
        default=None, description="Deprecated: use `source_issue_ids`."
    )
